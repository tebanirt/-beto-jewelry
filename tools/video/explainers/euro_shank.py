# Explainer: l'anneau européen (euro shank). Style « éditorial ».
# Faits (vérifiés le 8 déc. 2026) : dessous de l'anneau aplati ou carré, le haut reste rond ; la bague tourne
# moins sur le doigt, la pierre reste sur le dessus ; elle se porte un peu plus ajustée (Robinson's, A.Jaffe,
# 25karats, Debebian's). Origine historique non documentée : rien d'historique n'est affirmé.
# Bague : marquise de 3 carats, tête florale, anneau européen (Rayane, 27 nov. 2026 ; plans C079, C082).

C79 = "u:A001_11270000_C079.mov"
C82 = "u:A001_11270016_C082.mov"

SCRIPT = dict(
    name="X_euro_shank_v1",
    voice="kokoro:ff_siwis",
    music="470", music_vol=0.28,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Jost", capWeight=600, capSize=62),
    global_=None,
    lines=[
        dict(text="Pourquoi le dessous de cette bague est *carré* ?",
             shots=[dict(clip=C82, start=1.4, zoom=1.55, cy=1750, speed=0.6)],
             els=[dict(type="kicker", text="L'ANNEAU EUROPÉEN", y=250, size=34, ls=8),
                  dict(type="circle", at="@dessous", x=500, y=560, rx=250, ry=120, lw=5, dur=1.0)]),
        dict(text="Une bague ronde finit souvent par *tourner* sur le doigt.",
             shots=[dict(clip=C79, start=8.6, zoom=1.35, cy=1750)]),
        dict(text="Et ton diamant se retrouve… *en dessous*.",
             shots=[dict(clip=C82, start=4.6, zoom=1.45, cy=2300, speed=0.7)],
             els=[dict(type="arrow", at="@diamant", pts=[880, 700, 660, 930], bend=-40)]),
        dict(text="L'anneau européen règle ça : en haut, il est *arrondi* ; en dessous, il est *plat*.",
             shots=[dict(clip=C79, start=0.0, zoom=1.5, cy=1750, speed=0.8, w=1),
                    dict(clip=C79, start=16.8, zoom=1.5, cy=1750, speed=0.8, w=1)],
             els=[dict(type="chip", at="@haut", text="EN HAUT : ROND", y=330, size=34),
                  dict(type="chip", at="@dessous", text="EN DESSOUS : PLAT", y=410, size=34)]),
        dict(text="Résultat : ta pierre reste *en haut*, là où on la voit.",
             shots=[dict(clip=C79, start=6.2, zoom=1.6, cy=1750, speed=0.7)]),
        dict(text="Petit détail : il se porte un peu plus *ajusté*. Alors on prend ta grandeur avec soin.",
             shots=[dict(clip="b1631410", start=0.0, speed=0.8, w=1), dict(clip="b1625121", start=0.0, speed=0.6, w=1)]),
        dict(text="Celle-ci : une marquise de {3=trois} carats, tête florale, faite sur mesure à Montréal.",
             shots=[dict(clip=C79, start=11.2, zoom=1.3, cy=1750, speed=0.8)],
             els=[dict(type="flash", at="@Celle", dur=0.45, color="#fff8e8"),
                  dict(type="title", at="@carats", text="3 carats", y=330, size=170, italic=True, color="#d8b46a", push=True),
                  dict(type="tag", at="@florale", text="MARQUISE · TÊTE FLORALE · ANNEAU EUROPÉEN", y=560, size=30)]),
        dict(text="Envoie ça à quelqu'un dont la bague tourne tout le temps.",
             shots=[dict(clip=C82, start=6.0, zoom=1.4, cy=1750, speed=0.7)]),
        dict(text="Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=0.75), dict(clip="b1632098", start=0.8, speed=0.7, w=1),
                    dict(clip="u:N1104119.mov", start=5.0, zoom=1.15, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@book", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@book", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.45, amt=0.035), dict(type="frame")]
del SCRIPT["global_"]
