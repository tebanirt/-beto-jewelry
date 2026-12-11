# Explainer: la monture cathédrale. Style « documentaire » (gravures, arches dorées dessinées, grain).
# Faits (vérifiés le 8 déc. 2026) : le nom vient des arches des cathédrales gothiques (Blue Nile, Tacori,
# Frank Darling) ; l'architecture gothique s'étend du 12e au 16e siècle ; les arches montent de l'anneau et
# encadrent la pierre centrale. Aucune date d'apparition de la bague n'est affirmée (non documentée).
# Images : CC0 et domaine public (Wikimedia, voir stock/wm/CREDITS.tsv).
# Bague montrée : solitaire cathédrale à tête florale de Beto (C072 de face, C073 de dos ; vraie pièce, fiche CRM du 4 nov.).
# Voix : Pocket TTS « estelle » (Kyutai, code MIT ; voix CML-TTS, CC BY 4.0 : crédit dans la description), choisie par Rayane le 10 déc.

SCRIPT = dict(
    name="X_cathedrale_v3",
    voice="pocket:estelle",
    music="399", music_vol=0.26,
    gap=0.22, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Ton arrière-grand-mère avait plus de *style* que ton chanteur préféré.",
             shots=[dict(clip="img:Interior_of_a_Gothic_Church_(SM_574).png", fx=["kenburns"])],
             els=[dict(type="kicker", text="LA MONTURE CATHÉDRALE", y=250, size=34, ls=8)]),
        dict(text="Regarde la monture *cathédrale* : son nom vient tout droit des cathédrales gothiques.",
             shots=[dict(clip="img:Chester_Cathedral_Nave.jpg", fx=["kenburns_out"])],
             els=[dict(type="arches", at="@monture", dur=1.8, arches=[[300, 1150, 480, 760]])]),
        dict(text="Du {12e=douzième} au {16e=seizième} siècle, l'Europe construit des *arches* qui montent vers le ciel.",
             shots=[dict(clip="img:Albi-cathedral-painted-vaults-side-view.jpg", fx=["kenburns"], w=1),
                    dict(clip="img:Albi-cathedral-gothic-vault-geometry.jpg", fx=["kenburns_out"], w=1)],
             els=[{"type": "year", "from": 1100, "to": 1500, "y": 420, "size": 150}]),
        dict(text="Les bijoutiers ont repris l'idée : deux arches qui montent de l'anneau jusqu'au *diamant*.",
             shots=[dict(clip="u:C073.mov", start=1.0, zoom=1.25, cx=1080, cy=1690)]),
        dict(text="Ta pierre est plus *haute*, bien encadrée, et elle attrape la lumière.",
             shots=[dict(clip="u:C072.mov", start=2.0, zoom=1.3, cx=1080, cy=1850)]),
        dict(text="Chez nous, chaque arche est dessinée en {3D=trois D} sur ordinateur, puis finie à la main, à l'établi.",
             shots=[dict(clip="u:N1080839.mov", start=0.5, w=1), dict(clip="u:N1104119.mov", start=1.0, w=1)]),
        dict(text="Partage ça avec quelqu'un qui a l'œil pour le *vintage*.",
             shots=[dict(clip="img:Albi-cathedral-gothic-vault-geometry.jpg", fx=["kenburns"])]),
        dict(text="Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=0.75), dict(clip="b1632098", start=0.8, speed=0.7, w=1),
                    dict(clip="u:C073.mov", start=4.0, zoom=1.5, cx=1080, cy=1700, speed=0.7, w=1.2)],
             els=[dict(type="scrim", at="@book", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@book", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.55, amt=0.05)]

# English twin (Rayane, 11 Dec. 2026: every French video also goes out in English). python explainer.py <this> --lang en
CTA_EN = "If you want a custom ring, stop waiting: book your free consultation with Rayane today."
EN = dict(
    name="X_cathedral_en_v1",
    texts=[
        "Your great-grandmother had more *style* than your favorite singer.",
        "Look at the *cathedral* setting: its name comes straight from Gothic cathedrals.",
        "From the {12th=twelfth} to the {16th=sixteenth} century, Europe built *arches* reaching for the sky.",
        "Jewelers borrowed the idea: two arches rising from the band up to the *diamond*.",
        "Your stone sits *higher*, nicely framed, and it catches the light.",
        "Here, every arch is designed in {3D=three D} on the computer, then finished by hand at the bench.",
        "Share this with someone who has an eye for *vintage*.",
        CTA_EN,
    ],
    swap={"LA MONTURE CATHÉDRALE": "THE CATHEDRAL SETTING", "@monture": "@setting",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
