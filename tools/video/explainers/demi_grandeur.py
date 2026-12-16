# Explainer court (~24 s) : « Une demi-grandeur, ça fait combien ? ». Format de X_or_carats_v1 (une seule question
# claire, la leçon du 14 déc. 2026). Sujet pratique, à enregistrer et à envoyer (achat en cachette : le sujet le plus
# partagé en décembre, X_in_secret_en_v1 et X_diana_catalogue_v1).
# Faits (FAITS.md, ajoutés le 13 déc.) : une demi-grandeur nord-américaine vaut environ 0,4 mm de diamètre intérieur ;
# grandeur 3 = 14,1 mm, 3,5 = 14,5 mm (tableau des grandeurs du GIA, 4cs.gia.edu, « How to determine ring size »).
# Chez Beto : mise à grandeur offerte, un seul ajustement, après la réception (FAITS.md ; jamais « à vie »).
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Plans : N1106820 (limage d'un anneau en or : les mains au travail en 1re image), N1111529 (l'anneau en cercle),
# N1104619 (bague sur la cheville d'établi), N1106388 (sciage d'une monture ; N1104605 et N1104967 écartés : bague pincée au bout du gant, cadrage ambigu), N1104119 (sciage d'un anneau en or), N1085899 et F1656836 (écrins).
# Aucune bague sur un doigt, aucune bague tenue au gant sur fond bleu (règle du doigt ganté).
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.66)"], [0.38, "rgba(0,0,0,.4)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_demi_grandeur_v1",
    voice="pocket:estelle",
    music="225", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Une *demi-grandeur* de bague, ça fait combien de millimètres ?",
             shots=[dict(clip="u:N1106820.mov", start=1.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="½ GRANDEUR ?", y=420, size=130, italic=True, color=GOLD, push=True)]),
        dict(text="Environ {0,4=zéro virgule quatre} millimètre, sur le diamètre à l'intérieur de la bague.",
             shots=[dict(clip="u:N1111529.mov", start=0.3, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", at="@environ", text="≈ 0,4 mm", y=420, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="Exemple : la grandeur {3=trois} mesure {14,1=quatorze virgule un} millimètres.",
             shots=[dict(clip="u:N1104619.mov", start=0.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@mesure", text="3 → 14,1 mm", y=420, size=48)]),
        dict(text="La grandeur {3½=trois et demie} : {14,5=quatorze virgule cinq}.",
             shots=[dict(clip="u:N1106388.mov", start=0.3, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", text="3 → 14,1 mm", y=420, size=48),
                  dict(type="chip", at=0.6, text="3½ → 14,5 mm", y=520, size=48),
                  dict(type="chip", at=0.6, text="SOURCE : GIA", y=620, size=28)]),
        dict(text="Et si la grandeur n'est pas parfaite à la réception : chez {Beto=Béto}, une *mise à grandeur* est offerte.",
             shots=[dict(clip="u:N1104119.mov", start=2.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@mise", text="MISE À GRANDEUR OFFERTE", y=420, size=40)]),
        dict(text="Tu prépares ta demande en cachette ? *Enregistre-la*.",
             shots=[dict(clip="u:N1085899.mov", start=0.2, zoom=1.2, speed=0.8, slowmo=True)],
             els=[dict(type="chip", at="@Enregistre", text="ENREGISTRE-LA", y=330, size=40)]),
        dict(text="Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1656836", start=0.0, zoom=1.15, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin: other first image, other music (REGLES_CONTENU.md §0, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_half_size_en_v1",
    music="477",
    first_shots=[dict(clip="u:N1110923.mov", start=0.3, zoom=1.15, speed=0.8)],
    texts=[
        "Half a *ring size*: how many millimeters is that?",
        "About {0.4=zero point four} of a millimeter, across the inside of the ring.",
        "For example: size {3=three} measures {14.1=fourteen point one} millimeters.",
        "Size {3½=three and a half}: {14.5=fourteen point five}.",
        "And if the size isn't perfect when you receive it: at {Beto=Bay-toe} Jewelry, one *resizing* is free.",
        "Planning a secret proposal? *Save this*.",
        "And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"½ GRANDEUR ?": "½ SIZE?", "@environ": "@About", "≈ 0,4 mm": "≈ 0.4 mm",
          "@mesure": "@measures", "3 → 14,1 mm": "3 → 14.1 mm", "3½ → 14,5 mm": "3½ → 14.5 mm",
          "SOURCE : GIA": "SOURCE: GIA", "@mise": "@resizing", "MISE À GRANDEUR OFFERTE": "1 FREE RESIZING",
          "@Enregistre": "@Save", "ENREGISTRE-LA": "SAVE THIS", "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
