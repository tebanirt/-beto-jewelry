#!/usr/bin/env python3
"""reel_cut.py : monte un reel vertical 1080 x 1920 a partir d'une fiche JSON.

Usage :
    python3 reel_cut.py specs/F01_secret_FR.json --clips /chemin/des/clips --out /chemin/de/sortie

Ce que fait l'outil :
  1. lit la fiche (liste de plans : clip, entree, duree, zoom, centre, texte) ;
  2. refuse la fiche si un texte ne reste pas assez longtemps a l'ecran
     (regle de Rayane : 0,7 s + 1 s par 13 caracteres, jamais moins de 2 s, 2,5 s pour l'accroche) ;
  3. recadre dans l'image d'origine (un zoom 2x dans de la 4K reste net), etalonne legerement,
     pose le texte dans la zone sure, coupe franc ;
  4. ecrit le .mp4 (H.264, 24 i/s, Rec.709, piste audio muette), une planche de controle .jpg
     (une image par plan) et une fiche .json de ce qui a ete rendu.

L'outil ne publie rien et ne modifie jamais les clips d'origine.
Dependances : ffmpeg, ffprobe, Python 3 avec Pillow.
"""
import argparse, hashlib, json, os, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 24
IVORY = (246, 241, 232, 255)
GOLD = (205, 176, 122, 255)
GRADE = "eq=contrast=1.07:saturation=1.14:gamma=0.97,unsharp=5:5:0.45:5:5:0.0"
SAFE_TOP, SAFE_BOTTOM = 250, 1560          # zone sans boutons d'Instagram
TEXT_CENTER_Y = 1425                        # texte vers 74 % de la hauteur
FONT_CSS = ("https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@400&family=Jost:wght@400")


def need_seconds(text, hook=False):
    """Duree minimale de lecture (regle du 18 nov. 2026)."""
    n = len(text.replace("\n", " ").strip())
    t = max(2.0, 0.7 + n / 13.0)
    return max(t, 2.5) if hook else t


def fonts(font_dir):
    os.makedirs(font_dir, exist_ok=True)
    bod, jost = os.path.join(font_dir, "BodoniModa-Regular.ttf"), os.path.join(font_dir, "Jost-Regular.ttf")
    if not (os.path.exists(bod) and os.path.exists(jost)):
        css = urllib.request.urlopen(FONT_CSS, timeout=30).read().decode()
        blocks = re.findall(r"font-family: '([^']+)';.*?url\((https://[^)]+)\)", css, flags=re.S)
        for fam, url in blocks:
            dest = bod if fam.startswith("Bodoni") else jost
            if not os.path.exists(dest):
                urllib.request.urlretrieve(url, dest)
    return bod, jost


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    s = j["streams"][0]
    w, h = s["width"], s["height"]
    rot = 0
    for sd in s.get("side_data_list", []):
        rot = int(sd.get("rotation", 0) or 0)
    if abs(rot) in (90, 270):
        w, h = h, w
    return w, h, float(j["format"]["duration"])


def crop_filter(sw, sh, z=1.0, cx=0.5, cy=0.5):
    """Recadre une fenetre 9:16 de la source, zoom z, centre (cx, cy) entre 0 et 1."""
    base_h = min(sh, sw * H / W)
    base_w = base_h * W / H
    cw = int(base_w / z) // 2 * 2
    ch = int(base_h / z) // 2 * 2
    x = min(max(int(cx * sw - cw / 2), 0), sw - cw)
    y = min(max(int(cy * sh - ch / 2), 0), sh - ch)
    return f"crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos", sw / cw


def wrap(d, txt, f, maxw):
    out = []
    for para in txt.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw:
                cur = t
            else:
                out.append(cur); cur = w
        out.append(cur)
    if len(out) == 2:                         # deux lignes equilibrees, sans mot orphelin
        words = " ".join(out).split(" "); best = None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            if b in ("?", "!", ":"):
                continue
            m = max(d.textlength(a, font=f), d.textlength(b, font=f))
            if m <= maxw and (best is None or m < best[0]):
                best = (m, [a, b])
        if best:
            out = best[1]
    return out


def tracked(d, xy, txt, f, fill, tr):
    x, y = xy
    for ch in txt:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + tr


def tracked_w(d, txt, f, tr):
    return sum(d.textlength(ch, font=f) + tr for ch in txt) - tr


def text_png(shot, out, bod, jost):
    main, sub, mark = shot.get("text", ""), shot.get("sub", ""), shot.get("wordmark", "")
    cy = shot.get("text_y", TEXT_CENTER_Y)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(bod, 68); fs = ImageFont.truetype(jost, 27); fw = ImageFont.truetype(bod, 58)
    lines = wrap(d, main, f, 840) if main else []
    lh = 82
    block = lh * len(lines) + (58 if sub else 0) + (106 if mark else 0)
    y = cy - block // 2
    if y < SAFE_TOP or y + block > SAFE_BOTTOM:
        raise SystemExit(f"Texte hors de la zone sure (y de {y} a {y + block}) : {main or mark!r}")
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    items = []                                  # (x, y, texte, police, couleur, espacement)
    yy = y
    if mark:
        ww = tracked_w(d, mark, fw, 10); items.append(((W - ww) / 2, yy, mark, fw, IVORY, 10)); yy += 106
    for ln in lines:
        wl = d.textlength(ln, font=f); items.append(((W - wl) / 2, yy, ln, f, IVORY, 0)); yy += lh
    if sub:
        ws = tracked_w(d, sub, fs, 6); items.append(((W - ws) / 2, yy + 18, sub, fs, GOLD, 6))
    for x, yy2, t, ft, _, tr in items:
        tracked(ds, (x, yy2 + 3), t, ft, (0, 0, 0, 210), tr)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(im)
    for x, yy2, t, ft, col, tr in items:
        tracked(d, (x, yy2), t, ft, col, tr)
    im.save(out)


def check(spec, clips):
    """Controle de qualite avant rendu. Renvoie la liste des erreurs."""
    errs = []
    for i, s in enumerate(spec["shots"]):
        path = os.path.join(clips, s["clip"] + s.get("ext", ".mov"))
        if not os.path.exists(path):
            errs.append(f"plan {i + 1} : clip introuvable {path}"); continue
        sw, sh, dur = probe(path)
        if s["ss"] + s["d"] > dur + 0.01:
            errs.append(f"plan {i + 1} : {s['clip']} dure {dur:.2f} s, la coupe demande jusqu'a {s['ss'] + s['d']:.2f} s")
        if s["d"] < 2.0:
            errs.append(f"plan {i + 1} : aucun plan sous 2 s (ici {s['d']} s)")
        _, real_zoom = crop_filter(sw, sh, s.get("z", 1), s.get("cx", .5), s.get("cy", .5))
        if (sw / real_zoom) < W:
            errs.append(f"plan {i + 1} : zoom {s.get('z')} agrandit l'image au-dela de sa resolution")
        txt = " ".join(x for x in (s.get("text", ""), s.get("sub", "")) if x)
        if txt:
            need = need_seconds(txt, hook=(i == 0))
            if s["d"] + 1e-6 < need:
                errs.append(f"plan {i + 1} : « {txt} » demande {need:.2f} s de lecture, le plan dure {s['d']} s")
    return errs


def render_shot(s, first, clips, work, bod, jost):
    key = hashlib.md5(json.dumps([s, first], sort_keys=True).encode()).hexdigest()[:10]
    out = os.path.join(work, key + ".mp4")
    if os.path.exists(out):
        return out
    path = os.path.join(clips, s["clip"] + s.get("ext", ".mov"))
    sw, sh, _ = probe(path)
    crop, _ = crop_filter(sw, sh, s.get("z", 1), s.get("cx", .5), s.get("cy", .5))
    v = f"{crop},{GRADE},fps={FPS},setsar=1"
    n = int(round(s["d"] * FPS))
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(s["ss"]), "-t", str(s["d"] + 0.5), "-i", path]
    if s.get("text") or s.get("sub") or s.get("wordmark"):
        png = os.path.join(work, key + ".png"); text_png(s, png, bod, jost)
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(s["d"] + 0.5), "-i", png]
        fade = "" if first else ",fade=t=in:st=0.08:d=0.25:alpha=1"   # l'accroche est lisible des la 1re image
        fc = f"[0:v]{v}[v];[1:v]format=rgba{fade}[t];[v][t]overlay=0:0,format=yuv420p[o]"
    else:
        fc = f"[0:v]{v},format=yuv420p[o]"
    cmd += ["-filter_complex", fc, "-map", "[o]", "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast",
            "-crf", "15", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-colorspace", "bt709", "-an", out]
    subprocess.run(cmd, check=True)
    return out


def main():
    ap = argparse.ArgumentParser(description="Monte un reel vertical a partir d'une fiche JSON.")
    ap.add_argument("spec"); ap.add_argument("--clips", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--fonts", default=None); ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    spec = json.load(open(a.spec, encoding="utf-8"))
    errs = check(spec, a.clips)
    if errs:
        print("FICHE REFUSEE : " + spec["name"]); [print("  - " + e) for e in errs]; sys.exit(2)
    if a.check_only:
        print("fiche valide : " + spec["name"]); return
    work = os.path.join(a.out, "_travail"); os.makedirs(work, exist_ok=True)
    bod, jost = fonts(a.fonts or os.path.join(a.out, "_polices"))
    shots = spec["shots"]
    with ThreadPoolExecutor(3) as ex:
        files = list(ex.map(lambda t: render_shot(t[1], t[0] == 0, a.clips, work, bod, jost), enumerate(shots)))
    lst = os.path.join(work, spec["name"] + ".txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    mp4 = os.path.join(a.out, spec["name"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-f", "lavfi", "-i",
                    "anullsrc=r=48000:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest",
                    "-movflags", "+faststart", mp4], check=True)
    sheet = Image.new("RGB", (360 * len(files), 640))
    for i, f in enumerate(files):
        tmp = os.path.join(work, "t.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(shots[i]["d"] * 0.6), "-i", f, "-vf",
                        "scale=360:640", "-frames:v", "1", tmp], check=True)
        sheet.paste(Image.open(tmp), (360 * i, 0))
    sheet.save(os.path.join(a.out, spec["name"] + "_controle.jpg"), quality=88)
    total = sum(s["d"] for s in shots)
    json.dump({"name": spec["name"], "duree_s": total, "clips": [s["clip"] for s in shots],
               "textes": [s.get("text", "") for s in shots if s.get("text")], "musique": "aucune (piste muette)"},
              open(os.path.join(a.out, spec["name"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{spec['name']} : {total:.1f} s, {len(shots)} plans -> {mp4}")


if __name__ == "__main__":
    main()
