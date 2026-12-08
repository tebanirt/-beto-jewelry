"""
Fiche atelier Beto Jewelry : UNE page remise directement à l'atelier (Casting Oremi, « Aurémy » à l'oral).

Règle de Rayane (8 déc. 2026) : la fiche de l'atelier ne contient que ce qu'il faut pour fabriquer :
grandeur, titre et couleur du métal, pierre centrale avec ses mesures, nombre et taille des petites
pierres, quelles pierres cachées (hidden gems) et leur taille, poinçon, gravure, et une photo de la
bague ou des bagues. Pas d'étapes à cocher, pas de grammes, pas de calculs, pas de questions internes :
le suivi de production (fait / pas fait, grammes, calculs) est une fiche séparée, du côté de Rayane
(fiche_production.py).

Règles :
- Une seule page : si le contenu dépasse, le script s'arrête (raccourcir les textes ou les images).
- Jamais de prix, de coût ni de marge ; jamais le nom complet du client (prénom + initiale).
- Une valeur pas encore connue (ex. texte de gravure) s'écrit « À suivre · To follow ».
- Les données des clients ne vont jamais dans ce dépôt (il est public) : le JSON vit dans le CRM
  (orders.fiche, clé « atelier ») ou dans un dossier privé ; seul ce script est versionné.

Usage :
    python3 fiche_atelier.py commande_atelier.json sortie.pdf

Format du JSON : voir EXEMPLE_JSON en bas de ce fichier.
"""
import json
import os
import sys

from PIL import Image
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Table, TableStyle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from beto_doc import CREAM, GOLD, GRAY, H, INK, RULE, X0, X1, footer, header, new_canvas, spaced  # noqa: E402

WIDTH = X1 - X0
BOTTOM = 0.95 * inch
TBD = "À suivre · To follow"

S_CELL = ParagraphStyle("cell", fontName="Times-Roman", fontSize=10, leading=12.4, textColor=INK)
S_BIG = ParagraphStyle("big", fontName="Times-Bold", fontSize=11, leading=13.4, textColor=INK)
S_LABEL = ParagraphStyle("label", fontName="Helvetica-Bold", fontSize=6.6, leading=8.4, textColor=GOLD)
S_HEAD = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=6.4, leading=8.4, textColor=GRAY)
S_NOTE = ParagraphStyle("note", fontName="Times-Roman", fontSize=9.4, leading=11.6, textColor=INK)


def esc(text):
    return (str(text) if text is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def val(value, style_big=False):
    if value is None or str(value).strip() == "":
        return f'<font name="Helvetica-Bold" size="7.6" color="#AD8A4D">{TBD.upper()}</font>'
    return esc(value)


def lab(text, style=None):
    return Paragraph(esc(text).upper(), style or S_LABEL)


def section(c, y, text):
    c.setFont("Helvetica-Bold", 7.4)
    c.setFillColor(GOLD)
    c.drawString(X0, y, spaced(text.upper()))
    c.setStrokeColor(RULE)
    c.setLineWidth(0.6)
    c.line(X0, y - 5, X1, y - 5)
    return y - 13


def table(c, x, y, data, widths, header_row=False, zebra=False):
    t = Table(data, colWidths=widths)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
    ]
    if header_row:
        style.append(("LINEBELOW", (0, 0), (-1, 0), 0.8, INK))
    if zebra:
        for i in range(1 if header_row else 0, len(data), 2):
            style.append(("BACKGROUND", (0, i), (-1, i), CREAM))
    t.setStyle(TableStyle(style))
    _, h = t.wrapOn(c, sum(widths), H)
    t.drawOn(c, x, y - h)
    return y - h


def kv(c, x, y, pairs, width, big_keys=()):
    data = [[lab(k), Paragraph(val(v), S_BIG if k in big_keys else S_CELL)] for k, v in pairs]
    return table(c, x, y, data, [width * 0.36, width * 0.64])


def stones(c, y, rows):
    head = ["Qté · Qty", "Pierre · Stone", "Forme · Shape", "Taille · Size", "Où · Where"]
    data = [[lab(h, S_HEAD) for h in head]]
    for r in rows:
        data.append([Paragraph(val(r.get("qte")), S_BIG), Paragraph(val(r.get("pierre")), S_CELL),
                     Paragraph(val(r.get("forme")), S_CELL), Paragraph(val(r.get("taille")), S_BIG),
                     Paragraph(val(r.get("position")), S_CELL)])
    widths = [0.5, 2.1, 0.95, 0.75, 2.2]
    scale = WIDTH / (sum(widths) * inch)
    return table(c, X0, y, data, [w * inch * scale for w in widths], header_row=True, zebra=True)


def image_box(c, path, x, y, max_w, max_h, caption=""):
    with Image.open(path) as im:
        r = im.width / im.height
    w, h = (max_w, max_w / r) if max_w / r <= max_h else (max_h * r, max_h)
    xo = x + (max_w - w) / 2
    c.drawImage(path, xo, y - h, width=w, height=h, preserveAspectRatio=True, mask="auto")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.5)
    c.rect(xo, y - h, w, h)
    if caption:
        c.setFont("Helvetica", 6.2)
        c.setFillColor(GRAY)
        c.drawCentredString(xo + w / 2, y - h - 8, caption)
    return y - h - (16 if caption else 6)


def images_row(c, y, items, height, base, gap=10):
    items = [(os.path.join(base, i["fichier"]) if not os.path.isabs(i["fichier"]) else i["fichier"], i.get("legende", ""))
             for i in items]
    items = [i for i in items if os.path.isfile(i[0])]
    if not items:
        return y
    ratios = []
    for p, _ in items:
        with Image.open(p) as im:
            ratios.append(im.width / im.height)
    room = WIDTH - gap * (len(items) - 1)
    h = min(height, room / sum(ratios))
    x = X0 + (WIDTH - (sum(r * h for r in ratios) + gap * (len(items) - 1))) / 2
    low = y
    for (p, cap), r in zip(items, ratios):
        low = min(low, image_box(c, p, x, y, r * h, h, cap))
        x += r * h + gap
    return low


def build(spec, out_path, base_dir="."):
    c = new_canvas(out_path)
    c.setTitle(f"Fiche atelier — {spec.get('titre', '')}")
    y = header(c, "FICHE ATELIER · WORKSHOP SHEET", H - 0.7 * inch)

    c.setFont("Times-Roman", 21)
    c.setFillColor(INK)
    c.drawString(X0, y, spec.get("titre", ""))
    c.setFont("Helvetica", 7.4)
    c.setFillColor(GRAY)
    c.drawRightString(X1, y + 2, spaced(spec.get("date", "")))
    y -= 14
    if spec.get("sous_titre"):
        c.setFont("Times-Italic", 11)
        c.drawString(X0, y, spec["sous_titre"])
        y -= 12
    y -= 6

    # Photo de la bague à gauche, l'essentiel à droite (grandeur, métal, pierre centrale).
    col_l = 2.55 * inch
    col_r = WIDTH - col_l - 14
    top = y
    photo = spec.get("photo")
    y_left = top
    if photo:
        p = photo["fichier"] if os.path.isabs(photo["fichier"]) else os.path.join(base_dir, photo["fichier"])
        y_left = image_box(c, p, X0, top, col_l, spec.get("hauteur_photo", 2.4) * inch, photo.get("legende", ""))
    xr = X0 + col_l + 14
    yr = top
    c.setFont("Helvetica-Bold", 7.4)
    c.setFillColor(GOLD)
    c.drawString(xr, yr, spaced("LA BAGUE · THE RING"))
    yr = kv(c, xr, yr - 7, spec.get("bague", []), col_r, big_keys=spec.get("en_gras", ()))
    yr -= 11
    c.setFont("Helvetica-Bold", 7.4)
    c.setFillColor(GOLD)
    c.drawString(xr, yr, spaced("PIERRE CENTRALE · CENTER STONE"))
    yr = kv(c, xr, yr - 7, spec.get("pierre_centrale", []), col_r, big_keys=spec.get("en_gras", ()))
    y = min(y_left, yr) - 12

    if spec.get("images"):
        y = images_row(c, y, spec["images"], spec.get("hauteur_images", 1.25) * inch, base_dir) - 12

    if spec.get("petites_pierres"):
        y = section(c, y, "Petites pierres · Small stones")
        y = stones(c, y, spec["petites_pierres"]) - 12
    if spec.get("pierres_cachees"):
        y = section(c, y, "Pierres cachées · Hidden gems")
        y = stones(c, y, spec["pierres_cachees"]) - 12
    if spec.get("poincon_gravure"):
        y = section(c, y, "Poinçon et gravure · Stamp and engraving")
        y = kv(c, X0, y, spec["poincon_gravure"], WIDTH * 0.75) - 12
    if spec.get("notes"):
        y = section(c, y, "Notes")
        for n in spec["notes"]:
            para = Paragraph("• " + esc(n), S_NOTE)
            _, h = para.wrapOn(c, WIDTH, H)
            para.drawOn(c, X0, y - h)
            y -= h + 2

    if y < BOTTOM and not os.environ.get("FICHE_APERCU"):  # FICHE_APERCU=1 : dessine quand même, pour voir où ça déborde
        raise SystemExit(f"La fiche dépasse une page ({(BOTTOM - y) / inch:.2f} po de trop) : raccourcir.")
    footer(c, "FICHE ATELIER")
    c.save()
    return out_path


EXEMPLE_JSON = {
    "titre": "Prénom I. — 14K Y",
    "sous_titre": "Bague de fiançailles · Engagement ring",
    "date": "AAAA-MM-JJ",
    "photo": {"fichier": "rendu.png", "legende": "Rendu approuvé"},
    "images": [{"fichier": "carte_pierres.png", "legende": "Carte des pierres"}],
    "en_gras": ["Grandeur · Ring size", "Métal · Metal"],
    "bague": [["Grandeur · Ring size", "6 1/2 US"], ["Métal · Metal", "Or jaune 14K · 14K yellow gold"]],
    "pierre_centrale": [["Forme · Shape", "Ovale · Oval"], ["Certificat", "IGI LG…"]],
    "petites_pierres": [{"qte": "16", "pierre": "Diamant de laboratoire", "forme": "Rond", "taille": "1,8 mm",
                         "position": "Demi-éternité"}],
    "pierres_cachees": [{"qte": "1", "pierre": "Améthyste", "forme": "Rond", "taille": "1,3 mm", "position": "Selon le fichier"}],
    "poincon_gravure": [["Poinçon · Stamp", "14K"], ["Gravure · Engraving", ""]],
    "notes": ["Toutes les pierres sont fournies par Beto Jewelry · All stones supplied by Beto Jewelry."],
}

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    build(spec, sys.argv[2], base_dir=os.path.dirname(os.path.abspath(sys.argv[1])))
    print(sys.argv[2])
