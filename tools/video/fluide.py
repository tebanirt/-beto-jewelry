"""fluide — smooth editorial renderer, 60 fps (Rayane, 29 nov. 2026: « ça a l'air un peu saccadé… je veux que les
transitions soient belles, fluides et non saccadées… il faut que toute la vidéo soit fluide »).

What made editorial.py look jerky (measured on E01 frame by frame):
  1. transitions of 5 frames (0.2 s at 24 fps): the picture jumped from one shot to the next;
  2. speed ramps that switched from 2.4x to 1x in one frame;
  3. triptych panels that popped in (enable=…) instead of sliding;
  4. 24 fps turntable footage zoomed with zoompan (integer steps) → judder on a phone.

What this renderer does instead:
  * every source window is motion-interpolated to 60 fps (minterpolate, MCI) and graded once (cached);
  * every frame is composed in Python: sub-pixel zooms (PIL affine, bicubic) with eased curves, speed changes that
    follow a smooth bell curve (no step), sources sampled at fractional times with a blend of the two nearest frames;
  * transitions last 0.4 to 0.55 s (24 to 33 frames), all eased (smoothstep / cubic), slides and whips with motion
    blur proportional to their speed, zooms with a Gaussian blur that rises then falls, a soft white bloom;
  * the middle of every transition sits exactly on a beat of the music.

    python3 fluide.py <spec.json> <outdir>
Same spec as editorial.py (segments shot / page / tri / card, "tr", "beats", "texts", "insets", "eq"), plus:
  shot "speed": 1.0 | {"peak": 1.8}  (bell curve: starts and ends at 1x, peaks in the middle)
  tr: "dissolve" | "flash" | "push" (vertical slide) | "whip" (horizontal) | "zoom"
Writes <name>.mp4 (music) and <name>_APP.mp4 (silent, for a trending sound added in the app).
"""
import hashlib
import json
import math
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from boucle import GRADE, proxy_frames, ring_center  # noqa: E402

FPS = 60
W, H = 1080, 1920
REPO = os.path.dirname(os.path.dirname(HERE))
LOGO = f"{REPO}/tools/invoicing/assets/logo.png"  # official logo, never modified (only tinted cream at render time)
SERIF = os.environ.get("BETO_SERIF_ITALIC", "")
SANS = os.environ.get("BETO_FONT", "")
CREAM, INK, MUTED, CARD_INK = (237, 230, 218), (43, 38, 33), (111, 101, 87), (236, 226, 208)
MI = "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:vsbmc=1:search_param=32"
T_DEF = {"dissolve": 0.5, "flash": 0.5, "push": 0.55, "whip": 0.42, "zoom": 0.5}
CACHE = os.environ.get("BETO_FLUIDE_CACHE", "")


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_cubic(x):
    x = min(1.0, max(0.0, x))
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


# ---------------------------------------------------------------- sources (60 fps, graded, cached)

def speed_map(speed, dur):
    """Source time (s, from the window start) for every output frame of a shot lasting dur seconds."""
    n = int(math.ceil(dur * FPS)) + 2
    if not isinstance(speed, dict):
        return np.arange(n) / FPS * float(speed)
    peak = float(speed.get("peak", 1.8))
    u = np.arange(n) / FPS / dur
    v = 1 + (peak - 1) * np.sin(np.pi * np.clip(u, 0, 1)) ** 2   # bell curve: 1x → peak → 1x, smooth at both ends
    return np.concatenate([[0], np.cumsum(v[:-1]) / FPS])


def prep(clip, t0, length, eq=""):
    """60 fps, graded, 1080x1920 window [t0, t0+length] of a clip. Cached by content key. The length is rounded up
    to the next half second, so a change of tempo (a few % on every segment) reuses the prepared windows."""
    length = math.ceil(length * 2) / 2
    key = hashlib.sha1(json.dumps([clip, round(t0, 3), round(length, 3), eq, GRADE, MI]).encode()).hexdigest()[:16]
    out = os.path.join(CACHE, f"src_{os.path.basename(clip).split('.')[0]}_{key}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return out
    mi = "fps=60" if os.environ.get("BETO_FLUIDE_DRAFT") else MI   # draft: frames repeated, for a quick layout test
    key += "d" if os.environ.get("BETO_FLUIDE_DRAFT") else ""
    out = os.path.join(CACHE, f"src_{os.path.basename(clip).split('.')[0]}_{key}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return out
    vf = f"scale={W}:{H}:flags=lanczos,fps=24,{mi},{GRADE}" + (f",{eq}" if eq else "") + ",format=yuv420p"
    if "IMG_" in os.path.basename(clip):   # iPhone 60 fps: no need to invent frames
        vf = f"scale={W}:{H}:flags=lanczos,fps=60,{GRADE}" + (f",{eq}" if eq else "") + ",format=yuv420p"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-t", f"{length + 0.2:.3f}",
                    "-i", clip, "-vf", vf, "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "10",
                    out + ".tmp.mp4"], check=True)
    os.replace(out + ".tmp.mp4", out)
    return out


class Reader:
    """Sequential reader of a prepared 60 fps window; frame(t) blends the two nearest frames (sub-frame time)."""

    def __init__(self, path):
        self.p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-f", "rawvideo",
                                   "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.buf, self.n = {}, -1
        self.last = None

    def _get(self, i):
        while self.n < i:
            raw = self.p.stdout.read(W * H * 3)
            if len(raw) < W * H * 3:
                break
            self.n += 1
            self.last = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
            self.buf[self.n] = self.last
            self.buf.pop(self.n - 3, None)
        return self.buf.get(i, self.last)

    def frame(self, t):
        x = max(0.0, t * FPS)
        i = int(x)
        a = x - i
        f0 = self._get(i)
        if a < 0.02:
            return f0
        f1 = self._get(i + 1)
        return (f0.astype(np.float32) * (1 - a) + f1.astype(np.float32) * a).astype(np.uint8)

    def close(self):
        self.p.stdout.close()
        self.p.wait()


def center_of(clip, start, dur):
    fr, pfps = proxy_frames(clip)
    return ring_center(fr, int(start * pfps), int((start + dur) * pfps))


# ---------------------------------------------------------------- drawing helpers

def font(kind, size):
    return ImageFont.truetype(SERIF if kind == "serif" else SANS, size)


def text_layer(text, kind, size, color, tracking=0.0, shadow=False):
    """RGBA image of a text (with optional letter spacing and a soft shadow for text over footage)."""
    f = font(kind, size)
    pad = int(size * 0.6)
    widths = [f.getlength(c) for c in text]
    tw = int(sum(widths) + tracking * size * max(0, len(text) - 1)) + 2 * pad
    asc, desc = f.getmetrics()
    th = asc + desc + 2 * pad
    lay = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x = pad
    for c, wc in zip(text, widths):
        d.text((x, pad), c, font=f, fill=color + (255,))
        x += wc + tracking * size
    if shadow:
        a = lay.split()[3].filter(ImageFilter.GaussianBlur(size * 0.08))
        sh = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        sh.putalpha(a.point(lambda v: int(v * 0.55)))
        base = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        base.alpha_composite(sh, (0, 3))
        base.alpha_composite(lay)
        lay = base
    arr = np.asarray(lay).astype(np.float32)
    return arr, pad


def paste_layer(frame, layer, pad, x, y, alpha):
    """Alpha-composite an RGBA float layer onto a float frame; (x, y) = top-left of the text box (pad excluded)."""
    if alpha <= 0.002:
        return
    lh, lw = layer.shape[:2]
    x0, y0 = int(round(x)) - pad, int(round(y)) - pad
    fx0, fy0 = max(0, x0), max(0, y0)
    fx1, fy1 = min(W, x0 + lw), min(H, y0 + lh)
    if fx1 <= fx0 or fy1 <= fy0:
        return
    sub = layer[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0]
    a = sub[..., 3:4] / 255.0 * alpha
    reg = frame[fy0:fy1, fx0:fx1]
    reg *= (1 - a)
    reg += sub[..., :3] * a


class Texts:
    """Texts of a segment: each fades in over 0.45 s while rising 18 px (ease-out), from its time t."""

    def __init__(self, items, default_color=(255, 255, 255), shadow=True):
        self.items = []
        for tx in items:
            if not tx.get("text"):
                continue
            col = tuple(tx.get("rgb", default_color))
            lay, pad = text_layer(tx["text"], tx.get("font", "serif"), tx.get("size", 60), col,
                                  tracking=tx.get("tracking", 0.12 if tx.get("font") == "sans" else 0.0),
                                  shadow=shadow and tx.get("shadow", True))
            tw = lay.shape[1] - 2 * pad
            x = tx.get("x", "center")
            x = (W - tw) / 2 if x == "center" else (W - 90 - tw if x == "right" else float(x))
            self.items.append((lay, pad, x, tx["y"], tx.get("t", 0.1), tx.get("fade", 0.45)))

    def draw(self, frame, tc):
        for lay, pad, x, y, t0, fd in self.items:
            e = ease_out((tc - t0) / fd)
            paste_layer(frame, lay, pad, x, y + 18 * (1 - e), e)


def vignette_mask():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 * 0.55 + ((yy - H / 2) / (H / 2)) ** 2 * 0.45)
    return (1 - 0.30 * np.clip(r, 0, 1.4) ** 2.2)[..., None].astype(np.float32)


VIG = None


def zoom_window(img, z, fx, fy, out_w, out_h):
    """Sub-pixel crop/zoom of a uint8 frame: a window of aspect out_w:out_h, 1/z of the frame width (or height),
    centred on (fx, fy) in source pixels, kept inside the frame, resampled bicubic to out_w x out_h."""
    sw = W / z
    sh = sw * out_h / out_w
    if sh > H:   # very tall outputs (strips): the window takes the full height instead
        sh = H
        sw = sh * out_w / out_h
    left = min(max(fx - sw / 2, 0), W - sw)
    top = min(max(fy - sh / 2, 0), H - sh)
    im = Image.fromarray(img)
    return np.asarray(im.transform((out_w, out_h), Image.AFFINE, (sw / out_w, 0, left, 0, sh / out_h, top),
                                   resample=Image.BICUBIC))


# ---------------------------------------------------------------- segments

class Shot:
    def __init__(self, s, dur, t_in):
        self.s, self.dur, self.t_in = s, dur, t_in
        self.tmap = speed_map(s.get("speed", 1.0), dur)
        self.src_len = float(self.tmap[-1]) + 0.1
        cx, cy = s.get("center") or center_of(s["clip"], s["start"], self.src_len)
        self.fx, self.fy = cx * W, cy * H
        self.texts = Texts(s.get("texts", []))
        self.needs = [(s["clip"], s["start"], self.src_len, s.get("eq", ""))]

    def open(self, paths):
        self.r = Reader(paths[0])

    def frame(self, tl):
        i = min(len(self.tmap) - 1, int(round(tl * FPS)))
        src = self.r.frame(float(self.tmap[i]))
        z0, z1 = self.s.get("zoom", [1.0, 1.08])
        z = z0 + (z1 - z0) * ease(tl / self.dur)
        f = zoom_window(src, z, self.fx, self.fy, W, H).astype(np.float32)
        if self.s.get("vignette", True):
            f *= VIG
        self.texts.draw(f, tl - self.t_in / 2)
        return f

    def close(self):
        self.r.close()


class Page:
    """Cream magazine page: 900x1350 inset at y=330 (cross-fading on the beat between its insets), titles."""

    def __init__(self, s, dur, t_in, beat):
        self.s, self.dur, self.t_in = s, dur, t_in
        self.ins = s.get("insets") or [[s["clip"], s["start"]]]
        self.share = dur / len(self.ins)
        self.cent = []
        self.needs = []
        for clip, st in self.ins:
            cx, cy = s.get("center") or center_of(clip, st, self.share)
            self.cent.append((cx * W, cy * H))
            self.needs.append((clip, st, self.share + 0.45, s.get("eq", "")))
        bare = s.get("bare", False)
        items = [{"text": s.get("title", ""), "font": "serif", "size": 138, "y": 150, "t": 0.0, "rgb": INK}]
        if not bare:
            items += [{"text": s.get("num", ""), "font": "sans", "size": 28, "y": 92, "x": "90", "t": -0.2,
                       "rgb": MUTED},
                      {"text": "BETO JEWELRY", "font": "sans", "size": 28, "y": 92, "x": "right", "t": -0.2,
                       "rgb": MUTED}]
        if s.get("sub"):
            items.append({"text": s["sub"], "font": "sans", "size": s.get("sub_size", 34), "y": 1745, "t": 0.35,
                          "rgb": INK})
        self.texts = Texts(items, shadow=False)
        base = np.empty((H, W, 3), np.float32)
        base[:] = CREAM
        base[1712:1714, 90:990] = np.array(CREAM) * 0.65 + np.array(INK) * 0.35
        self.base = base

    def open(self, paths):
        self.rs = [Reader(p) for p in paths]

    XF = 0.25   # cross-fade between two insets of the same page, centred on the beat

    def _span(self, k):
        a0 = k * self.share - (self.XF / 2 if k > 0 else 0)
        a1 = (k + 1) * self.share + (self.XF / 2 if k < len(self.ins) - 1 else 1.0)
        return a0, a1

    def _inset(self, k, tl):
        u = tl - self._span(k)[0]   # each inset plays from its own start, from the first frame it is visible
        cx, cy = self.cent[k]
        z = 1.0 + (self.s.get("zin", 1.08) - 1.0) * ease(u / (self.share + self.XF))
        return zoom_window(self.rs[k].frame(u), z, cx, cy, 900, 1350).astype(np.float32)

    def frame(self, tl):
        f = self.base.copy()
        vis = [k for k in range(len(self.ins)) if self._span(k)[0] <= tl < self._span(k)[1]] or [len(self.ins) - 1]
        if len(vis) == 1:
            ins = self._inset(vis[0], tl)
        else:
            k = vis[0]
            e = ease((tl - ((k + 1) * self.share - self.XF / 2)) / self.XF)
            ins = self._inset(k, tl) * (1 - e) + self._inset(k + 1, tl) * e
        f[330:1680, 90:990] = ins
        self.texts.draw(f, tl - self.t_in / 2)
        return f

    def close(self):
        for r in self.rs:
            r.close()


class Strips:
    """3 to 5 strips (1400 px tall) on cream, each sliding up and fading in (eased), one after the other."""

    def __init__(self, s, dur, t_in):
        self.s, self.dur, self.t_in = s, dur, t_in
        m = len(s["clips"])
        self.gap = 12 if m <= 3 else 10
        self.pw = (W - 48 - self.gap * (m - 1)) // m
        self.left = (W - (self.pw * m + self.gap * (m - 1))) // 2
        self.ph, self.top = 1400, 270
        self.cent, self.needs = [], []
        for clip, st in s["clips"]:
            cx, cy = center_of(clip, st, dur)
            self.cent.append((cx * W, cy * H))
            self.needs.append((clip, st, dur + 0.2, s.get("eq", "")))
        self.texts = Texts([{"text": s.get("title", ""), "font": "serif", "size": 104, "y": 112, "t": 0.05,
                             "rgb": INK},
                            {"text": s.get("sub", ""), "font": "sans", "size": 32, "y": 1738, "t": 0.6, "rgb": INK}],
                           shadow=False)

    def open(self, paths):
        self.rs = [Reader(p) for p in paths]

    def frame(self, tl):
        f = np.empty((H, W, 3), np.float32)
        f[:] = CREAM
        st = self.s.get("stagger", 0.16)
        for k, r in enumerate(self.rs):
            e = ease_cubic((tl - self.t_in / 2 + 0.25 - k * st) / 0.5)
            src = r.frame(tl)
            if e <= 0:
                continue
            cx, cy = self.cent[k]
            z = 1.0 + 0.06 * ease(tl / self.dur)
            # the strip shows a column of the frame centred on the ring: zoom so its height fits the frame height
            p = zoom_window(src, z * (W / (H * self.pw / self.ph)), cx, cy, self.pw, self.ph).astype(np.float32)
            y = self.top + 90 * (1 - e)
            yi = int(round(y))
            x = self.left + k * (self.pw + self.gap)
            reg = f[yi:yi + self.ph, x:x + self.pw]
            hh = reg.shape[0]
            reg[:] = reg * (1 - e) + p[:hh] * e
        self.texts.draw(f, tl - self.t_in / 2)
        return f

    def close(self):
        for r in self.rs:
            r.close()


class Card:
    """Black closing card: the official logo tinted cream, then the lines (fades, ease-out)."""

    def __init__(self, s, dur, t_in):
        c = s["card"]
        self.dur, self.t_in = dur, t_in
        logo = Image.open(LOGO).convert("RGBA")
        lw = c.get("logo_w", 420)
        logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
        a = np.asarray(logo)[..., 3:4].astype(np.float32)
        lay = np.concatenate([np.ones(a.shape[:2] + (3,), np.float32) * np.array(CARD_INK, np.float32), a], axis=2)
        self.logo = (lay, (W - lay.shape[1]) / 2, (H - lay.shape[0]) / 2 + c.get("logo_y", -360))
        items = []
        for ln in c.get("lines", []):
            items.append({"text": ln["text"], "font": "serif" if ln.get("font") == "serif_italic" else "sans",
                          "size": ln.get("size", 46), "y": H / 2 + ln.get("y", 150), "t": ln.get("t", 0.9),
                          "rgb": CARD_INK, "fade": 0.6})
        self.texts = Texts(items, shadow=False)
        self.needs = []

    def open(self, paths):
        pass

    def frame(self, tl):
        f = np.zeros((H, W, 3), np.float32)
        tc = tl - self.t_in / 2
        lay, x, y = self.logo
        e = ease_out((tc - 0.05) / 0.8)
        paste_layer(f, lay, 0, x, y + 14 * (1 - e), e)
        self.texts.draw(f, tc)
        return f

    def close(self):
        pass


# ---------------------------------------------------------------- transitions (p: 0 → 1 over the transition)

def box_blur(f, length, axis):
    """Box blur of a float frame along one axis (motion blur), length in pixels, via cumulative sums."""
    L = int(round(length))
    if L < 2:
        return f
    c = np.cumsum(f, axis=axis, dtype=np.float32)
    pad = [(0, 0)] * 3
    pad[axis] = (L, 0)
    c = np.pad(c, pad, mode="edge")
    n = f.shape[axis]
    sl_hi = [slice(None)] * 3
    sl_lo = [slice(None)] * 3
    sl_hi[axis] = slice(L, L + n)
    sl_lo[axis] = slice(0, n)
    out = (c[tuple(sl_hi)] - c[tuple(sl_lo)]) / L
    # recentre the blur (shift by L/2)
    return np.roll(out, -(L // 2), axis=axis)


def gblur(f, r):
    if r < 0.6:
        return f
    im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32)


def scale_about_center(f, z):
    if abs(z - 1) < 1e-3:
        return f
    im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    sw, sh = W / z, H / z
    return np.asarray(im.transform((W, H), Image.AFFINE, (sw / W, 0, (W - sw) / 2, 0, sh / H, (H - sh) / 2),
                                   resample=Image.BICUBIC)).astype(np.float32)


def transition(kind, a, b, p, T):
    dp = 1.0 / (T * FPS)
    if kind == "dissolve":
        e = ease(p)
        return a * (1 - e) + b * e
    if kind == "flash":
        e = ease(p)
        w = 0.7 * math.sin(math.pi * p) ** 2
        return (a * (1 - e) + b * e) * (1 - w) + 255 * w
    if kind in ("push", "whip"):
        e, e2 = ease_cubic(p), ease_cubic(p + dp)
        axis = 0 if kind == "push" else 1
        size = H if axis == 0 else W
        off = int(round(e * size))
        v = (e2 - e) * size
        out = np.empty_like(a)
        if axis == 0:
            out[:H - off] = a[off:]
            out[H - off:] = b[:off]
        else:   # whip: the new shot comes from the right
            out[:, :W - off] = a[:, off:]
            out[:, W - off:] = b[:, :off]
        return box_blur(out, min(v * (0.55 if kind == "push" else 0.9), 160), axis)
    if kind == "zoom":
        e = ease(p)
        za, zb = 1 + 0.45 * ease_cubic(p), 1.25 - 0.25 * ease_cubic(p)
        r = 14 * math.sin(math.pi * p)
        return gblur(scale_about_center(a, za), r) * (1 - e) + gblur(scale_about_center(b, zb), r) * e
    raise ValueError(kind)


# ---------------------------------------------------------------- render

def render(spec, outdir):
    global VIG, CACHE
    os.makedirs(outdir, exist_ok=True)
    CACHE = CACHE or os.path.join(outdir, "_cache")
    os.makedirs(CACHE, exist_ok=True)
    VIG = vignette_mask()
    beat = 60.0 / spec["bpm"]
    segs = spec["segments"]
    n = len(segs)
    T = [T_DEF.get(s.get("tr", "dissolve"), 0.5) if k < n - 1 else 0 for k, s in enumerate(segs)]
    # B[k] = beat where segment k's content starts; the transition into k is centred on it
    B = [0.0]
    for s in segs[:-1]:
        B.append(B[-1] + s["beats"] * beat)
    objs, starts, ends = [], [], []
    for k, s in enumerate(segs):
        t_in = T[k - 1] if k else 0.0
        st = B[k] - t_in / 2
        en = (B[k + 1] + T[k] / 2) if k < n - 1 else B[k] + s["card"]["dur"]
        dur = en - st
        o = {"shot": lambda: Shot(s, dur, t_in), "page": lambda: Page(s, dur, t_in, beat),
             "tri": lambda: Strips(s, dur, t_in), "card": lambda: Card(s, dur, t_in)}[s["type"]]()
        objs.append(o)
        starts.append(st)
        ends.append(en)
    total = ends[-1]
    # 1) prepare every source window (60 fps MCI + grade), in parallel
    jobs = [(k, j, need) for k, o in enumerate(objs) for j, need in enumerate(o.needs)]
    paths = {}
    with ThreadPoolExecutor(int(os.environ.get("BETO_FLUIDE_JOBS", "3"))) as ex:
        futs = {(k, j): ex.submit(prep, *need) for k, j, need in jobs}
        for key, fu in futs.items():
            paths[key] = fu.result()
    print(f"  sources ready ({len(jobs)} windows)", flush=True)
    # 2) compose every frame
    app = os.path.join(outdir, f"{spec['name']}_APP.mp4")
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow",
                            "-crf", "16", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                            "-colorspace", "bt709", "-movflags", "+faststart", app], stdin=subprocess.PIPE)
    opened = set()
    nframes = int(round(total * FPS))
    for i in range(nframes):
        t = i / FPS
        act = [k for k in range(n) if starts[k] <= t < ends[k] or (k == n - 1 and t >= starts[k])]
        for k in act:
            if k not in opened:
                objs[k].open([paths[(k, j)] for j in range(len(objs[k].needs))])
                opened.add(k)
        if len(act) == 1:
            k = act[0]
            f = objs[k].frame(t - starts[k])
        else:
            k = act[0]
            a = objs[k].frame(t - starts[k])
            b = objs[k + 1].frame(t - starts[k + 1])
            p = (t - starts[k + 1]) / T[k]
            f = transition(segs[k].get("tr", "dissolve"), a, b, p, T[k])
        # fade in from black at the very start, out at the end
        if t < 0.25:
            f = f * ease(t / 0.25)
        if t > total - 0.5:
            f = f * ease((total - t) / 0.5)
        enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
        for k in list(opened):
            if t >= ends[k] and k != n - 1:
                objs[k].close()
                opened.discard(k)
        if i % 120 == 0:
            print(f"  frame {i}/{nframes}", flush=True)
    enc.stdin.close()
    enc.wait()
    for k in opened:
        objs[k].close()
    mus = os.path.join(os.environ.get("BETO_MUSIC_DIR", "."), spec["music"])
    final = os.path.join(outdir, f"{spec['name']}.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", app, "-ss", str(spec.get("music_start", 0)),
                    "-i", mus, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af",
                    (f"atempo={spec['music_atempo']}," if spec.get("music_atempo") else "") +
                    f"afade=t=in:d=0.15,afade=t=out:st={total - 1.6:.2f}:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", final],
                   check=True)
    return total


if __name__ == "__main__":
    sp = json.load(open(sys.argv[1]))
    print(sp["name"], f"{render(sp, sys.argv[2]):.2f}s")
