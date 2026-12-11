"""Adaptations of viral videos from other languages (Rayane, 10 Dec 2026: « trouver les vidéos les plus populaires en
anglais ou en espagnol… les traduire en français… en le rendant personnel à moi… les hooks qui marchent »).

Rule (REGLES_CONTENU.md §0bis): keep the hook, the structure and the angle; rewrite the words in French; use only our
own footage, our facts and a licensed track. Never their footage, their audio, their brand or a word-for-word script.
Each reel names its source video (views, shares, date) so the result can be compared with it.
"""
import sys
import pro
from reelkit import S
from reels_native import pill, cap, b


def u(code, start, **kw):
    return S(f"u:{code}.mov", start, 1, **kw)


def A01_indice():
    """« The hint ». Sources: TikTok EN, Oct. 2026, 789 k views, 64 k shares (« Send this to someone who needs the
    hint »); TikTok ES, Nov. 2026, 822 k views, 23 k shares (« Yo no quiero presionar a nadie, pero el tiempo está
    corriendo… Si te apareció este video, ya sabes qué hacer »). Both are share-bait: the viewer sends it to a partner.
    Shares per reach is the strongest signal for reaching non-followers (Mosseri). No price, no fact to source."""
    shots = [
        dict(shot=u("N1086069", 0.0, zoom=1.25, fx=["punch"]), beats=4, tr="cut"),                 # ring box, front
        dict(shot=u("C072", 1.0, zoom=1.6, cx=1080, cy=1950, fx=["kenburns"]), beats=4, tr="cut"),   # pink stone, turning
        dict(shot=u("N1085654", 1.0, zoom=1.35, fx=["kenburns"]), beats=2, tr="cut"),              # box, side light
        dict(shot=u("C073", 0.5, zoom=1.25, cx=1080, cy=1690), beats=4, tr="cut"),                 # floral head, back
        dict(shot=u("N1086224", 0.0, zoom=1.3, fx=["kenburns"]), beats=4, tr="cut"),               # round solitaire
    ]
    texts = [
        dict(html=pill(["Je veux pas mettre", "de pression…"], top=300), at=0, until=3.2),
        dict(html=cap("mais si cette vidéo<br>est apparue sur <span class='y'>ton fil</span>…", top=1470), at=3.2, until=7.3),
        dict(html=cap("c'est un <span class='y'>signe</span>.", top=1470), at=7.3, until=9.5),
        dict(html=cap("Envoie-la à la personne<br>qui doit <span class='y'>comprendre</span><br><span class='y'>le message</span>.", top=1440), at=9.5, until=14.5),
        dict(html=cap("Sur mesure à Montréal.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=14.5, until=19.8),
    ]
    return dict(name="A01_indice", music="432", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def A02_cachette():
    """« 3 règles avant d'acheter sa bague en cachette ». Source: TikTok ES, 712 k views, 6 k shares (« Regla de oro:
    si ya eligió el color de oro, no improvises »). List format, save-bait. Facts: FAITS.md (one resize offered after
    delivery). No price."""
    shots = [
        dict(shot=u("N1104605", 0.3, zoom=1.25, fx=["punch"]), beats=3, tr="cut"),
        dict(shot=u("C072", 3.0, zoom=1.55, cx=1080, cy=1850, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=u("N1086224", 0.3, zoom=1.3, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=b(1656960, 0.2, slowmo=True, fx=["kenburns", "glow"]), beats=4, tr="cut"),
        dict(shot=u("N1079929", 0.5, zoom=1.15, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=u("N1086864", 0.0, zoom=1.3, fx=["punch"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["Tu achètes sa bague", "en cachette ?"], top=300), at=0, until=3),
        dict(html=cap("1. Regarde la couleur d'or<br>qu'elle porte <span class='y'>déjà</span>.", top=1440), at=3, until=7),
        dict(html=cap("2. Emprunte une bague<br>qu'elle porte à <span class='y'>l'annulaire</span>,<br>pour la grandeur.", top=1440), at=7, until=11),
        dict(html=cap("3. Demande à sa <span class='y'>meilleure amie</span><br>quelle forme de pierre<br>elle aime.", top=1440), at=11, until=15),
        dict(html=cap("Grandeur pas parfaite ?<br>Un <span class='y'>ajustement offert</span><br>après la réception.", top=1440), at=15, until=19),
        dict(html=cap("Enregistre-la pour plus tard.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=19, until=23),
    ]
    return dict(name="A02_cachette", music="470", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def A03_deux():
    """« Opinion impopulaire : c'est une décision à deux ». Source: TikTok ES, 820 k views (« El anillo es una decisión
    de dos, no de toda la familia »). Short opinion, share-bait. No fact, no price."""
    shots = [
        dict(shot=u("N1113049", 1.0, zoom=1.2, fx=["punch"]), beats=3, tr="cut"),
        dict(shot=u("C073", 2.0, zoom=1.5, cx=1080, cy=1850, fx=["kenburns"]), beats=3, tr="cut"),   # ring above the captions
        dict(shot=b(1625121, 0.0, fx=["kenburns"]), beats=3, tr="cut"),
        dict(shot=u("N1085899", 0.0, zoom=1.3, fx=["punch"]), beats=3, tr="cut"),
        dict(shot=u("N1104119", 2.0, zoom=1.15, fx=["kenburns"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["Opinion impopulaire :"], top=300), at=0, until=3),
        dict(html=cap("Ta bague de fiançailles,<br>c'est une décision<br><span class='y'>à deux</span>.", top=1440), at=0.6, until=4.5),
        dict(html=cap("Pas celle de<br><span class='y'>ta belle-mère</span>.", top=1440), at=4.5, until=7),
        dict(html=cap("Pas celle du<br><span class='y'>groupe de discussion</span>.", top=1440), at=7, until=9.5),
        dict(html=cap("Envoie ça à quelqu'un<br>qui demande l'avis<br>de <span class='y'>tout le monde</span>.", top=1440), at=9.5, until=13),
        dict(html=cap("Sur mesure à Montréal.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=13, until=16),
    ]
    return dict(name="A03_deux", music="399", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def A04_vitrine():
    """« Pourquoi on n'a pas de vitrine ? ». Source: TikTok EN, 3.5 M views, 73 k shares (« Stop overpaying for your
    engagement ring at the mall »). Rewritten around our own process only: no competitor, no figure about others.
    Facts: FAITS.md (private offices, 3D design in 48 h, ready 2 weeks after approval, 3 in platinum)."""
    shots = [
        dict(shot=b(1625121, 0.2, fx=["punch"]), beats=3, tr="cut"),
        dict(shot=b(1626012, 0.2, slowmo=True, fx=["kenburns", "glow"]), beats=3, tr="cut"),   # < 3.5 s of source (MAXEND)
        dict(shot=u("N1080839", 1.0, zoom=1.15, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=b(1632098, 0.8, fx=["kenburns"]), beats=3, tr="cut"),
        dict(shot=u("N1111529", 0.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=u("C072", 6.0, zoom=1.5, cx=1080, cy=1800, fx=["kenburns"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["Pourquoi on n'a", "pas de vitrine ?"], top=300), at=0, until=3),
        dict(html=cap("Parce que ta bague<br><span class='y'>n'existe pas encore</span>.", top=1440), at=3, until=6),
        dict(html=cap("On la dessine en 3D<br>pour toi, en <span class='y'>48 h</span>.", top=1440), at=6, until=10),
        dict(html=cap("Tu la changes<br>jusqu'à ce qu'elle soit <span class='y'>parfaite</span>.", top=1440), at=10, until=13),
        dict(html=cap("Elle est prête <span class='y'>2 semaines</span><br>après ton approbation.", top=1440), at=13, until=17),
        dict(html=cap("Consultation gratuite<br>dans un bureau privé à Montréal.<br>Lien en bio.", top=1440), at=17, until=21),
    ]
    return dict(name="A04_vitrine", music="866", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def A05_sapin():
    """Christmas deadline, the approved ad copy word for word (brief §6, FAITS.md): « Une bague sur mesure sous le
    sapin ? Design 3D en 48 h, bague prête en 2 semaines. Commandez avant le 11 décembre. » Angle borrowed from the
    deadline story (TikTok EN, 13.5 M views: « il la faut dans deux semaines »). Never a delivery date."""
    shots = [
        dict(shot=u("C073", 1.0, zoom=1.45, cx=1080, cy=1600, fx=["punch"]), beats=3, tr="cut"),
        dict(shot=u("N1080839", 3.0, zoom=1.15, fx=["kenburns"]), beats=3, tr="cut"),
        dict(shot=u("N1104119", 4.0, zoom=1.15, fx=["kenburns"]), beats=3, tr="cut"),
        dict(shot=u("N1113049", 5.0, zoom=1.2, fx=["kenburns"]), beats=3, tr="cut"),
        dict(shot=u("N1086069", 1.5, zoom=1.35, fx=["kenburns", "glow"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["Une bague sur mesure", "sous le sapin ?"], top=300), at=0, until=3),
        dict(html=cap("Design 3D<br>en <span class='y'>48 h</span>,", top=1440), at=3, until=6),
        dict(html=cap("bague prête<br>en <span class='y'>2 semaines</span>.", top=1440), at=6, until=9),
        dict(html=cap("Commandez avant<br>le <span class='y'>11 décembre</span>.", top=1440), at=9, until=12.5),
        dict(html=cap("Consultation gratuite :<br>lien en bio.", top=1440), at=12.5, until=16),
    ]
    return dict(name="A05_sapin", music="432", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def A06_indice_recu():
    """Variant of A01_indice seen from the receiver: one change only, the hook (« Si quelqu'un t'a envoyé cette
    vidéo… »). Same sources as A01 (TikTok EN 789 k views / 64 k shares, ES 822 k views). No fact, no price."""
    shots = [
        dict(shot=u("N1086738", 0.0, zoom=1.3, fx=["punch"]), beats=4, tr="cut"),
        dict(shot=u("N1113049", 3.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=b(1621466, 0.3, slowmo=True, fx=["kenburns", "glow"]), beats=3, tr="cut"),
        dict(shot=u("N1085899", 0.0, zoom=1.3, fx=["kenburns"]), beats=3, tr="cut"),
        dict(shot=u("C072", 9.0, zoom=1.5, cx=1080, cy=1750, fx=["kenburns"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["Si quelqu'un t'a envoyé", "cette vidéo…"], top=300), at=0, until=3.5),
        dict(html=cap("ce n'est <span class='y'>pas un hasard</span>.", top=1470), at=3.5, until=6.5),
        dict(html=cap("Réponds-lui juste :<br>« <span class='y'>message reçu</span> ».", top=1440), at=6.5, until=10.5),
        dict(html=cap("Ou renvoie-la<br>à la personne qui doit<br><span class='y'>comprendre</span>.", top=1440), at=10.5, until=14.5),
        dict(html=cap("Sur mesure à Montréal.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=14.5, until=18.5),
    ]
    return dict(name="A06_indice_recu", music="470", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


REELS = {"A01_indice": A01_indice, "A02_cachette": A02_cachette, "A03_deux": A03_deux, "A04_vitrine": A04_vitrine, "A05_sapin": A05_sapin, "A06_indice_recu": A06_indice_recu}

if __name__ == "__main__":
    for n in sys.argv[1:] or list(REELS):
        out, total, bpm, st = pro.build(REELS[n]())
        print(f"{n}: {total:.2f}s @ {bpm} BPM -> {out}", flush=True)
