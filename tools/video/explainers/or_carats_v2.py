# Variante v2 de X_or_carats_v1 (bon résultat à 72 h : 212 vues, 56 % de sauts, 7,5 s regardées ;
# publié le 13 déc., le meilleur de sa semaine). Règle du brief §10 : une seule chose changée à la fois. Ici, SEULEMENT la 1re image : le visage
# de Rayane en consultation (F1620314, ralenti, sa 1re seconde seulement : footage_rules.MAXEND), puis le plan de la v1
# (mains gantées au sciage, N1104227) pour la fin de la phrase.
# Même texte, même voix, même musique (228), même ordre. Seul ajout : un voile sombre en haut de la 1re phrase,
# sinon le titre « 14K OU 18K ? » ne se lit pas sur le mur blanc du bureau (contrôle image du 16 déc.). L'étalonnage léger vient de la variable de la semaine.
# Le jumeau anglais ouvre sur un autre plan de Rayane (F1619438) avec une autre musique (434).
# Explainer court (~28 s) : 14 carats ou 18 carats, le chiffre en une phrase.
# Faits : l'or pur = 24 carats ; 14 carats = 14 parts d'or sur 24 (environ 58 %) ; 18 carats = 18 sur 24 (75 %) ;
# l'or pur est trop mou pour une bague portée tous les jours ; le reste est un alliage qui le rend plus solide et
# lui donne sa couleur (jaune, blanc, rose). Sources : Wikipédia « Carat (pureté) » ; GIA, « Gold » (gia.edu).
# Chez Beto : 14k et 18k (brief §6). Aucune opinion sur « le meilleur ».
# Plans jamais publiés (banque_plans, 10 déc. 2026) : établi (sciage, lime, ponçage) et CAD. Aucune bague sur un doigt.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"

SCRIPT = dict(
    name="X_or_carats_v2",
    voice="pocket:estelle",
    music="228", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="{14=Quatorze} carats, {18=dix-huit} carats… Le chiffre te dit combien d'*or* il y a vraiment.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=1.0), dict(clip="u:N1104227.mov", start=0.0, zoom=1.2, speed=0.8, w=1.0)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.62)"], [0.3, "rgba(0,0,0,.3)"], [0.5, "rgba(0,0,0,0)"]]),  # fond clair du bureau : sans voile, le titre du haut ne se lit pas
                  dict(type="kicker", text="14K OU 18K ?", y=250, size=34, ls=8)]),
        dict(text="L'or pur, c'est {24=vingt-quatre} carats. Mais il est trop *mou* pour une bague portée tous les jours.",
             shots=[dict(clip="u:N1104619.mov", start=0.0, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]]),  # darken the top so the gold title reads
                  dict(type="title", at="@pur", text="24 / 24", y=420, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="{14=Quatorze} carats, c'est {14=quatorze} parts d'or sur {24=vingt-quatre} : environ {58=cinquante-huit} pour *cent*.",
             shots=[dict(clip="u:N1106388.mov", start=1.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]]),  # darken the top so the gold title reads
                  dict(type="title", text="14 / 24", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@environ", text="≈ 58 % D'OR", y=620, size=38)]),
        dict(text="{18=Dix-huit} carats, c'est {18=dix-huit} sur {24=vingt-quatre} : *trois quarts* d'or.",
             shots=[dict(clip="u:N1109773.mov", start=2.5, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.5)"], [0.62, "rgba(0,0,0,0)"]]),  # darken the top so the gold title reads
                  dict(type="title", text="18 / 24", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@trois", text="75 % D'OR", y=620, size=38)]),
        dict(text="Le reste, c'est un alliage : il rend l'or plus solide, et il lui donne sa *couleur*. Jaune, blanc ou rose.",
             shots=[dict(clip="u:N1083415.mov", start=0.5, zoom=1.1, speed=0.8, w=1), dict(clip="u:N1080490.mov", start=0.0, zoom=1.15, speed=0.8, w=1)],
             els=[dict(type="chip", at="@Jaune", text="JAUNE · BLANC · ROSE", y=330, size=36)]),
        dict(text="Chez {Beto=Béto} Jewelry, ta bague est faite en {14=quatorze} ou en {18=dix-huit} carats : on choisit ensemble, avec Rayane.",
             shots=[dict(clip="u:N1111430.mov", start=1.0, zoom=1.15, speed=0.8)]),
        dict(text="Enregistre-la pour ne plus mélanger les deux. Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1632098", start=0.8, speed=0.7, w=1), dict(clip="u:N1086069.mov", start=0.5, zoom=1.3, speed=0.8, w=1.2)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin (Rayane, 11 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_gold_karats_en_v2",
    music="434",
    first_shots=[dict(clip="b1619438", start=0.0, speed=0.7, slowmo=True, w=1.0), dict(clip="u:N1104227.mov", start=0.0, zoom=1.2, speed=0.8, w=1.0)],
    texts=[
        "{14=Fourteen} karat, {18=eighteen} karat… The number tells you how much *gold* is really in it.",
        "Pure gold is {24=twenty-four} karat. But it's too *soft* for a ring you wear every day.",
        "{14=Fourteen} karat means {14=fourteen} parts gold out of {24=twenty-four}: about {58=fifty-eight} *percent*.",
        "{18=Eighteen} karat is {18=eighteen} out of {24=twenty-four}: *three quarters* gold.",
        "The rest is an alloy: it makes the gold stronger, and gives it its *color*. Yellow, white or rose.",
        "At {Beto=Bay-toe} Jewelry, your ring is made in {14=fourteen} or {18=eighteen} karat: we choose together, with Rayane.",
        "Save this so you never mix them up again. And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"14K OU 18K ?": "14K OR 18K?", "@pur": "@Pure",
          "≈ 58 % D'OR": "≈ 58% GOLD", "@environ": "@about",
          "75 % D'OR": "75% GOLD", "@trois": "@three",
          "JAUNE · BLANC · ROSE": "YELLOW · WHITE · ROSE", "@Jaune": "@Yellow",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
