# Explainer adapté d'une vidéo virale en anglais (TikTok, 674 k vues, 42 k partages, nov. 2026 : « How many rings do
# you have to buy your girlfriend? You said 1. Jewelers say 6. And 1 was invented to dump Russian diamonds »).
# Adaptation (REGLES_CONTENU.md §0bis) : on garde l'accroche, la liste et le retournement ; le texte est réécrit en
# français, les chiffres américains sont retirés, et la fin ramène à la bague dessinée sur mesure. Aucun plan de la vidéo
# d'origine. Style « éditorial ». Format long (~60 s).
# Faits sourcés :
# - Avant la Deuxième Guerre, environ 1 bague de fiançailles sur 10 avait un diamant ; 8 sur 10 à la fin du siècle ;
#   « deux mois de salaire » : pubs de De Beers aux États-Unis dans les années 1980 (BBC News, 16 mai 2014, « De Beers myth »).
# - Bague d'éternité en diamants lancée par De Beers dans les années 1960 pour écouler de petits diamants soviétiques
#   (souvent moins de 0,25 ct) ; slogan « She married you for richer or poorer. Let her know how it's going. »
#   (Edward Jay Epstein, The Atlantic, févr. 1982 ; The Times, 2009 ; article Wikipédia « Eternity ring »).
# Plans : écrins (N1085654, N1085899, N1086069, N1086224, N1086738, N1086864), coffret de diamants (F1620766, F1621163),
# atelier (N1104119, N1104605, N1111529, N1113049), CAD (N1079929, N1080839), bague rose (C072), fin sur la consultation.
# Évités : N1087307, N1087984, N1089094 (bague tenue au bout du gant noir).
# Voix : Pocket TTS « estelle » (Kyutai ; voix CML-TTS, CC BY 4.0 : crédit dans la description).

C72 = "u:C072.mov"

SCRIPT = dict(
    name="X_six_bagues_v1",
    voice="pocket:estelle",
    music="470", music_vol=0.26,
    gap=0.2, tail=2.6,
    cap_words=3, cap_chars=18,
    style=dict(capY=1240, capFont="Jost", capWeight=600, capSize=62),
    lines=[
        dict(text="Combien de bagues ton chum doit t'acheter ? Toi, tu dis une. Les bijoutiers en comptent *six*.",
             shots=[dict(clip="u:N1086738.mov", start=0.0, zoom=1.3, speed=0.75)],
             els=[dict(type="kicker", text="COMBIEN DE BAGUES ?", y=250, size=34, ls=8),
                  dict(type="title", at="@six", text="6", y=420, size=240, italic=True, color="#d8b46a", push=True)]),
        dict(text="Et l'une d'elles a été lancée pour écouler de *petits* diamants.",
             shots=[dict(clip="b1620766", start=0.0, speed=0.6)]),
        dict(text="Un : la bague de promesse. Deux : la bague de fiançailles. Trois : les alliances, la sienne et la tienne.",
             shots=[dict(clip="u:N1085654.mov", start=1.2, zoom=1.35, speed=0.7, w=1),
                    dict(clip=C72, start=1.0, zoom=1.3, cx=1080, cy=1850, w=1),
                    dict(clip="u:N1104605.mov", start=0.2, zoom=1.2, speed=0.8, w=1)],
             els=[dict(type="chip", at="@promesse", text="1 · PROMESSE", y=330, size=38),
                  dict(type="chip", at="@fiançailles", text="2 · FIANÇAILLES", y=400, size=38),
                  dict(type="chip", at="@alliances", text="3 · ALLIANCES", y=470, size=38)]),
        dict(text="Quatre : le cadeau de naissance. Cinq : la bague d'éternité. Six : la bague trois pierres, passé, présent, futur.",
             shots=[dict(clip="u:N1086224.mov", start=0.0, zoom=1.3, speed=0.7, w=1),
                    dict(clip="u:N1113049.mov", start=1.0, zoom=1.15, w=1),
                    dict(clip="u:N1086864.mov", start=0.0, zoom=1.3, speed=0.7, w=1)],
             els=[dict(type="chip", at="@naissance", text="4 · NAISSANCE", y=330, size=38),
                  dict(type="chip", at="@d'éternité", text="5 · ÉTERNITÉ", y=400, size=38),
                  dict(type="chip", at="@pierres", text="6 · TROIS PIERRES", y=470, size=38)]),
        dict(text="Ton portefeuille vient de quitter la *conversation*.",
             shots=[dict(clip="u:N1104119.mov", start=1.0, zoom=1.15, speed=0.9)]),
        dict(text="Qui a rendu ces bagues aussi incontournables ? En bonne partie, la publicité d'une compagnie de *diamants*.",
             shots=[dict(clip="u:N1085899.mov", start=0.0, zoom=1.3, speed=0.6)]),
        dict(text="Selon la {BBC=B B C}, juste avant la Deuxième Guerre, à peine une bague de fiançailles sur dix avait un diamant. À la fin du siècle : *huit* sur dix.",
             shots=[dict(clip="b1621163", start=0.0, speed=0.55, w=1), dict(clip="u:N1086069.mov", start=0.0, zoom=1.3, speed=0.7, w=1)],
             els=[dict(type="chip", at="@peine", text="AVANT 1940 : 1 SUR 10", y=330, size=38),
                  dict(type="chip", at="@huit", text="FIN DU SIÈCLE : 8 SUR 10", y=410, size=38)]),
        dict(text="La règle des deux mois de salaire ? Une pub, elle aussi, dans les années {1980=quatre-vingt}.",
             shots=[dict(clip="u:N1080839.mov", start=0.5, zoom=1.15, speed=0.9)],
             els=[dict(type="chip", at="@pub", text="« 2 MOIS DE SALAIRE » = UNE PUB", y=330, size=36)]),
        dict(text="Et la bague d'éternité ? Selon le journaliste Edward Jay Epstein, l'industrie du diamant l'a lancée dans les années {1960=soixante}, pour écouler de petits diamants *soviétiques*.",
             shots=[dict(clip="b1620766", start=0.8, speed=0.55, w=1), dict(clip="u:N1111529.mov", start=0.0, zoom=1.2, speed=0.8, w=1)],
             els=[{"type": "year", "from": 1940, "to": 1960, "y": 420, "size": 150}]),
        dict(text="Leur slogan aux maris : « Elle t'a épousé dans la richesse comme dans la pauvreté. Montre-lui où tu en *es*. »",
             shots=[dict(clip="u:N1113049.mov", start=3.0, zoom=1.2, w=1), dict(clip="u:N1085654.mov", start=0.5, zoom=1.45, speed=0.6, w=1)]),
        dict(text="Envoie ça au chum qui vient de commencer à *économiser*.",
             shots=[dict(clip="u:N1086069.mov", start=1.0, zoom=1.35, speed=0.8)]),
        dict(text="Chez {Beto=Béto}, celle qui compte vraiment, c'est celle qu'on dessine pour *elle*, avec toi.",
             shots=[dict(clip="u:N1079929.mov", start=0.0, zoom=1.15, w=1), dict(clip=C72, start=4.0, zoom=1.6, cx=1080, cy=1950, w=1)]),
        dict(text="Si tu veux ta bague sur mesure, arrête d'attendre : book ta consultation gratuite dès maintenant avec Rayane.",
             shots=[dict(clip="b1620314", start=0.0, speed=0.8, slowmo=True, w=0.75), dict(clip="b1632098", start=0.8, speed=0.7, w=1),
                    dict(clip="u:C072.mov", start=8.0, zoom=1.5, cx=1080, cy=1800, speed=0.7, w=1.2)],
             els=[dict(type="scrim", at="@book", stops=[[0, "rgba(0,0,0,0)"], [0.35, "rgba(0,0,0,.12)"], [0.55, "rgba(0,0,0,.5)"], [1, "rgba(0,0,0,.72)"]]),
                  dict(type="endcard", at="@book", text="Consultation gratuite", cta="Lien en bio", sub="Beto Jewelry · Montréal", y=1000, w=860, capTo=800)]),
    ],
)
SCRIPT["global"] = [dict(type="grain", vig=0.45, amt=0.035), dict(type="frame")]

# English twin (Rayane, 11 Dec. 2026). python explainer.py <this> --lang en
EN = dict(
    name="X_six_rings_en_v1",
    texts=[
        "How many rings should your partner buy you? You'd say one. Jewelers count *six*.",
        "And one of them was launched to move *small* diamonds.",
        "One: the promise ring. Two: the engagement ring. Three: the wedding bands, one for each of you.",
        "Four: the push present, after a birth. Five: the eternity ring. Six: the three-stone ring, past, present, future.",
        "Your wallet just left the *chat*.",
        "Who made these rings feel essential? Largely, a diamond company's *advertising*.",
        "According to the {BBC=B B C}, just before World War Two, barely one engagement ring in ten had a diamond. By the end of the century: *eight* in ten.",
        "The two months' salary rule? An ad too, in the {1980s=nineteen eighties}.",
        "And the eternity ring? According to journalist Edward Jay Epstein, the diamond industry launched it in the {1960s=sixties} to sell small *Soviet* diamonds.",
        "Their slogan to husbands: “She married you for richer or poorer. Let her know how it's *going*.”",
        "Send this to the boyfriend who just started *saving*.",
        "At {Beto=Bay-toe}, the one that really counts is the one we design for *her*, with you.",
        "If you want a custom ring, stop waiting: book your free consultation with Rayane today.",
    ],
    swap={"COMBIEN DE BAGUES ?": "HOW MANY RINGS?",
          "1 · PROMESSE": "1 · PROMISE", "@promesse": "@promise",
          "2 · FIANÇAILLES": "2 · ENGAGEMENT", "@fiançailles": "@engagement",
          "3 · ALLIANCES": "3 · WEDDING BANDS", "@alliances": "@wedding",
          "4 · NAISSANCE": "4 · PUSH PRESENT", "@naissance": "@push",
          "5 · ÉTERNITÉ": "5 · ETERNITY", "@d'éternité": "@eternity",
          "6 · TROIS PIERRES": "6 · THREE-STONE", "@pierres": "@three-stone",
          "AVANT 1940 : 1 SUR 10": "BEFORE 1940: 1 IN 10", "@peine": "@barely",
          "FIN DU SIÈCLE : 8 SUR 10": "BY 2000: 8 IN 10", "@huit": "@eight",
          "« 2 MOIS DE SALAIRE » = UNE PUB": "“2 MONTHS' SALARY” = AN AD", "@pub": "@ad",
          "Consultation gratuite": "Free consultation", "Lien en bio": "Link in bio", "Beto Jewelry · Montréal": "Beto Jewelry · Montreal"},
)
