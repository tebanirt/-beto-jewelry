# Explainer court (~30 s) : nettoie ta bague comme un bijoutier. Style « liste en 3 étapes ».
# Faits (GIA, « Secrets to Keeping Your Diamond Sparkling », gia.edu, relu le 10 déc. 2026) : toucher la pierre le
# moins possible (les doigts y laissent de l'huile) ; une fois par semaine, la faire tremper dans de l'eau avec un
# savon doux, puis une brosse à dents souple ; attention aux montures fragiles ; jamais d'eau de Javel ni de produit
# abrasif. Chez Beto : nettoyage et polissage à vie (FAITS.md).
# Aucun logo GIA à l'écran. Aucune bague sur un doigt.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

C72 = "u:C072.mov"
C73 = "u:C073.mov"

SCRIPT = dict(
    name="X_nettoyage_v1",
    voice="pocket:estelle",
    music="225", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Ta bague brille moins qu'avant ? Ce n'est pas la *pierre*.",
             shots=[dict(clip=C72, start=10.0, zoom=1.9, cx=1080, cy=1950, speed=0.8)],
             els=[dict(type="kicker", text="NETTOYER SA BAGUE", y=250, size=34, ls=8)]),
        dict(text="Chaque fois que tu la touches, tes doigts laissent un peu d'*huile* sur le diamant.",
             shots=[dict(clip="u:N1086224.mov", start=0.0, zoom=1.35, speed=0.8)]),
        dict(text="Le {GIA=G, I, A} conseille, une fois par semaine : de l'eau avec un savon *doux*, puis une brosse à dents souple.",
             shots=[dict(clip="u:N1085654.mov", start=0.0, zoom=1.3, speed=0.8, w=1), dict(clip=C73, start=6.0, zoom=1.5, cx=1080, cy=1750, speed=0.8, w=1)],
             els=[dict(type="chip", at="@savon", text="1. EAU + SAVON DOUX", y=330, size=36),
                  dict(type="chip", at="@brosse", text="2. BROSSE SOUPLE", y=410, size=36)]),
        dict(text="Jamais d'eau de Javel ni de produit qui *gratte* : ça abîme le métal.",
             shots=[dict(clip="u:N1107433.mov", start=1.0, zoom=1.2, speed=0.8)],
             els=[dict(type="chip", at="@Jamais", text="3. JAMAIS DE JAVEL", y=330, size=36)]),
        dict(text="Chez Beto Jewelry, le nettoyage et le polissage sont inclus, *à vie*.",
             shots=[dict(clip="u:N1113049.mov", start=2.0, zoom=1.2, speed=0.8)],
             els=[dict(type="title", at="@vie", text="à vie", y=330, size=150, italic=True, color="#d8b46a", push=True)]),
        dict(text="Envoie ça à quelqu'un qui n'a jamais nettoyé sa bague. Et pour la tienne, sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1632098", start=0.8, speed=0.7, w=1), dict(clip="u:N1086069.mov", start=0.5, zoom=1.3, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]
