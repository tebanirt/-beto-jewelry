# Explainer court (~28 s) : « Pourquoi l'annulaire ? ». Même format que X_or_carats_v1 et X_vvs2_v1
# (une seule question claire, la leçon du 14 déc. 2026), seul le sujet change.
# Voix : « vena amoris » seulement à l'écran (la voix de synthèse le prononçait mal, 15 déc.).
# Faits (FAITS.md, « Histoire des sertissages et des formes ») : la « vena amoris », une veine qui relierait
# l'annulaire au cœur, est une LÉGENDE ; le cercle sans début ni fin symbolise l'éternité, symbole qu'on attribue
# à l'Égypte ancienne (GIA). Toujours « on raconte que » pour la veine.
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Plans : N1110865 (mains de Rayane à l'établi : la personne de la 1re image), C056 (marquise E VVS2),
# N1113049 (polissage), N1085654 et N1086224 (écrins), C068 (rien n'est dit de sa pierre ni de son métal).
# Aucune bague ni pierre sur un doigt (footage_rules.py : F1630681 et F1623967 refusés le 15 déc.).
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.6)"], [0.38, "rgba(0,0,0,.35)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_annulaire_v1",
    voice="pocket:estelle",
    music="485", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Pourquoi la bague de fiançailles se porte à l'*annulaire* ?",
             shots=[dict(clip="u:N1110865.mov", start=0.4, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="ANNULAIRE ?", y=420, size=130, italic=True, color=GOLD, push=True)]),
        dict(text="On raconte qu'une veine part de ce doigt et va jusqu'au cœur : la veine de l'amour.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=4.0, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", at="@veine", text="VENA AMORIS", y=420, size=110, italic=True, color=GOLD, push=True)]),
        dict(text="Une jolie *légende*, rien de plus.",
             shots=[dict(clip="u:N1113049.mov", start=1.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="LÉGENDE", y=420, size=140, italic=True, color=GOLD, push=True)]),
        dict(text="Le cercle, lui, a un vrai sens : sans début ni fin, il symbolise l'*éternité*.",
             shots=[dict(clip="u:N1085654.mov", start=0.4, zoom=1.2, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", at="@sens", text="ÉTERNITÉ", y=420, size=130, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@début", text="SANS DÉBUT NI FIN", y=600, size=38)]),
        dict(text="Un symbole attribué aux anciens Égyptiens.",
             shots=[dict(clip="u:A001_11200859_C068.mov", start=1.5, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@Égyptiens", text="ÉGYPTE ANCIENNE", y=420, size=44)]),
        dict(text="Tu connaissais la légende ? Écris *oui* en commentaire.",
             shots=[dict(clip="u:A001_11200841_C056.mov", start=9.0, zoom=1.25, speed=0.7)],
             els=[dict(type="chip", at="@Écris", text="ÉCRIS « OUI »", y=330, size=40)]),
        dict(text="Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1086224.mov", start=0.5, zoom=1.3, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin: other first image, other music (REGLES_CONTENU.md §0, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_ring_finger_en_v1",
    music="864",
    first_shots=[dict(clip="u:N1113049.mov", start=3.0, zoom=1.2, speed=0.8)],
    texts=[
        "Why is the engagement ring worn on the *ring finger*?",
        "Legend says a vein runs from this finger straight to the heart: the vein of love.",
        "A lovely *legend*, nothing more.",
        "The circle, though, has real meaning: no beginning and no end, it stands for *eternity*.",
        "A symbol often traced back to ancient Egypt.",
        "Did you know the legend? Type *yes* in the comments.",
        "And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"ANNULAIRE ?": "RING FINGER?", "@veine": "@vein",
          "LÉGENDE": "LEGEND", "@sens": "@meaning", "ÉTERNITÉ": "ETERNITY", "@début": "@beginning",
          "SANS DÉBUT NI FIN": "NO BEGINNING, NO END", "@Égyptiens": "@Egypt", "ÉGYPTE ANCIENNE": "ANCIENT EGYPT",
          "@Écris": "@Type", "ÉCRIS « OUI »": "TYPE “YES”", "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
