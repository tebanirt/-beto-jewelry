# Adaptation (REGLES_CONTENU.md §0bis), moyen (~45 s) : « le truc viral pour trouver sa grandeur en cachette ne marche pas ».
# Vidéos d'origine (veille du 13 déc. 2026, TikTok, les plus aimées des 6 derniers mois ; marques jamais nommées) :
# - EN, 29 oct. 2026, 11,07 M vues, 4,6 k partages, 9 s : une bijouterie démonte le truc de mesurer une bague sur l'écran
#   du téléphone (« les écrans et leurs réglages varient ; les grandeurs changent de quelques millimètres »).
# - ES, 752 k vues, 3,4 k partages, 93 s : « un hack pour mesurer la bague ».
# On garde l'accroche (vrai ou faux sur un truc viral) et la structure (le truc, pourquoi il trompe, ce qui marche).
# Faits : une demi-grandeur nord-américaine = environ 0,4 mm de diamètre intérieur (tableau des grandeurs du GIA,
# 4cs.gia.edu, « How to determine ring size », lu le 13 déc. 2026 : grandeur 3 = 14,1 mm, 3,5 = 14,5 mm).
# Beto (brief §5, FAITS.md) : mise à grandeur offerte, un seul ajustement, après la réception (jamais « à vie »).
# Variante du gagnant A02_cachette (49 % de saut, 6 s) : même sujet (en cachette), autre angle, en voix d'Estelle.
GOLD = "#d8b46a"
END = dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)
SCRIM_END = dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]])
SCRIM_TOP = dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]])

SCRIPT = dict(
    name="X_grandeur_secret_v1",
    voice="pocket:estelle",
    music="399", music_vol=0.22,
    gap=0.2, tail=2.4,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Le truc viral pour trouver sa grandeur de bague en cachette… ne marche *pas*.",
             shots=[dict(clip="u:C073.mov", start=0.5, zoom=1.25, cx=1040, cy=2050, speed=0.8)],
             els=[dict(type="kicker", text="VRAI OU FAUX ?", y=250, size=34, ls=8)]),
        dict(text="Poser une de ses bagues sur l'écran de ton téléphone pour la mesurer ? Mauvaise idée.",
             shots=[dict(clip="u:N1083415.mov", start=0.5, zoom=1.15, speed=0.8)],
             els=[dict(type="chip", at="@téléphone", text="LE TRUC DE L'ÉCRAN", y=330, size=40)]),
        dict(text="Chaque écran affiche à sa façon. La taille, le zoom… ta mesure change d'un téléphone à l'autre.",
             shots=[dict(clip="u:N1080490.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="b1624583", start=0.0, zoom=1.15, speed=0.8, w=1)]),
        dict(text="Et une demi-grandeur, c'est environ {0,4=zéro virgule quatre} millimètre de diamètre. Presque rien… mais au doigt, ça se *sent*.",
             shots=[dict(clip="u:N1104119.mov", start=1.0, zoom=1.15, speed=0.8)],
             els=[SCRIM_TOP, dict(type="title", text="0,4 mm", y=440, size=160, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@demi-grandeur", text="UNE DEMI-GRANDEUR (GIA)", y=640, size=34)]),
        dict(text="Ce qui marche mieux : emprunte une bague qu'elle porte déjà au bon doigt, ou demande à sa meilleure *amie*.",
             shots=[dict(clip="b1632098", start=0.4, zoom=1.15, speed=0.8, w=1), dict(clip="u:C077.mov", start=1.0, zoom=1.3, cx=1000, cy=2050, speed=0.8, w=1)]),
        dict(text="Et si ce n'est pas parfait ? Chez {Beto=Béto}, un ajustement de grandeur est offert après la réception.",
             shots=[dict(clip="u:N1106388.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1113049.mov", start=1.0, zoom=1.15, speed=0.8, w=1)],
             els=[dict(type="chip", at="@ajustement", text="AJUSTEMENT DE GRANDEUR OFFERT", y=330, size=36)]),
        dict(text="Envoie ça à quelqu'un qui prépare sa *demande*.",
             shots=[dict(clip="u:C068.mov", start=2.0, zoom=1.25, cx=1040, cy=2050, speed=0.8)]),
        dict(text="Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:C056.mov", start=5.0, zoom=1.2, cx=1000, cy=2050, speed=0.8)],
             els=[SCRIM_END, END]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

EN = dict(
    name="X_ring_size_secret_en_v1",
    music="220",
    first_shots=[dict(clip="u:C072.mov", start=1.0, zoom=1.25, cx=1040, cy=2100, speed=0.8)],
    texts=[
        "The viral trick to find her ring size in secret… doesn't *work*.",
        "Putting one of her rings on your phone screen to measure it? Bad idea.",
        "Every screen displays things its own way. Size, zoom… your measurement changes from one phone to the next.",
        "And half a size is about {0.4=zero point four} millimeters in diameter. Almost nothing… but on a finger, you *feel* it.",
        "What works better: borrow a ring she already wears on the right finger, or ask her best *friend*.",
        "And if it's not perfect? At {Beto=Bay-toe}, one size adjustment is included after you receive the ring.",
        "Send this to someone who's planning to *propose*.",
        "Free consultation with Rayane, link in bio.",
    ],
    swap={"VRAI OU FAUX ?": "TRUE OR FALSE?", "LE TRUC DE L'ÉCRAN": "THE SCREEN TRICK", "@téléphone": "@phone",
          "0,4 mm": "0.4 mm", "UNE DEMI-GRANDEUR (GIA)": "HALF A SIZE (GIA)", "@demi-grandeur": "@half",
          "AJUSTEMENT DE GRANDEUR OFFERT": "SIZE ADJUSTMENT INCLUDED", "@ajustement": "@adjustment", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
