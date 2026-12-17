# Explainer court (~28 s) : « E VVS2 », le code de pureté en une phrase. Même format que X_or_carats_v1
# (meilleur reel de la semaine du 7 déc. : un chiffre ou un code expliqué), seul le sujet change.
# Faits : GIA, « 4Cs Clarity » (gia.edu/gia-about/4cs-clarity, lu le 14 déc. 2026) : 11 grades en 6 catégories,
# de FL (aucune inclusion ni défaut visible à la loupe 10x) à I3 ; VVS1 et VVS2 : inclusions difficiles à voir
# pour un gemmologue expérimenté sous un grossissement de 10x. Chez Beto : diamants de laboratoire E VVS2 par
# défaut, sauf les pierres de couleur (brief §6, FAITS.md). La marquise du 1er plan (C056, Jobby) est E VVS2 (FAITS.md).
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Plans : C056 (marquise E VVS2), C068 et C077 (rien n'est dit de leur pierre ni de leur métal),
# N1110923 (griffes, jamais publié), N1086069 (écrin). Aucune bague enfilée sur un doigt.
# 17 déc. 2026 (bis) : lignes 3 et 6 ralenties, les phrases anglaises sont plus longues (image figée 0,6 s et 1,3 s).
# 17 déc. 2026 : la 1re image était une bague seule (C056, puis l'écrin pour l'anglais). Règle du §2 (une personne dans
# la 1re image) : le français ouvre sur Rayane qui présente la réglette de diamants (F1619438, 0,9 s au ralenti), l'anglais
# sur Rayane et une cliente au bureau, coffret de diamants ouvert (F1617419, 1,4 s au ralenti). Le reste ne change pas.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.6)"], [0.38, "rgba(0,0,0,.35)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_vvs2_v1",
    voice="pocket:estelle",
    music="432", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="{E VVS2=E, V, V, S, deux}… Sur un certificat, le E, c'est la *couleur*. Et {VVS2=V, V, S, deux}, c'est la *pureté*.",
             shots=[dict(clip="b1619438", start=0.0, speed=0.65, slowmo=True, w=0.6), dict(clip="u:A001_11200841_C056.mov", start=2.0, zoom=1.15, speed=0.8, w=1.4)],
             els=[dict(type="scrim", stops=[[0, "rgba(0,0,0,.72)"], [0.38, "rgba(0,0,0,.45)"], [0.62, "rgba(0,0,0,0)"]]),  # mur blanc du bureau : voile plus fort pour le titre
                  dict(type="title", text="E VVS2 ?", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@couleur", text="E = COULEUR", y=620, size=38),
                  dict(type="chip", at="@pureté", text="VVS2 = PURETÉ", y=710, size=38)]),
        dict(text="Un gemmologue la juge à la loupe : *dix fois* plus grand.",
             shots=[dict(clip="u:A001_11200859_C068.mov", start=1.0, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", at="@dix", text="× 10", y=420, size=150, italic=True, color=GOLD, push=True)]),
        dict(text="Il y a {11=onze} grades : de {FL=F, L}, sans inclusion visible, jusqu'à {I3=I, trois}.",
             shots=[dict(clip="u:A001_11262357_C077.mov", start=1.0, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="11 GRADES", y=420, size=130, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@jusqu'à", text="FL → I3", y=620, size=38)]),
        dict(text="{VVS=V, V, S}, c'est très, très légèrement inclus : même un expert a du mal à les voir à la loupe.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=6.0, zoom=1.3, speed=0.7)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="VVS", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@expert", text="À PEINE VISIBLES × 10", y=620, size=36)]),
        dict(text="Chez {Beto=Béto} Jewelry, nos diamants de laboratoire blancs sont {E VVS2=E, V, V, S, deux} par défaut.",
             shots=[dict(clip="u:N1110923.mov", start=0.3, zoom=1.15, speed=0.8, w=1), dict(clip="u:N1086069.mov", start=0.5, zoom=1.2, speed=0.8, w=1)],
             els=[dict(type="chip", at="@laboratoire", text="E · VVS2", y=330, size=40)]),
        dict(text="Tu connaissais ce code ? Écris *oui* en commentaire.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=8.5, zoom=1.2, speed=0.7)],
             els=[dict(type="chip", at="@Écris", text="ÉCRIS « OUI »", y=330, size=40)]),
        dict(text="Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1086069.mov", start=1.2, zoom=1.3, speed=0.65, slowmo=True)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin: other first image, other music (REGLES_CONTENU.md §0, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_vvs2_en_v1",
    music="783",
    first_shots=[dict(clip="b1617419", start=0.0, speed=0.7, slowmo=True, w=0.8), dict(clip="u:N1086069.mov", start=0.2, zoom=1.25, speed=0.8, slowmo=True, w=1.2)],
    texts=[
        "{E VVS2=E, V, V, S, two}… On a certificate, E is the *colour*. And {VVS2=V, V, S, two} is the *clarity*.",
        "A gemologist grades it under a loupe: *ten* times bigger.",
        "There are {11=eleven} grades: from {FL=F, L}, no visible inclusions, down to {I3=I, three}.",
        "{VVS=V, V, S} means very, very slightly included: even an expert struggles to see them under the loupe.",
        "At {Beto=Bay-toe} Jewelry, our white lab-grown diamonds are {E VVS2=E, V, V, S, two} by default.",
        "Did you know this code? Type *yes* in the comments.",
        "And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"@couleur": "@colour", "@pureté": "@clarity", "E = COULEUR": "E = COLOUR",
          "VVS2 = PURETÉ": "VVS2 = CLARITY", "@dix": "@ten", "@jusqu'à": "@down", "À PEINE VISIBLES × 10": "BARELY VISIBLE × 10", "@expert": "@expert",
          "@laboratoire": "@lab-grown", "ÉCRIS « OUI »": "TYPE “YES”", "@Écris": "@Type", "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
