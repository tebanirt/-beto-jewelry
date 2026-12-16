# Explainer court (~25 s) : « Le halo a environ cent ans ». Même format que X_annulaire_v1 (une seule question claire).
# Faits (FAITS.md, « Histoire des sertissages et des formes ») : halo popularisé à l'époque Art déco, dans les
# années 1920 (d'où « environ cent ans ») ; ses ancêtres sont les bagues « cluster » de l'époque géorgienne ;
# l'origine est débattue. Halo caché : C056 (fiche dans banque_plans).
# Voix : « cluster » seulement à l'écran (« en grappe » et « visible ou caché » mal prononcés, 15 déc.).
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Plans : N1105846 (sciage d'une monture, gants : la personne de la 1re image), C068 (rien n'est dit de sa pierre
# ni de son métal), N1113049 (polissage), N1085654 et N1086224 (écrins), C056 (halo caché).
# Aucune bague ni pierre sur un doigt. Pas de C041 à C043 ni C064 (retirés du portfolio le 11 déc.), pas de C074 à C077.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.6)"], [0.38, "rgba(0,0,0,.35)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_halo_100_v1",
    voice="pocket:estelle",
    music="220", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Le *halo* autour du diamant ? Il a environ cent ans.",
             shots=[dict(clip="u:N1105846.mov", start=0.3, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="HALO", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@ans", text="≈ 100 ANS", y=600, size=40)]),
        dict(text="Il a été popularisé dans les années vingt, à l'époque Art déco.",
             shots=[dict(clip="u:A001_11200859_C068.mov", start=2.0, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", text="ANNÉES 1920", y=600, size=40),
                  dict(type="title", at="@Art", text="ART DÉCO", y=420, size=120, italic=True, color=GOLD, push=True)]),
        dict(text="Ses ancêtres, ce sont les bagues de l'époque géorgienne.",
             shots=[dict(clip="u:N1113049.mov", start=4.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="ANCÊTRES", y=420, size=120, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@géorgienne", text="BAGUES « CLUSTER »", y=600, size=38)]),
        dict(text="Son origine exacte, elle, est encore débattue.",
             shots=[dict(clip="u:N1085654.mov", start=0.6, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@origine", text="ORIGINE DÉBATTUE", y=420, size=44)]),
        dict(text="Aujourd'hui, il se cache aussi sous la pierre : c'est le *halo caché*.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=2.0, zoom=1.25, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", at="@cache", text="HALO CACHÉ", y=420, size=120, italic=True, color=GOLD, push=True)]),
        dict(text="Et toi, tu préfères le halo visible, ou le halo caché ? Dis-le en commentaire.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=8.0, zoom=1.3, speed=0.8)],
             els=[dict(type="chip", at="@visible", text="VISIBLE OU CACHÉ ?", y=330, size=40)]),
        dict(text="Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1086224.mov", start=0.5, zoom=1.3, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin: other first image, other music (REGLES_CONTENU.md §0, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_halo_100_en_v1",
    music="1176",
    first_shots=[dict(clip="u:N1111430.mov", start=3.0, zoom=1.15, speed=0.8)],
    texts=[
        "The *halo* around the diamond? It's about a hundred years old.",
        "It became popular in the twenties, during the Art Deco era.",
        "Its ancestors: the cluster rings of the Georgian era.",
        "Its exact origin is still debated.",
        "Today it can also hide under the stone: the *hidden halo*.",
        "Do you prefer it visible or hidden? Tell me in the comments.",
        "And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"@ans": "@years", "≈ 100 ANS": "≈ 100 YEARS", "ANNÉES 1920": "THE 1920s", "@Art": "@Art",
          "ART DÉCO": "ART DECO", "ANCÊTRES": "ANCESTORS", "@géorgienne": "@cluster", "BAGUES « CLUSTER »": "CLUSTER RINGS",
          "@origine": "@origin", "ORIGINE DÉBATTUE": "ORIGIN DEBATED", "@cache": "@hide", "HALO CACHÉ": "HIDDEN HALO",
          "@visible": "@visible", "VISIBLE OU CACHÉ ?": "VISIBLE OR HIDDEN?", "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
