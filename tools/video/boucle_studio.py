"""Format A « boucle produit » from the 4K turntable clips, with the studio grade of studio_clip.py (Rayane, 1 Dec 2026:
photos « pas assez de profondeur », videos « too dark » → level medium), in 9:16 for Reels (2 Dec 2026).

- every shot is a crop of the native 4K frame (no upscaling: crop >= 1080 px wide), graded with a tone curve measured
  once per shot (no flicker), local contrast, warmer gold, sharpening on the ring only, light vignette;
- hard cuts on the beat of the music (beats.py); the last shot matches the first one so the reel loops;
- one line of text at most (the hook), REGLES_CONTENU.md §6, format A;
- with music (Mixkit, free licence, -14 LUFS) for a trial reel published by the tool, or without (_APP) for Rayane, who
  adds a trending song in the Instagram app.

usage: boucle_studio.py SPEC.json
SPEC fields: out, music (optional), bpm (read from the music when omitted), music_start (optional),
  shots [{src, start, beats, crop "w:h:x:y" in the 4K frame}], texts [{text, y, t0, t1, size, font, tracking}]
"""
import json, os, subprocess, sys
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import beats  # noqa: E402
import fluide  # noqa: E402  (text_layer, paste_layer: same fonts and shadow as the other edits)

OW, OH, FPS = 1080, 1920, 24
LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)
YS = [0.0, 0.06, 0.15, 0.44, 0.67, 0.83, 0.955, 0.99]   # level "medium" of studio_clip.py
VS = 0.13
yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32)
RR = np.sqrt(((xx / (OW - 1)) - 0.5) ** 2 + ((yy / (OH - 1)) - 0.5) ** 2) / 0.7071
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
    return np.clip((sharp * r3 + soft * (1 - r3)) * VIG, 0, 1)


def frames(src, ss, dur, crop):
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{dur + 0.2:.3f}", "-i", src,
                          "-vf", f"crop={crop},scale={OW}:{OH}:flags=lanczos,fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb48le", "-"], stdout=subprocess.PIPE)
    n = OW * OH * 6
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint16).reshape(OH, OW, 3).astype(np.float32) / 65535.0
    p.stdout.close(); p.wait()


def render(spec):
    beat = 60.0 / spec["bpm"]
    texts = []
    for tx in spec.get("texts", []):
        lay, pad = fluide.text_layer(tx["text"], tx.get("font", "serif"), tx.get("size", 76), (255, 255, 255),
                                     tracking=tx.get("tracking", 0.0), shadow=True)
        tw = lay.shape[1] - 2 * pad
        texts.append((lay, pad, (OW - tw) / 2, tx["y"], tx["t0"], tx["t1"]))
    silent = spec["out"].replace(".mp4", "_APP.mp4")
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow",
                            "-crf", "16", "-pix_fmt", "yuv420p", "-profile:v", "high", "-color_primaries", "bt709",
                            "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", silent],
                           stdin=subprocess.PIPE)
    t = 0.0
    for sh in spec["shots"]:
        nfr = int(round(sh["beats"] * beat * FPS))
        curve = None
        k = 0
        for f in frames(sh["src"], sh["start"], sh["beats"] * beat, sh["crop"]):
            if k >= nfr:
                break
            if curve is None:
                lum = f @ LUMA; bd = OH // 12
                bg = float(np.median(np.concatenate([lum[:bd].ravel(), lum[-bd:].ravel(),
                                                     lum[:, :bd].ravel(), lum[:, -bd:].ravel()])))
                curve = make_curve(min(max(bg, 0.08), 0.45))
            g = grade(f, curve) * 255.0
            tc = t + k / FPS
            for lay, pad, x, y, t0, t1 in texts:
                a = min(1.0, (tc - t0) / 0.3, (t1 - tc) / 0.25)
                if a > 0:
                    fluide.paste_layer(g, lay, pad, x, y - 14 * (1 - min(1.0, (tc - t0) / 0.3)), a)
            enc.stdin.write((np.clip(g, 0, 255) + 0.5).astype(np.uint8).tobytes())
            k += 1
        t += nfr / FPS
    enc.stdin.close(); enc.wait()
    if spec.get("music"):
        dur = t
        fade = max(dur - 0.6, 0)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", silent, "-ss", f"{spec['music_start']:.3f}",
                        "-i", spec["music"], "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", f"afade=t=out:st={fade:.2f}:d=0.6,loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{dur:.3f}", "-movflags", "+faststart",
                        spec["out"]], check=True)
    print("done", spec["out"], f"{t:.2f}s")


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    if spec.get("music") and "music_start" not in spec:
        info = beats.analyze(spec["music"])
        spec["bpm"] = info["bpm"]
        n = sum(s["beats"] for s in spec["shots"])
        spec["music_start"] = beats.best_start(info, n * 60.0 / info["bpm"])
    render(spec)
