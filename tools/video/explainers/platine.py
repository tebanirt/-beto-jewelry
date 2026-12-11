# Explainer court (~30 s) : le platine en chiffres, et son délai chez Beto.
# Faits : le platine fond vers 1 768 °C, l'or pur vers 1 064 °C (Wikipédia « Platine », « Or ») ; le platine est plus
# dense que l'or (21,45 g/cm³ contre 19,3 pour l'or pur ; les ors 14k et 18k sont plus légers encore), donc une bague
# en platine pèse plus lourd à taille égale. Chez Beto : environ 2 semaines en or et 3 en platine après l'approbation
# du design ; Saint-Valentin : commander avant le 24 janvier en platine (FAITS.md, brief §6).
# On ne dit pas que la température « explique » le délai : seulement les faits, côte à côte. Jamais une date de livraison.
# Plans jamais publiés (banque_plans, 10 déc. 2026). Aucune bague sur un doigt.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
C73 = "u:C073.mov"

SCRIPT = dict(
    name="X_platine_v1",
    voice="pocket:estelle",
    music="783", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="{1768=Mille sept cent soixante-huit} degrés. C'est la température à laquelle le *platine* fond.",
             shots=[dict(clip="u:N1081159.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.6)"], [1, "rgba(0,0,0,.6)"]]),  # the CAD screen is white: darken it so the title reads
                  dict(type="kicker", text="LE PLATINE", y=250, size=34, ls=8),
                  dict(type="title", text="1 768 °C", y=420, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="L'or pur, lui, fond vers {1064=mille soixante-quatre} degrés.",
             shots=[dict(clip="u:N1105228.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]]),  # darken the top so the gold title reads
                  dict(type="title", text="1 064 °C", y=420, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="Le platine est aussi plus *dense* : à taille égale, une bague en platine pèse plus lourd qu'une bague en or.",
             shots=[dict(clip="u:N1079341.mov", start=0.0, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1080295.mov", start=0.0, zoom=1.1, speed=0.8, w=1)]),
        dict(text="Sa fonte demande plus de chaleur, et un équipement *adapté*.",
             shots=[dict(clip="u:N1105846.mov", start=1.0, zoom=1.15, speed=0.8)]),
        dict(text="Chez {Beto=Béto} Jewelry, compte environ deux semaines en or, et *trois* en platine, après l'approbation de ton design.",
             shots=[dict(clip="u:N1110923.mov", start=0.0, zoom=1.2, speed=0.8, w=1), dict(clip="u:N1111077.mov", start=0.0, zoom=1.2, speed=0.8, w=1)],
             els=[dict(type="chip", at="@deux", text="OR : ~2 SEMAINES", y=330, size=36),
                  dict(type="chip", at="@trois", text="PLATINE : ~3 SEMAINES", y=410, size=36)]),
        dict(text="Pour la Saint-Valentin en platine, commande avant le {24=vingt-quatre} *janvier*.",
             shots=[dict(clip="u:N1081795.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]]),  # darken the top so the gold title reads
                  dict(type="title", text="24 janvier", y=420, size=130, italic=True, color=GOLD, push=True)]),
        dict(text="Envoie ça à quelqu'un qui hésite entre l'or et le platine. Consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1632098", start=0.8, speed=0.7, w=1), dict(clip="u:N1086069.mov", start=0.5, zoom=1.3, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@Consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@Consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin (Rayane, 11 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_platinum_en_v1",
    texts=[
        "{1768=One thousand seven hundred sixty-eight} degrees. That's the temperature at which *platinum* melts.",
        "Pure gold melts at around {1064=one thousand sixty-four} degrees.",
        "Platinum is also *denser*: at the same size, a platinum ring weighs more than a gold one.",
        "Casting it takes more heat, and the *right* equipment.",
        "At {Beto=Bay-toe} Jewelry, allow about two weeks in gold, and *three* in platinum, after your design is approved.",
        "For Valentine's Day in platinum, order by *January* {24=twenty-fourth}.",
        "Send this to someone torn between gold and platinum. Free consultation with Rayane, link in bio.",
    ],
    swap={"LE PLATINE": "PLATINUM", "1 768 °C": "1,768 °C", "1 064 °C": "1,064 °C",
          "OR : ~2 SEMAINES": "GOLD: ~2 WEEKS", "@deux": "@two",
          "PLATINE : ~3 SEMAINES": "PLATINUM: ~3 WEEKS", "@trois": "@three",
          "24 janvier": "January 24", "@Consultation": "@Free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
