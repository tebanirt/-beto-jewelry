"""Wave 21 (for 11 Dec 2026): four text-and-music reels built on the formats that did best so far
(BANQUE_FORMATS.md §2): the myth answered (W06, 55 % skip), « what comes with it » as a list (W05, 49.6 % skip),
verbatim Google reviews with Rayane in the first image (T01), and a legend debunked as share-bait.

Rules: only facts from FAITS.md, only our own footage (banque_plans, footage_rules), a licensed Mixkit track,
no price, no natural-vs-lab judgment, never a ring on the pinky or on a glove finger.
"""
import sys
import pro
from reelkit import S
from reels_native import pill, cap, b


def u(code, start, **kw):
    return S(f"u:{code}.mov", start, 1, **kw)


def W21_mythe_labo():
    """Myth answered in one word, then the GIA facts (FAITS.md, Science). Same angle as W06 (« Lab diamonds are
    fake », 165 views, 55.4 % skip, the best hook of the account), now in French with new footage."""
    shots = [
        dict(shot=b(1620766, 0.0, slowmo=True, fx=["kenburns", "glow"]), beats=4, tr="cut"),   # tray of loose stones
        dict(shot=u("C072", 12.0, zoom=1.55, cx=1080, cy=1800, fx=["punch"]), beats=4, tr="cut"),  # pink lab diamond
        dict(shot=u("N1086224", 0.0, zoom=1.35, fx=["kenburns"]), beats=4, tr="cut"),          # round solitaire, box
        dict(shot=b(1632098, 0.6, fx=["kenburns"]), beats=4, tr="cut"),                       # Rayane's hands, rings
        dict(shot=u("N1079544", 0.5, zoom=1.15, fx=["kenburns"]), beats=4, tr="cut"),          # real CAD
    ]
    texts = [
        dict(html=pill(["« Les diamants de labo,", "c'est du faux. »"], top=300), at=0, until=3),
        dict(html=cap("<span class='y'>Faux.</span>", top=1470), at=3, until=5),
        dict(html=cap("C'est du <span class='y'>carbone pur</span>,<br>dureté 10.", top=1440), at=5, until=8),
        dict(html=cap("Essentiellement les<br><span class='y'>mêmes propriétés</span><br>que le naturel (GIA).", top=1440), at=8, until=12),
        dict(html=cap("Naturel ou laboratoire ?<br>On t'aide à choisir,<br><span class='y'>sans jugement</span>.", top=1440), at=12, until=16),
        dict(html=cap("Consultation gratuite :<br>lien en bio.", top=1470), at=16, until=20),
    ]
    return dict(name="W21_mythe_labo", music="485", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def W21_inclus():
    """List of what comes with every ring (FAITS.md, Inclusions). List + « save it » = save-bait (W05 format)."""
    shots = [
        dict(shot=u("N1110865", 0.3, zoom=1.25, fx=["punch"]), beats=4, tr="cut"),     # prongs adjusted
        dict(shot=u("N1085654", 0.3, zoom=1.3, fx=["kenburns", "glow"]), beats=4, tr="cut"),  # box, side light
        dict(shot=u("N1105846", 1.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),    # sawing a set band on the bench pin (N1107433 banned: band on a glove finger)
        dict(shot=u("N1114220", 0.0, zoom=1.2, fx=["punch"]), beats=4, tr="cut"),       # polishing motor
        dict(shot=u("N1109773", 2.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),    # band in the foreground
        dict(shot=u("C073", 4.0, zoom=1.45, cx=1080, cy=1750, fx=["kenburns"]), beats=4, tr="cut"),  # finished ring
    ]
    texts = [
        dict(html=pill(["Ce qui vient avec", "ta bague chez nous :"], top=300), at=0, until=3),
        dict(html=cap("1. Le <span class='y'>certificat IGI</span><br>de ta pierre, dès 1 carat.", top=1440), at=3, until=7),
        dict(html=cap("2. Un certificat d'authenticité<br>pour la faire <span class='y'>assurer</span>.", top=1440), at=7, until=11),
        dict(html=cap("3. Le nettoyage et le polissage,<br><span class='y'>à vie</span>.", top=1440), at=11, until=15),
        dict(html=cap("4. Un <span class='y'>ajustement de grandeur</span><br>offert après la réception.", top=1440), at=15, until=19),
        dict(html=cap("Enregistre-la pour comparer.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=19, until=24),
    ]
    return dict(name="W21_inclus", music="225", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def W21_avis():
    """Verbatim Google reviews (FAITS.md, never reworded), Rayane in the first image: the format of T01, the only
    one that passed the 72 h bar in November. b1617419 only up to 1.4 s (after that a strip goes to her hand).
    Five shots (3 + four of 4 beats): the first cut (six 3-beat shots) froze from 10 s in the transition chain."""
    shots = [
        dict(shot=b(1617419, 0.0, slowmo=True, fx=["punch"]), beats=3, tr="cut"),      # Rayane and a client (< 1.4 s of source)
        dict(shot=b(1632098, 1.0, fx=["kenburns"]), beats=4, tr="cut"),                # Rayane's hands, rings
        dict(shot=u("N1086864", 0.0, zoom=1.3, fx=["kenburns", "glow"]), beats=4, tr="cut"),   # box, square stone
        dict(shot=u("C072", 7.0, zoom=1.5, cx=1080, cy=1800, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=u("N1113049", 3.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),    # polishing
    ]
    texts = [
        dict(html=pill(["Nos clients,", "sur Google :"], top=300), at=0, until=3),
        dict(html=cap("«&nbsp;Vous êtes vraiment<br><span class='y'>à l'écoute</span>.&nbsp;»", top=1440), at=3, until=6.5),
        dict(html=cap("«&nbsp;C'est <span class='y'>exactement</span><br>ce que je souhaitais.&nbsp;»", top=1440), at=6.5, until=10),
        dict(html=cap("«&nbsp;Au-dessus<br>de mes <span class='y'>attentes</span>.&nbsp;»", top=1440), at=10, until=13),
        dict(html=cap("«&nbsp;Le résultat est<br><span class='y'>parfait</span>&nbsp;!&nbsp;»", top=1440), at=13, until=16),
        dict(html=cap("Ta bague, ton histoire.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=16, until=19),
    ]
    return dict(name="W21_avis", music="783", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def W21_veine():
    """Legend debunked (FAITS.md: the « vena amoris » is a legend), then share-bait. No ring on a finger at all."""
    shots = [
        dict(shot=u("N1086224", 1.0, zoom=1.45, cx=1080, cy=1900, fx=["punch"]), beats=4, tr="cut"),  # solitaire, box
        dict(shot=u("C073", 9.0, zoom=1.5, cx=1080, cy=1800, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=u("N1106820", 2.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),    # filing a gold band
        dict(shot=u("N1086069", 0.5, zoom=1.3, fx=["kenburns", "glow"]), beats=4, tr="cut"),
        dict(shot=u("C072", 3.0, zoom=1.5, cx=1080, cy=1850, fx=["kenburns"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["On t'a dit que l'annulaire", "est relié au cœur ?"], top=300), at=0, until=3.5),
        dict(html=cap("La «&nbsp;<span class='y'>vena amoris</span>&nbsp;»…", top=1470), at=3.5, until=6),
        dict(html=cap("c'est une <span class='y'>légende</span>.", top=1470), at=6, until=8.5),
        dict(html=cap("Mais c'est quand même<br>le doigt de <span class='y'>ta bague</span>.", top=1440), at=8.5, until=12),
        dict(html=cap("Envoie ça à quelqu'un<br>qui y <span class='y'>croyait</span>.", top=1440), at=12, until=15),
        dict(html=cap("Sur mesure à Montréal.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=15, until=20),
    ]
    return dict(name="W21_veine", music="228", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


def W21_valentin():
    """For 12 Dec 2026, the day after the Christmas deadline: the approved Valentine's dates (FAITS.md, brief §6:
    order by 31 January in gold, 24 January in platinum). Never a delivery date, never « guaranteed »."""
    shots = [
        dict(shot=u("N1085654", 0.0, zoom=1.35, fx=["punch"]), beats=4, tr="cut"),     # box, side light
        dict(shot=u("C073", 14.0, zoom=1.5, cx=1080, cy=1800, fx=["kenburns", "glow"]), beats=4, tr="cut"),
        # CAD under « En platine » : never a finished ring there, or it reads as « this ring is platinum »
        dict(shot=u("N1081795", 0.0, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),
        dict(shot=u("N1111077", 0.3, zoom=1.2, fx=["kenburns"]), beats=4, tr="cut"),   # file through the ring (N1107433 banned)
        dict(shot=u("N1086224", 0.5, zoom=1.35, fx=["kenburns"]), beats=4, tr="cut"),
    ]
    texts = [
        dict(html=pill(["Trop tard", "pour Noël ?"], top=300), at=0, until=3),
        dict(html=cap("Pas pour la<br><span class='y'>Saint-Valentin</span>.", top=1470), at=3, until=6),
        dict(html=cap("Commande avant<br>le <span class='y'>31 janvier</span>.", top=1440), at=6, until=9.5),
        dict(html=cap("En platine :<br>avant le <span class='y'>24 janvier</span>.", top=1440), at=9.5, until=13),
        dict(html=cap("Design 3D en 48 h.<br>Consultation gratuite :<br>lien en bio.", top=1440), at=13, until=18),
    ]
    return dict(name="W21_valentin", music="485", shots=shots, texts=texts, end=dict(beats=0, overlay=True, layers={}))


REELS = {"W21_mythe_labo": W21_mythe_labo, "W21_inclus": W21_inclus, "W21_avis": W21_avis, "W21_veine": W21_veine,
         "W21_valentin": W21_valentin}

if __name__ == "__main__":
    for n in sys.argv[1:] or list(REELS):
        out, total, bpm, st = pro.build(REELS[n]())
        print(f"{n}: {total:.2f}s @ {bpm} BPM -> {out}", flush=True)
