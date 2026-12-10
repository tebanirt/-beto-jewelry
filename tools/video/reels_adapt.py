"""Adaptations of viral videos from other languages (Rayane, 10 Dec 2026: « trouver les vidéos les plus populaires en
anglais ou en espagnol… les traduire en français… en le rendant personnel à moi… les hooks qui marchent »).

Rule (REGLES_CONTENU.md §0bis): keep the hook, the structure and the angle; rewrite the words in French; use only our
own footage, our facts and a licensed track. Never their footage, their audio, their brand or a word-for-word script.
Each reel names its source video (views, shares, date) so the result can be compared with it.
"""
import sys
import pro
from reelkit import S
from reels_native import pill, cap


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


REELS = {"A01_indice": A01_indice}

if __name__ == "__main__":
    for n in sys.argv[1:] or list(REELS):
        out, total, bpm, st = pro.build(REELS[n]())
        print(f"{n}: {total:.2f}s @ {bpm} BPM -> {out}", flush=True)
