"""
Fiche de production Beto Jewelry (document interne pour l'atelier : casting, sertisseur, graveur).

Demandée par Rayane le 7 déc. 2026 : Oremi (casting, finition, sertissage) veut une fiche imprimée
et précise pour chaque bague. Une fiche = une commande, avec tout ce qu'il faut à l'établi :
grandeur, pierre centrale (numéro de certificat), carat et couleur du métal, petites pierres,
pierres cachées, poinçon, gravure, rendus approuvés par le client, étapes et contrôle final.

Règles :
- Jamais de prix, de coût ni de marge sur la fiche (elle part chez les fournisseurs).
- Jamais le nom complet du client : prénom + initiale.
- Tout champ inconnu s'écrit « À COMPLÉTER » et s'ajoute à l'encadré rouge : aucune valeur devinée.
- Les rendus sont ceux que le client a approuvés (fournis par Rayane), jamais d'autres images.
- Les données des clients ne vont jamais dans ce dépôt (il est public) : le fichier JSON de la
  commande vit dans le CRM ou dans un dossier privé, et seul ce script est versionné.

Usage :
    python3 fiche_production.py commande.json sortie.pdf

Format du JSON : voir EXEMPLE_JSON en bas de ce fichier.
"""
import json
import os
import sys

from PIL import Image
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Flowable, Paragraph, Table, TableStyle

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from beto_doc import (  # noqa: E402
    CREAM, GOLD, GRAY, H, INK, RULE, X0, X1, footer, header, new_canvas, spaced,
)

ALERT = colors.HexColor("#A33A2B")
TODO = "À COMPLÉTER"
WIDTH = X1 - X0
BOTTOM = 0.95 * inch

S_CELL = ParagraphStyle("cell", fontName="Times-Roman", fontSize=9.6, leading=12, textColor=INK)
S_LABEL = ParagraphStyle("label", fontName="Helvetica-Bold", fontSize=6.8, leading=9, textColor=GOLD)
S_HEAD = ParagraphStyle("head", fontName="Helvetica-Bold", fontSize=6.6, leading=9, textColor=GRAY)
S_NOTE = ParagraphStyle("note", fontName="Times-Roman", fontSize=9.4, leading=12, textColor=INK)


class Box(Flowable):
    """Case à cocher vide, dessinée (les polices de base n'ont pas le caractère ☐)."""

    def __init__(self, size=8):
        super().__init__()
        self.size = size

    def wrap(self, *_):
        return self.size, self.size + 2

    def draw(self):
        self.canv.setStrokeColor(INK)
        self.canv.setLineWidth(0.7)
        self.canv.rect(0, 1, self.size, self.size)


def lab(text, style=None):
    """Étiquette en petites capitales, sans espacement lettre par lettre (il cassait les mots)."""
    return Paragraph(esc(text).upper(), style or S_LABEL)


def esc(text):
    return (str(text) if text is not None else "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def val(value):
    """Une valeur vide ou inconnue devient un « À COMPLÉTER » rouge et bien visible."""
    if value is None or str(value).strip() == "" or str(value).strip().upper() == TODO:
        return f'<font name="Helvetica-Bold" size="7.4" color="#A33A2B">{TODO}</font>'
    return esc(value)


def section(c, y, text):
    y -= 4
    c.setFont("Helvetica-Bold", 7.6)
    c.setFillColor(GOLD)
    c.drawString(X0, y, spaced(text.upper()))
    c.setStrokeColor(RULE)
    c.setLineWidth(0.6)
    c.line(X0, y - 5, X1, y - 5)
    return y - 16


def draw_table(c, y, data, col_widths, header_row=False, zebra=False):
    t = Table(data, colWidths=col_widths)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
    ]
    if header_row:
        style.append(("LINEBELOW", (0, 0), (-1, 0), 0.8, GOLD))
    if zebra:
        for i in range(1 if header_row else 0, len(data), 2):
            style.append(("BACKGROUND", (0, i), (-1, i), CREAM))
    t.setStyle(TableStyle(style))
    _, h = t.wrapOn(c, WIDTH, H)
    t.drawOn(c, X0, y - h)
    return y - h - 10


def kv_rows(pairs):
    return [[lab(k), Paragraph(val(v), S_CELL)] for k, v in pairs]


def stones_table(c, y, rows):
    head = ["QTÉ", "PIERRE", "FORME", "TAILLE", "QUALITÉ", "OÙ", "SERTI"]
    data = [[lab(h, S_HEAD) for h in head]]
    for r in rows:
        data.append([Paragraph(val(r.get(k)), S_CELL) for k in
                     ("qte", "pierre", "forme", "taille", "qualite", "position", "serti")])
    widths = [0.45, 1.25, 0.65, 0.65, 0.95, 1.55, 1.0]
    scale = WIDTH / (sum(widths) * inch)
    return draw_table(c, y, data, [w * inch * scale for w in widths], header_row=True, zebra=True)


def images_row(c, y, paths, height, captions=None, gap=8):
    """Images côte à côte, même hauteur, réduites au besoin pour tenir dans la largeur."""
    paths = [p for p in paths if p and os.path.isfile(p)]
    if not paths:
        return y
    ratios = []
    for p in paths:
        with Image.open(p) as im:
            ratios.append(im.width / im.height)
    total = sum(r * height for r in ratios) + gap * (len(paths) - 1)
    h = height if total <= WIDTH else height * (WIDTH - gap * (len(paths) - 1)) / (total - gap * (len(paths) - 1))
    x = X0 + (WIDTH - (sum(r * h for r in ratios) + gap * (len(paths) - 1))) / 2
    for i, (p, r) in enumerate(zip(paths, ratios)):
        w = r * h
        c.drawImage(p, x, y - h, width=w, height=h, preserveAspectRatio=True, mask="auto")
        c.setStrokeColor(RULE)
        c.setLineWidth(0.5)
        c.rect(x, y - h, w, h)
        if captions and i < len(captions) and captions[i]:
            c.setFont("Helvetica", 6.4)
            c.setFillColor(GRAY)
            c.drawCentredString(x + w / 2, y - h - 9, captions[i])
        x += w + gap
    return y - h - (20 if captions else 10)


def checklist(c, y, items, cols=("FAIT", "DATE", "INITIALES", "PHOTO ENVOYÉE")):
    data = [[lab("Étape", S_HEAD)] + [lab(h, S_HEAD) for h in cols]]
    for it in items:
        data.append([Paragraph(esc(it), S_CELL), Box(), "", "", Box()][: len(cols) + 1])
    widths = [WIDTH * 0.46] + [WIDTH * 0.54 / len(cols)] * len(cols)
    return draw_table(c, y, data, widths, header_row=True)


def todo_box(c, y, items):
    if not items:
        return y
    rows = [[Paragraph(f'<font name="Helvetica-Bold" size="7.4" color="#A33A2B">{TODO} AVANT LA PRODUCTION</font>', S_NOTE)]]
    rows += [[Paragraph("• " + esc(i), S_NOTE)] for i in items]
    t = Table(rows, colWidths=[WIDTH])
    t.setStyle(TableStyle([
        ("BOX", (0, 0), (-1, -1), 1, ALERT),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    _, h = t.wrapOn(c, WIDTH, H)
    t.drawOn(c, X0, y - h)
    return y - h - 12


def ensure_space(c, y, needed, page):
    if y - needed < BOTTOM:
        footer(c, f"INTERNE · PAGE {page[0]}")
        c.showPage()
        page[0] += 1
        return header(c, "FICHE DE PRODUCTION", H - 0.7 * inch)
    return y


def build(spec, out_path, base_dir="."):
    def p(path):
        return path if os.path.isabs(path) else os.path.join(base_dir, path)

    c = new_canvas(out_path)
    c.setTitle(f"Fiche de production — {spec.get('client', '')}")
    page = [1]
    y = header(c, "FICHE DE PRODUCTION", H - 0.7 * inch)

    c.setFont("Times-Roman", 22)
    c.setFillColor(INK)
    c.drawString(X0, y, spec.get("titre", ""))
    y -= 26

    meta = spec.get("entete", [])
    half = (len(meta) + 1) // 2
    left, right = meta[:half], meta[half:]
    rows = []
    for i in range(half):
        lk, lv = left[i]
        rk, rv = right[i] if i < len(right) else ("", " ")
        rows.append([lab(lk), Paragraph(val(lv), S_CELL), lab(rk), Paragraph(val(rv) if rk else "", S_CELL)])
    y = draw_table(c, y, rows, [WIDTH * 0.16, WIDTH * 0.34, WIDTH * 0.16, WIDTH * 0.34])

    # Ce qui manque passe en premier : Rayane le voit avant d'envoyer la fiche à l'atelier.
    y = todo_box(c, y, spec.get("a_completer", []))

    if spec.get("rendus"):
        y = section(c, y, "Rendus approuvés par le client")
        y = images_row(c, y, [p(r["fichier"]) for r in spec["rendus"]], 2.05 * inch,
                       [r.get("legende", "") for r in spec["rendus"]])

    for key, titre_section in (("bague", "La bague"), ("pierre_centrale", "Pierre centrale")):
        if spec.get(key):
            rows = kv_rows(spec[key])
            y = ensure_space(c, y, 20 + 17 * len(rows), page)
            y = section(c, y, titre_section)
            y = draw_table(c, y, rows, [WIDTH * 0.24, WIDTH * 0.76])

    for key, titre_section in (("petites_pierres", "Petites pierres (diamants)"),
                               ("pierres_cachees", "Pierres cachées et pierres de naissance")):
        if spec.get(key):
            y = ensure_space(c, y, 40 + 18 * len(spec[key]), page)
            y = section(c, y, titre_section)
            y = stones_table(c, y, spec[key])

    if spec.get("details_images"):
        y = ensure_space(c, y, 1.6 * inch, page)
        y = images_row(c, y, [p(r["fichier"]) for r in spec["details_images"]], 1.35 * inch,
                       [r.get("legende", "") for r in spec["details_images"]])

    if spec.get("poincon_gravure"):
        rows = kv_rows(spec["poincon_gravure"])
        y = ensure_space(c, y, 20 + 20 * len(rows), page)
        y = section(c, y, "Poinçon, gravure et finition")
        y = draw_table(c, y, rows, [WIDTH * 0.24, WIDTH * 0.76])

    if spec.get("notes"):
        y = ensure_space(c, y, 20 + 14 * len(spec["notes"]), page)
        y = section(c, y, "Notes pour l'atelier")
        for n in spec["notes"]:
            para = Paragraph("• " + esc(n), S_NOTE)
            _, h = para.wrapOn(c, WIDTH, H)
            para.drawOn(c, X0, y - h)
            y -= h + 3
        y -= 6

    if spec.get("etapes"):
        y = ensure_space(c, y, 30 + 18 * len(spec["etapes"]), page)
        y = section(c, y, "Suivi des étapes (une photo à Rayane à chaque étape)")
        y = checklist(c, y, spec["etapes"])

    if spec.get("controle"):
        y = ensure_space(c, y, 30 + 18 * len(spec["controle"]), page)
        y = section(c, y, "Contrôle final avant la remise")
        y = checklist(c, y, spec["controle"], cols=("OK", "VÉRIFIÉ PAR"))

    footer(c, f"INTERNE · PAGE {page[0]}")
    c.save()
    return out_path


EXEMPLE_JSON = {
    "titre": "Prénom I. — description courte",
    "entete": [["Commande", "BJ-AAAA-MMJJ"], ["Date de la fiche", "AAAA-MM-JJ"],
               ["Atelier", "Nom de l'atelier"], ["Remise prévue", ""]],
    "rendus": [{"fichier": "rendu1.jpg", "legende": "Dessus"}],
    "bague": [["Grandeur", "6 1/2 US"], ["Métal", "Or jaune 14K"]],
    "pierre_centrale": [["Certificat", "IGI LG…"]],
    "petites_pierres": [{"qte": "10", "pierre": "Diamant de laboratoire", "forme": "Rond",
                         "taille": "1,7 mm", "qualite": "E VVS2", "position": "Pont", "serti": "Grains"}],
    "pierres_cachees": [],
    "poincon_gravure": [["Poinçon", "14K + marque de commerce"], ["Gravure intérieure", ""]],
    "notes": [],
    "a_completer": [],
    "etapes": ["Impression", "Fonte", "Finition", "Sertissage", "Gravure", "Polissage final"],
    "controle": ["Grandeur mesurée"],
}

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    build(spec, sys.argv[2], base_dir=os.path.dirname(os.path.abspath(sys.argv[1])))
    print(sys.argv[2])
