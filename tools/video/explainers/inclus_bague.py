# Explainer court (~30 s) : « Ta bague arrive avec quoi, exactement ? ». Format de X_or_carats_v1 (une seule question
# claire, la leçon du 14 déc. 2026). Angle confiance et transparence (brief : la confiance avant tout) : ce que le
# client reçoit, sans prix ni promesse hors du brief. Raison d'enregistrer : comparer avant d'acheter.
# Faits (FAITS.md, « Beto Jewelry », brief §3 et §5) : certificat IGI pour toute pierre de 1 carat et plus ;
# certificat d'authenticité de la bague, qui sert à la faire assurer ; mise à grandeur offerte (un seul ajustement,
# après la réception ; jamais « à vie ») ; nettoyage et polissage à vie ; garantie de 12 mois sur les défauts de
# fabrication.
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Plans : F1617419 (Rayane et une cliente au bureau, ralenti, 1,4 s de source au plus : la personne de la 1re image), F1621163 (coffret de diamants),
# N1086738 (écrin), N1105846 (sciage d'une monture), N1114220 (moteur de polissage), N1086069 et N1086224 (écrins).
# Aucune bague sur un doigt, aucune bague tenue au gant sur fond bleu.
# Anglais : 1re image F1632098 (les mains de Rayane au-dessus des bagues) ; F1626012 écarté le 16 déc. (bague au bout du gant).
# « de un carat » se prononçait « d'Ankara » (contrôle Whisper du 16 déc.) : la voix dit « d'un carat ».
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.66)"], [0.38, "rgba(0,0,0,.4)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_inclus_bague_v1",
    voice="pocket:estelle",
    music="470", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Ta bague de fiançailles arrive avec *quoi*, exactement ?",
             shots=[dict(clip="b1617419", start=0.0, zoom=1.1, speed=0.65, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="AVEC QUOI ?", y=420, size=140, italic=True, color=GOLD, push=True)]),
        dict(text="Chez {Beto=Béto} : un *certificat* {IGI=I, G, I} pour toute pierre {de 1=d'un} carat et plus.",
             shots=[dict(clip="b1621163", start=0.3, zoom=1.15, speed=0.6, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@certificat", text="1 · CERTIFICAT IGI", y=420, size=44),
                  dict(type="chip", at="@pierre", text="DÈS 1 CARAT", y=520, size=32)]),
        dict(text="Un *certificat* d'authenticité de la bague, qui sert à la faire assurer.",
             shots=[dict(clip="u:N1086738.mov", start=0.2, zoom=1.15, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@certificat", text="2 · CERTIFICAT D'AUTHENTICITÉ", y=420, size=40),
                  dict(type="chip", at="@assurer", text="POUR L'ASSURANCE", y=520, size=32)]),
        dict(text="Une *mise à grandeur* offerte, après la réception.",
             shots=[dict(clip="u:N1105846.mov", start=1.0, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@mise", text="3 · MISE À GRANDEUR OFFERTE", y=420, size=40)]),
        dict(text="Le *nettoyage* et le polissage, à vie.",
             shots=[dict(clip="u:N1114220.mov", start=0.2, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@nettoyage", text="4 · NETTOYAGE À VIE", y=420, size=44)]),
        dict(text="Et une *garantie* de {12=douze} mois sur les défauts de fabrication.",
             shots=[dict(clip="u:N1086069.mov", start=0.3, zoom=1.2, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="chip", at="@garantie", text="5 · GARANTIE 12 MOIS", y=420, size=44)]),
        dict(text="Enregistre-la pour comparer. Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="b1620766", start=0.2, speed=0.8, slowmo=True, w=1), dict(clip="u:N1086224.mov", start=0.5, zoom=1.3, speed=0.8, slowmo=True, w=1.2)],
             els=[dict(type="chip", at="@Enregistre", text="ENREGISTRE-LA", y=330, size=40),
                  dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin: other first image, other music (REGLES_CONTENU.md §0, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_whats_included_en_v1",
    music="399",
    first_shots=[dict(clip="b1632098", start=0.4, zoom=1.1, speed=0.8, slowmo=True)],
    texts=[
        "Your engagement ring comes with *what*, exactly?",
        "At {Beto=Bay-toe} Jewelry: an {IGI=I, G, I} *certificate* for every stone of {1=one} carat and up.",
        "A *certificate* of authenticity for the ring, so you can get it insured.",
        "One free *resizing*, after you receive it.",
        "*Cleaning* and polishing, included for life.",
        "And a {12=twelve} month *warranty* on manufacturing defects.",
        "Save this to compare. And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"AVEC QUOI ?": "WITH WHAT?", "@certificat": "@certificate", "1 · CERTIFICAT IGI": "1 · IGI CERTIFICATE",
          "@pierre": "@stone", "DÈS 1 CARAT": "1 CARAT AND UP",
          "2 · CERTIFICAT D'AUTHENTICITÉ": "2 · CERTIFICATE OF AUTHENTICITY", "@assurer": "@insured",
          "POUR L'ASSURANCE": "FOR INSURANCE", "@mise": "@resizing", "3 · MISE À GRANDEUR OFFERTE": "3 · FREE RESIZING",
          "@nettoyage": "@Cleaning", "4 · NETTOYAGE À VIE": "4 · LIFETIME CLEANING", "@garantie": "@warranty",
          "5 · GARANTIE 12 MOIS": "5 · 12-MONTH WARRANTY", "@Enregistre": "@Save", "ENREGISTRE-LA": "SAVE THIS",
          "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
