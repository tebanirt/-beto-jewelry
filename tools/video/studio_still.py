"""Studio-grade stills from the 4K turntable videos (Rayane, 1 Dec 2026: « trop saturées de blanc… pas assez de
profondeur… un peu blurry… une belle vue de face »).

- front frame: every frame in a window is scored on left/right symmetry of the ring (a true front view is symmetric)
  plus sharpness; the best one wins.
- no upscaling: the crop keeps the native 4K pixels (downscaled only if larger than 2048).
- grade: darker background (depth), S-curve, local contrast, warmer gold, highlight roll-off, fine sharpening on the
  ring only (the background is smoothed, not sharpened), light vignette. Nothing is added or removed from the ring.

usage: studio.py front VIDEO EXTENT t0 t1 OUT        (best front view between t0 and t1)
       studio.py at    VIDEO EXTENT t OUT            (a given time)"""
import sys, subprocess, numpy as np
from scipy.ndimage import gaussian_filter, laplace
from scipy.interpolate import PchipInterpolator
from PIL import Image

W, H, FPS = 2160, 3840, 24


def gray_frames(v, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a / FPS:.4f}", "-i", v, "-frames:v", str(b - a + 1),
                          "-vf", "scale=540:960,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 960, 540).astype(np.float32)


def box(e, i, n=3):
    w = e[max(i - n, 0):i + n + 1]
    return w[:, 0].min(), w[:, 1].max(), w[:, 2].min(), w[:, 3].max()


def front_index(v, ext, t0, t1):
    e = np.load(ext)
    a, b = int(t0 * FPS), min(int(t1 * FPS), len(e) - 1)
    fr = gray_frames(v, a, b)
    rows = []
    for k, g in enumerate(fr):
        i = a + k
        l, r, t, bt = (np.array(box(e, i, 0)) / 4).astype(int)
        cx = (l + r) // 2; hw = max((r - l) // 2, 8)
        crop = g[max(t, 0):bt + 1, max(cx - hw, 0):cx + hw]
        if crop.size < 400:
            continue
        m = crop - crop.mean()
        sym = (m * m[:, ::-1]).sum() / ((m * m).sum() + 1e-6)
        rows.append((i, sym, laplace(crop).var()))
    rows = np.array(rows)
    z = lambda x: (x - x.mean()) / (x.std() + 1e-9)
    s = z(rows[:, 1]) + 0.6 * z(rows[:, 2])
    j = int(np.argmax(s))
    return int(rows[j, 0]), rows[j, 1]


def grab(v, i):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{i / FPS:.4f}", "-i", v, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb48le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint16).reshape(H, W, 3).astype(np.float32) / 65535.0


def tight_box(img, bx):
    # bbox of the ring itself (bright metal and stone), not of its reflection on the mat
    l, r, t, b = [int(v) for v in bx]
    pad = 60
    l, t = max(l - pad, 0), max(t - pad, 0); r, b = min(r + pad, W - 1), min(b + pad, H - 1)
    lum = img[t:b + 1, l:r + 1] @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    lum = gaussian_filter(lum, 2)
    bg = float(np.median(np.concatenate([lum[:20].ravel(), lum[:, :20].ravel(), lum[:, -20:].ravel()])))
    thr = bg + 0.45 * (np.percentile(lum, 99.5) - bg)
    m = lum > thr
    cols = np.where(m.sum(0) > max(3, 0.01 * m.shape[0]))[0]; rows = np.where(m.sum(1) > max(3, 0.01 * m.shape[1]))[0]
    if len(cols) < 5 or len(rows) < 5:
        return bx
    return l + cols[0], l + cols[-1], t + rows[0], t + rows[-1]


def crop_sq(img, bx, air=1.6):
    l, r, t, b = tight_box(img, bx)
    side = int(min(W, max(r - l, b - t) * air)) // 2 * 2
    cx, cy = (l + r) / 2, (t + b) / 2
    x = int(np.clip(cx - side / 2, 0, W - side)); y = int(np.clip(cy - side / 2, 0, H - side))
    return img[y:y + side, x:x + side]


def grade(c):
    lum = c @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    n = c.shape[0]; bd = max(n // 12, 4)
    border = np.concatenate([lum[:bd].ravel(), lum[-bd:].ravel(), lum[:, :bd].ravel(), lum[:, -bd:].ravel()])
    bg = float(np.median(border))
    # tone curve: background down to deep charcoal, gentle S, highlights rolled off so facets keep some separation
    xs = [0.0, bg * 0.55, bg, bg + 0.5 * (0.6 - bg), 0.6, 0.75, 0.9, 1.0]
    ys = [0.0, 0.025, 0.07, 0.36, 0.60, 0.79, 0.94, 0.99]
    curve = PchipInterpolator(xs, ys)
    c = np.clip(curve(np.clip(c, 0, 1)), 0, 1).astype(np.float32)
    lum = c @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    # ring mask (soft): what is brighter than the new background
    ring = np.clip((gaussian_filter(lum, 3) - 0.11) / 0.12, 0, 1)
    # local contrast (depth) on the ring
    sig = n / 90
    det = lum - gaussian_filter(lum, sig)
    gain = 1 + 0.45 * det * ring / np.maximum(lum, 1e-3)
    c = c * gain[..., None]
    # warmer, richer gold (warm pixels only: R and G above B); pink and white stones untouched
    m = np.clip((np.minimum(c[..., 0], c[..., 1]) - c[..., 2]) * 5, 0, 1)[..., None]
    mean = c.mean(axis=2, keepdims=True)
    c = mean + (c - mean) * (1 + 0.22 * m)
    # background: smooth the grain; ring: fine sharpening (no halo on the background)
    soft = gaussian_filter(c, (2.6, 2.6, 0))
    fine = gaussian_filter(c, (1.1, 1.1, 0))
    sharp = c + 0.9 * (c - fine)
    r3 = ring[..., None]
    c = sharp * r3 + soft * (1 - r3)
    # light vignette for depth
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / (n - 1) - 0.5
    rr = np.sqrt(xx ** 2 + yy ** 2) / 0.7071
    c = c * (1 - 0.22 * rr ** 2.2)[..., None]
    return np.clip(c, 0, 1)


def save(c, out):
    im = Image.fromarray((c * 255 + 0.5).astype(np.uint8))
    if im.width > 2048:
        im = im.resize((2048, 2048), Image.LANCZOS)
    im.save(out, quality=95, subsampling=0, optimize=True)
    return im.width


if __name__ == "__main__":
    mode, v, ext = sys.argv[1:4]
    e = np.load(ext)
    if mode == "front":
        t0, t1, out = float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
        i, sym = front_index(v, ext, t0, t1)
        air = 1.38
    else:
        t, out = float(sys.argv[4]), sys.argv[5]
        i, sym = min(int(round(t * FPS)), len(e) - 1), 0
        air = float(sys.argv[6]) if len(sys.argv) > 6 else 1.5
    img = grab(v, i)
    c = grade(crop_sq(img, box(e, i), air))
    print(out, f"t={i / FPS:.2f}s sym={sym:.2f} px={save(c, out)}")
