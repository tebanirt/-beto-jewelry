"""6-second Marketplace clip with the same studio grade as the photos (studio.py): front part, 0.5 s dissolve,
back part, 1080x1350 (4:5), 24 fps. The background level is measured once per part, so the grade does not flicker.
usage: gradevid.py OUT FRONT fs fd BACK bs bd CROP_F CROP_B   (crop = w:h:x:y in source pixels)"""
import sys, os, subprocess, numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator

OW, OH = 1080, 1350
LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)
yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32)
RR = np.sqrt(((xx / (OW - 1)) - 0.5) ** 2 + ((yy / (OH - 1)) - 0.5) ** 2) / 0.7071
LEVELS = {  # output tone points (bg, mid, 0.6, 0.75, 0.9) and vignette strength
    "dark":   ([0.0, 0.025, 0.07, 0.36, 0.60, 0.79, 0.94, 0.99], 0.22),
    "medium": ([0.0, 0.06, 0.15, 0.44, 0.67, 0.83, 0.955, 0.99], 0.13),
    "bright": ([0.0, 0.09, 0.22, 0.50, 0.72, 0.86, 0.965, 0.99], 0.08),
}
LEVEL = os.environ.get("BETO_LEVEL", "medium")
YS, VS = LEVELS[LEVEL]
VIG = (1 - VS * RR ** 2.2)[..., None]


def make_curve(bg):
    xs = [0.0, bg * 0.55, bg, bg + 0.5 * (0.6 - bg), 0.6, 0.75, 0.9, 1.0]
    return PchipInterpolator(xs, YS)


def grade(c, curve):
    c = np.clip(curve(np.clip(c, 0, 1)), 0, 1).astype(np.float32)
    lum = c @ LUMA
    ring = np.clip((gaussian_filter(lum, 3) - (YS[2] + 0.05)) / 0.12, 0, 1)
    det = lum - gaussian_filter(lum, OH / 90)
    c = c * (1 + 0.45 * det * ring / np.maximum(lum, 1e-3))[..., None]
    m = np.clip((np.minimum(c[..., 0], c[..., 1]) - c[..., 2]) * 5, 0, 1)[..., None]
    mean = c.mean(axis=2, keepdims=True)
    c = mean + (c - mean) * (1 + 0.22 * m)
    soft = gaussian_filter(c, (2.0, 2.0, 0))
    sharp = c + 0.7 * (c - gaussian_filter(c, (1.0, 1.0, 0)))
    r3 = ring[..., None]
    c = (sharp * r3 + soft * (1 - r3)) * VIG
    return np.clip(c, 0, 1)


def part(src, ss, dur, crop, out):
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", src, "-vf",
                            f"crop={crop},scale={OW}:{OH}:flags=lanczos,fps=24", "-f", "rawvideo", "-pix_fmt", "rgb48le", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", "24",
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p", out],
                           stdin=subprocess.PIPE)
    n = OW * OH * 3 * 2
    curve = None
    while True:
        buf = dec.stdout.read(n)
        if len(buf) < n:
            break
        f = np.frombuffer(buf, np.uint16).reshape(OH, OW, 3).astype(np.float32) / 65535.0
        if curve is None:
            lum = f @ LUMA; bd = OH // 12
            bg = float(np.median(np.concatenate([lum[:bd].ravel(), lum[-bd:].ravel(), lum[:, :bd].ravel(), lum[:, -bd:].ravel()])))
            curve = make_curve(min(max(bg, 0.08), 0.45))
        enc.stdin.write((grade(f, curve) * 255 + 0.5).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()


if __name__ == "__main__":
    out, ff, fs, fd, bf, bs, bd, cf, cb = sys.argv[1:10]
    pa, pb = out + ".a.mp4", out + ".b.mp4"
    part(ff, fs, fd, cf, pa)
    part(bf, bs, bd, cb, pb)
    off = float(fd) - 0.5
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pa, "-i", pb, "-filter_complex",
                    f"[0:v][1:v]xfade=transition=fade:duration=0.5:offset={off},format=yuv420p[v]", "-map", "[v]",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-movflags", "+faststart",
                    "-an", out], check=True)
    os.remove(pa); os.remove(pb)
    print("done", out)
