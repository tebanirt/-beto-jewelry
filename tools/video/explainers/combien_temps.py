# Explainer court (~30 s) : « Une bague sur mesure, ça prend combien de temps ? » Une seule question, des réponses chiffrées
# (leçon du 16 déc. 2026 : une question à réponse chiffrée retient mieux qu'un débat).
# Faits : FAITS.md, section Beto Jewelry (brief) : consultation gratuite (1 h), en personne à Montréal ou en vidéo ;
# design 3D en 48 h, révisions incluses ; bague prête en 2 semaines après l'approbation (3 semaines en platine).
# Aucune date de livraison promise ; aucun prix.
# 1re image (règle du §2 : une personne) : mains gantées au sciage d'une monture sertie (N1105846).
# Plans : coffret de diamants sur la table de consultation (F1621163, F1620766 : transitions de moins de 2 s, au ralenti),
# CAD (N1081159, jamais publié ; N1078916), établi (limage N1106820, ponçage N1109773, polissage N1113049),
# monture à griffes (N1110865), écrin (N1086224, N1085654). Aucune bague sur un doigt, aucun écran d'une autre marque.
# Semaine du 14 déc. : étalonnage léger (images telles que filmées), la variable de la semaine.
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

GOLD = "#d8b46a"
SCRIM_TOP = [[0, "rgba(0,0,0,.66)"], [0.38, "rgba(0,0,0,.4)"], [0.62, "rgba(0,0,0,0)"]]

SCRIPT = dict(
    name="X_combien_temps_v1",
    voice="pocket:estelle",
    music="866", music_vol=0.24,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Bodoni", capWeight=600, capSize=64),
    lines=[
        dict(text="Une bague sur mesure, ça prend combien de *temps* ? Voici les vraies étapes.",
             shots=[dict(clip="u:N1105846.mov", start=0.3, zoom=1.15, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="COMBIEN DE TEMPS ?", y=420, size=96, italic=True, color=GOLD, push=True),
                  dict(type="kicker", at="@vraies", text="BAGUE SUR MESURE", y=250, size=34, ls=8)]),
        dict(text="D'abord, une consultation gratuite d'*une heure*, en personne à Montréal ou en vidéo.",
             shots=[dict(clip="b1621163", start=0.0, speed=0.8, slowmo=True, w=1.0), dict(clip="b1620766", start=0.0, speed=0.8, slowmo=True, w=1.0)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="1 H", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@gratuite", text="CONSULTATION GRATUITE", y=620, size=36)]),
        dict(text="Ensuite, ton design en *trois D*, en quarante-huit heures. Les révisions sont incluses.",
             shots=[dict(clip="u:N1081159.mov", start=0.0, zoom=1.1, speed=0.8, w=1.2), dict(clip="u:N1078916.mov", start=0.2, zoom=1.1, speed=0.8, w=1.0)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="48 H", y=420, size=150, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@design", text="DESIGN 3D", y=620, size=38),
                  dict(type="chip", at="@révisions", text="RÉVISIONS INCLUSES", y=710, size=36)]),
        dict(text="Tu approuves, et ta bague part à l'atelier : elle est limée, poncée, polie.",
             shots=[dict(clip="u:N1106820.mov", start=1.0, zoom=1.15, speed=0.8, w=1.2), dict(clip="u:N1109773.mov", start=2.5, zoom=1.15, speed=0.8, w=1.0), dict(clip="u:N1113049.mov", start=1.0, zoom=1.15, speed=0.8, w=1.0)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="kicker", at="@l'atelier", text="À L'ATELIER", y=250, size=34, ls=8),
                  dict(type="chip", at="@limée", text="LIMAGE", y=620, size=38),
                  dict(type="chip", at="@poncée", text="PONÇAGE", y=710, size=38),
                  dict(type="chip", at="@polie", text="POLISSAGE", y=800, size=38)]),
        dict(text="Elle est prête *deux semaines* après ton approbation. En platine : trois semaines.",
             shots=[dict(clip="u:N1110865.mov", start=1.4, zoom=1.2, speed=0.8)],
             els=[dict(type="scrim", stops=SCRIM_TOP),
                  dict(type="title", text="2 SEMAINES", y=420, size=120, italic=True, color=GOLD, push=True),
                  dict(type="chip", at="@platine", text="PLATINE : 3 SEMAINES", y=620, size=36)]),
        dict(text="Toi, tu la voudrais pour quand ? Écris-le en commentaire.",
             shots=[dict(clip="u:N1086224.mov", start=0.3, zoom=1.2, speed=0.8, slowmo=True)],
             els=[dict(type="chip", at="@Écris", text="ÉCRIS TA DATE", y=330, size=40)]),
        dict(text="Et pour ta bague sur mesure : consultation gratuite avec Rayane, lien en bio.",
             shots=[dict(clip="u:N1085654.mov", start=0.5, zoom=1.25, speed=0.8, slowmo=True)],
             els=[dict(type="scrim", at="@consultation", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@consultation", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.5, amt=0.04), dict(type="frame")]

# English twin: other first image, other music (REGLES_CONTENU.md §00, 13 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_how_long_en_v1",
    music="485",
    first_shots=[dict(clip="u:N1104605.mov", start=0.2, zoom=1.15, speed=0.8, slowmo=True)],
    texts=[
        "How long does a custom ring *take*? Here are the real steps.",
        "First, a free consultation of *one hour*, in person in Montreal or by video.",
        "Then your *three D* design, in forty-eight hours. Revisions included.",
        "You approve it, and your ring goes to the workshop: filed, sanded, polished.",
        "It's ready *two weeks* after your approval. In platinum: three weeks.",
        "When would you want yours? Write it in the comments.",
        "And for your custom ring: free consultation with Rayane, link in bio.",
    ],
    swap={"COMBIEN DE TEMPS ?": "HOW LONG?", "BAGUE SUR MESURE": "CUSTOM RING", "@vraies": "@real",
          "@gratuite": "@free", "CONSULTATION GRATUITE": "FREE CONSULTATION",
          "@design": "@design", "DESIGN 3D": "3D DESIGN", "@révisions": "@Revisions", "RÉVISIONS INCLUSES": "REVISIONS INCLUDED",
          "@l'atelier": "@workshop", "À L'ATELIER": "AT THE WORKSHOP", "@limée": "@filed", "LIMAGE": "FILING",
          "@poncée": "@sanded", "PONÇAGE": "SANDING", "@polie": "@polished", "POLISSAGE": "POLISHING",
          "2 SEMAINES": "2 WEEKS", "@platine": "@platinum", "PLATINE : 3 SEMAINES": "PLATINUM: 3 WEEKS",
          "@Écris": "@Write", "ÉCRIS TA DATE": "WRITE YOUR DATE", "@consultation": "@free",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
