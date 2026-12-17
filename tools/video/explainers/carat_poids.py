# Explainer court (~30 s) : « Un carat, ça pèse combien ? » Une seule question, une réponse chiffrée
# (leçon du 16 déc. 2026 : une question à réponse chiffrée retient mieux qu'un débat ; X_or_carats_v1 : 7,5 s regardées).
# Faits : Wikipédia, « Carat (mass) » (en.wikipedia.org/wiki/Carat_(mass), lu le 17 déc. 2026) :
#   - le carat est une unité de masse égale à 200 mg (un cinquième de gramme), pour les pierres et les perles ;
#   - le carat métrique de 200 mg a été adopté en octobre 1907 à Paris, à la 4e Conférence générale des poids et mesures ;
#   - le mot vient de l'italien « carato », de l'arabe « qīrāṭ », du grec « kerátion », la graine de caroube ;
#   - on se servait des graines de caroube parce qu'on les croyait de masse très régulière : c'est faux, leur masse
#     varie à peu près autant que celle des graines d'autres espèces (Turnbull et al., Biology Letters, 2006).
#   5 carats = 1 gramme : calcul (5 × 0,2 g).
# Rien n'est dit du carat ni du métal des bagues montrées (C056 : marquise E VVS2, FAITS.md, carat non dit).
# 1re image (règle du §2 : une personne) : mains gantées à l'établi (N1110865, ajustement d'une monture à griffes).
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description). « kerátion » reste à l'écran
# seulement (mot grec que la voix de synthèse prononce mal).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.66)"], [0.38, "rgba(0,0,0,.4)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_carat_poids_v1",
    voice="pocket:estelle",
    music="289", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Un carat, ça pèse *combien* ? Zéro virgule deux gramme. Exactement deux cents milligrammes.",
             shots=[dict(clip="u:N1110865.mov", start=0.3, zoom=1.15, speed=0.8, w=1.2), dict(clip="b1621163", start=0.0, speed=0.8, slowmo=True, w=1.0)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="1 CARAT = ?", y=420, size=140, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@Zéro", text="0,2 GRAMME", y=620, size=38),
                  dict(type="chip", at="@Exactement", text="200 MG", y=710, size=38)]),
        dict(text="Donc cinq carats… ça fait *un* gramme.",
             shots=[dict(clip="u:N1086224.mov", start=0.2, zoom=1.2, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="5 CT = 1 G", y=420, size=140, italic=True, color=GOLD, push=True)]),
        dict(text="Le mot vient du grec : la graine de *caroube*.",
             shots=[dict(clip="b1620766", start=0.0, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="KERÁTION", y=420, size=130, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@caroube", text="LA GRAINE DE CAROUBE", y=620, size=36)]),
        dict(text="On croyait que ces graines pesaient toutes pareil. *Faux* : elles varient autant que les autres.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=4.0, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="MYTHE", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@Faux", text="FAUX", y=620, size=40)]),
        dict(text="Alors en mille neuf cent sept, à *Paris*, le carat est fixé à deux cents milligrammes.",
             shots=[dict(clip="u:N1085654.mov", start=0.3, zoom=1.15, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="PARIS · 1907", y=420, size=120, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@fixé", text="1 CT = 200 MG", y=620, size=38)]),
        dict(text="Tu le savais ? Écris *caroube* en commentaire.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=8.5, zoom=1.2, speed=0.7)],
             els=[dict(type="chip", at="@Écris", text="ÉCRIS « CAROUBE »", y=330, size=40)]),
        dict(text="Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1086069.mov", start=1.2, zoom=1.3, speed=0.65, slowmo=True)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# 17 déc. 2026 : 1re image anglaise N1111529 refusée au contrôle (la lime floue cache le cadre), remplacée par N1106388 (sciage).
# English twin: other first image, other music (REGLES_CONTENU.md §00, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_carat_weight_en_v1",
    music="465",
    first_shots=[dict(clip="u:N1106388.mov", start=0.0, zoom=1.15, speed=0.8), dict(clip="b1621163", start=0.0, speed=0.8, slowmo=True, w=1.0)],
    texts=[
        "How much does one carat *weigh*? Zero point two grams. Exactly two hundred milligrams.",
        "So five carats… make *one* gram.",
        "The word comes from Greek: the *carob* seed.",
        "People believed those seeds all weighed the same. *Wrong*: they vary as much as any other seed.",
        "So in nineteen oh seven, in *Paris*, the carat was set at two hundred milligrams.",
        "Did you know? Type *carob* in the comments.",
        "And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"1 CARAT = ?": "1 CARAT = ?", "0,2 GRAMME": "0.2 GRAM", "@Zéro": "@Zero", "@Exactement": "@Exactly",
          "LA GRAINE DE CAROUBE": "THE CAROB SEED", "@caroube": "@carob", "MYTHE": "MYTH", "FAUX": "WRONG", "@Faux": "@Wrong",
          "@fixé": "@set", "ÉCRIS « CAROUBE »": "TYPE “CAROB”", "@Écris": "@Type", "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
