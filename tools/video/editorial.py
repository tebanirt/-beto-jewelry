"""Editorial edit (« style magazine ») — Rayane, 29 nov. 2026: « fais un edit pro avec des belles transitions »,
from the example @adi_visuals006 (reel DTgPvLbk63L, an editorial-style beauty reel).

Cuts land on the beat of a licensed track; every cut is a designed transition (white flash, zoom, whip blur,
page slide). Between the rings, cream « magazine pages »: the clip inset in a frame, a serif italic title, a small
caps line and a page number. A triptych shows several rings side by side. The closing card reuses cadeau.card().

    python3 editorial.py <spec.json> <outdir>

spec = {"name": "...", "music": "228.mp3", "music_start": 18.251, "bpm": 103.36,
        "segments": [
          {"type": "shot", "clip": path, "start": 2.0, "beats": 4, "zoom": [1.0, 1.12], "ramp": false,
           "speed": 1.0, "center": optional [x, y], "blur": [[x, y, w, h], ...], "texts": [...], "tr": "fadewhite"},
          {"type": "page", "clip": path, "start": 2.0, "beats": 5, "num": "N°01", "title": "L'Ovale",
           "sub": "3,5 CARATS · HALO CACHÉ", "tr": "smoothup"},
          {"type": "tri", "clips": [[path, start], ...], "beats": 4, "title": "...", "sub": "...", "tr": "fade"},
          {"type": "card", "card": {cadeau.card spec}}]}
texts = [{"text": "...", "font": "serif"|"sans", "size": 100, "y": 250, "t": 0.1, "color": "white"}]
Writes <name>.mp4 (music) and <name>_APP.mp4 (silent, for a trending sound added in the app).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from boucle import GRADE, proxy_frames, ring_center  # noqa: E402
import cadeau  # noqa: E402

FPS = 24
W, H = 1080, 1920
SERIF = os.environ.get("BETO_SERIF_ITALIC", "")
SANS = os.environ.get("BETO_FONT", "")
CREAM, INK, MUTED = "0xEDE6DA", "0x2B2621", "0x6F6557"
T_DEF = {"fadewhite": 0.22, "zoomin": 0.3, "hblur": 0.22, "smoothup": 0.38, "fade": 0.35, "fadeblack": 0.45,
         "cut": 0.04}


def run(cmd):
    subprocess.run(cmd, check=True)


def esc(s):
    return s.replace("\\", "\\\\").replace(":", r"\:").replace("'", "’").replace("%", r"\%")


def dtext(tx, default_color="white"):
    """One drawtext: fades in at t over 0.45 s and rises 18 px; optional soft shadow on footage."""
    font = SERIF if tx.get("font", "serif") == "serif" else SANS
    t0 = tx.get("t", 0.1)
    col = tx.get("color", default_color)
    a = f"min(1,max(0,(t-{t0})/0.45))"
    y = f"{tx['y']}+18*(1-{a})"
    x = tx.get("x", "(w-text_w)/2")
    sh = ":shadowcolor=black@0.45:shadowx=0:shadowy=2" if col == "white" else ""
    return (f"drawtext=fontfile={font}:text='{esc(tx['text'])}':fontsize={tx.get('size', 60)}:fontcolor={col}:"
            f"x={x}:y='{y}':alpha='{a}'{sh}")


def center_of(clip, start, dur):
    fr, pfps = proxy_frames(clip)
    return ring_center(fr, int(start * pfps), int((start + dur) * pfps))


def source(idx, s, need):
    """Filter chain from input idx to [src{idx}]: trim, speed (or a fast→normal ramp), 24 i/s."""
    st, sp = s["start"], s.get("speed", 1.0)
    if s.get("ramp"):
        f, fast = s.get("ramp_frac", 0.45), s.get("ramp_speed", 2.4)
        d1 = need * f
        a1 = st + d1 * fast
        b1 = a1 + (need - d1) * sp + 0.2
        return (f"[{idx}:v]split=2[r{idx}a][r{idx}b];"
                f"[r{idx}a]trim={st:.3f}:{a1:.3f},setpts=(PTS-STARTPTS)/{fast},fps={FPS},"
                f"tmix=frames=3:weights='1 2 1'[q{idx}a];"
                f"[r{idx}b]trim={a1:.3f}:{b1:.3f},setpts=(PTS-STARTPTS)/{sp},fps={FPS}[q{idx}b];"
                f"[q{idx}a][q{idx}b]concat=n=2:v=1:a=0,trim=0:{need:.3f}[src{idx}]")
    return (f"[{idx}:v]trim={st:.3f}:{st + need * sp + 0.2:.3f},setpts=(PTS-STARTPTS)/{sp},fps={FPS},"
            f"trim=0:{need:.3f}[src{idx}]")


def zoom(z0, z1, n, cx, cy, out_w, out_h):
    """Eased push-in (smoothstep), on a 2x upscale so the motion stays smooth."""
    p = f"(on/{n})"
    z = f"({z0}+({z1}-{z0})*{p}*{p}*(3-2*{p}))"
    return (f"scale={out_w * 2}:{out_h * 2}:flags=lanczos,"
            f"zoompan=z='{z}':x='min(max(iw*{cx:.3f}-iw/zoom/2,0),iw-iw/zoom)':"
            f"y='min(max(ih*{cy:.3f}-ih/zoom/2,0),ih-ih/zoom)':d=1:s={out_w}x{out_h}:fps={FPS}")


def blur_chain(lbl, boxes, out):
    if not boxes:
        return f"[{lbl}]null[{out}]"
    parts, cur = [], lbl
    for k, (x, y, w, h) in enumerate(boxes):
        parts.append(f"[{cur}]split=2[bb{k}a][bb{k}b];[bb{k}b]crop={w}:{h}:{x}:{y},boxblur=22:3[bb{k}c];"
                     f"[bb{k}a][bb{k}c]overlay={x}:{y}[bb{k}o]")
        cur = f"bb{k}o"
    return ";".join(parts) + f";[{cur}]null[{out}]"


def encode(inputs, fc, last, out, dur):
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", f"[{last}]",
         "-t", f"{dur:.3f}", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", out])


def seg_shot(s, dur, out):
    n = max(1, round(dur * FPS))
    cx, cy = s.get("center") or center_of(s["clip"], s["start"], dur * s.get("speed", 1.0))
    z0, z1 = s.get("zoom", [1.0, 1.08])
    fc = source(0, s, dur) + ";" + blur_chain("src0", s.get("blur"), "bl")
    extra = f",{s['eq']}" if s.get("eq") else ""
    fc += (f";[bl]scale={W}:{H},{zoom(z0, z1, n, cx, cy, W, H)},{GRADE}{extra},"
           f"{'vignette=angle=PI/5:mode=forward,' if s.get('vignette', True) else ''}setsar=1[g]")
    last = "g"
    if s.get("texts"):
        fc += ";[g]" + ",".join(dtext(t) for t in s["texts"]) + "[t]"
        last = "t"
    encode(["-i", s["clip"]], fc, last, out, dur)
    return [round(cx, 3), round(cy, 3)]


def seg_page(s, dur, out):
    """Cream magazine page: 900x1350 inset (2:3) at y=330, serif title above, small caps line below.
    The inset can cut on the beat between several clips ("insets": [[clip, start], ...]) while the title stays."""
    insets = s.get("insets") or [[s["clip"], s["start"]]]
    share = dur / len(insets)
    inputs, fc, labels = [], [], []
    for k, (clip, st) in enumerate(insets):
        inputs += ["-i", clip]
        dk = share
        nk = max(1, round(dk * FPS))
        cx, cy = s.get("center") or center_of(clip, st, dk)
        ch = 1620
        y0 = int(min(max(cy * H - ch / 2, 0), H - ch))
        fc.append(source(k, {"start": st}, dk))
        fc.append(f"[src{k}]scale={W}:{H},crop={W}:{ch}:0:{y0},"
                  f"{zoom(1.0, s.get('zin', 1.1), nk, cx, (cy * H - y0) / ch, 900, 1350)},{GRADE}"
                  f"{',' + s['eq'] if s.get('eq') else ''},setsar=1[i{k}]")
        labels.append(f"[i{k}]")
    fc.append("".join(labels) + f"concat=n={len(insets)}:v=1:a=0[ins]")
    fc.append(f"color=c={CREAM}:s={W}x{H}:r={FPS}:d={dur:.3f}[bg];[bg][ins]overlay=90:330:shortest=1[pg]")
    bare = s.get("bare", False)   # short pages: no small labels (every text must stay on screen at least 2 s)
    texts = [
        {"text": "" if bare else s.get("num", ""), "font": "sans", "size": 30, "y": 92, "x": "90", "t": 0.05,
         "color": MUTED},
        {"text": "" if bare else "BETO JEWELRY", "font": "sans", "size": 30, "y": 92, "x": "w-text_w-90", "t": 0.05,
         "color": MUTED},
        {"text": s.get("title", ""), "font": "serif", "size": 138, "y": 150, "t": 0.12, "color": INK},
        {"text": s.get("sub", ""), "font": "sans", "size": s.get("sub_size", 34), "y": 1745, "t": 0.45, "color": INK},
    ]
    fc.append(f"[pg]drawbox=x=90:y=1712:w=900:h=2:color={INK}@0.35:t=fill"
              + "".join("," + dtext(t) for t in texts if t["text"]) + "[t]")
    encode(inputs, ";".join(fc), "t", out, dur)


def seg_tri(s, dur, out):
    """Strips side by side (3 to 5), 1400 px tall with 10 to 12 px gutters, sliding up one after the other."""
    n = max(1, round(dur * FPS))
    inputs, fc = [], []
    m = len(s["clips"])
    gap = 12 if m <= 3 else 10
    pw, ph, top = (W - 48 - gap * (m - 1)) // m, 1400, 270
    left = (W - (pw * m + gap * (m - 1))) // 2
    for k, (clip, st) in enumerate(s["clips"]):
        inputs += ["-i", clip]
        cx, cy = center_of(clip, st, dur)
        cw = round(H * pw / ph)
        x0 = int(min(max(cx * W - cw / 2, 0), W - cw))
        fc.append(source(k, {"start": st}, dur))
        fc.append(f"[src{k}]scale={W}:{H},crop={cw}:{H}:{x0}:0,{zoom(1.0, 1.08, n, 0.5, cy, pw, ph)},{GRADE},"
                  f"setsar=1[p{k}]")
    fc.append(f"color=c={CREAM}:s={W}x{H}:r={FPS}:d={dur:.3f}[bg0]")
    cur = "bg0"
    step = s.get("stagger", 0.29)
    for k in range(len(s["clips"])):
        x = left + k * (pw + gap)
        t0 = k * step
        fc.append(f"[{cur}][p{k}]overlay=x={x}:y='{top}+60*max(0,1-(t-{t0})/0.35)':"
                  f"enable='gte(t,{t0})':shortest=1[bg{k + 1}]")
        cur = f"bg{k + 1}"
    texts = [{"text": s.get("title", ""), "font": "serif", "size": 104, "y": 112, "t": 0.1, "color": INK},
             {"text": s.get("sub", ""), "font": "sans", "size": 32, "y": 1738, "t": 0.7, "color": INK}]
    fc.append(f"[{cur}]" + ",".join(dtext(t) for t in texts if t["text"]) + "[t]")
    encode(inputs, ";".join(fc), "t", out, dur)


def render(spec, outdir):
    os.makedirs(outdir, exist_ok=True)
    tmp = os.path.join(outdir, f"_{spec['name']}")
    os.makedirs(tmp, exist_ok=True)
    beat = 60.0 / spec["bpm"]
    segs = spec["segments"]
    parts, durs, trs = [], [], []
    for k, s in enumerate(segs):
        p = os.path.join(tmp, f"s{k:02d}.mp4")
        tr = s.get("tr", "fade")
        T = T_DEF.get(tr, 0.3)
        # a segment is rendered again only if its spec (or its length) changed since the last run
        d = s["card"]["dur"] if s["type"] == "card" else s["beats"] * beat + (T if k < len(segs) - 1 else 0)
        key = json.dumps([s, round(d, 4), SERIF, SANS], sort_keys=True, ensure_ascii=False)
        kf = p + ".key"
        if not (os.path.exists(p) and os.path.exists(kf) and open(kf).read() == key):
            if s["type"] == "card":
                cadeau.card(s["card"], p)
            else:
                # the next transition starts exactly on the beat: each part lasts its beats plus the overlap
                {"shot": seg_shot, "page": seg_page, "tri": seg_tri}[s["type"]](s, d, p)
            open(kf, "w").write(key)
        parts.append(p)
        durs.append(d)
        trs.append((tr, T))
        print(f"  {k:02d} {s['type']:5s} {d:5.2f}s {tr}", flush=True)
    inputs, fc, prev, acc = [], [], "0:v", durs[0]
    for p in parts:
        inputs += ["-i", p]
    for k in range(1, len(parts)):
        tr, T = trs[k - 1]
        xt = "fade" if tr == "cut" else tr
        fc.append(f"[{prev}][{k}:v]xfade=transition={xt}:duration={T:.3f}:offset={acc - T:.3f}[x{k}]")
        prev = f"x{k}"
        acc += durs[k] - T
    total = acc
    # film finish over everything: fine grain, then fade in/out (the vignette is per footage shot, never on the pages)
    fc.append(f"[{prev}]noise=alls=4:allf=t+u,"
              f"fade=t=in:st=0:d=0.25,fade=t=out:st={total - 0.5:.3f}:d=0.5,format=yuv420p[v]")
    app = os.path.join(outdir, f"{spec['name']}_APP.mp4")
    common = ["-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-color_primaries", "bt709",
              "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart"]
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]",
         "-t", f"{total:.3f}", "-an", *common, app])
    mus = os.path.join(os.environ.get("BETO_MUSIC_DIR", "."), spec["music"])
    final = os.path.join(outdir, f"{spec['name']}.mp4")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", app, "-ss", str(spec.get("music_start", 0)), "-i", mus,
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af",
         f"afade=t=in:d=0.15,afade=t=out:st={total - 1.6:.2f}:d=1.6,loudnorm=I=-14:TP=-1.5:LRA=11",
         "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", final])
    return total


if __name__ == "__main__":
    sp = json.load(open(sys.argv[1]))
    print(sp["name"], f"{render(sp, sys.argv[2]):.2f}s")
