"""Footage rules shared by every engine (pro.build, explainer.render).

Never a ring or a stone on the little finger (Rayane, 10 and 11 Nov 2026: « pas de pierre sur le petit doigt »).
Every clip or photo where a ring, a ring sizer or loose stones (the diamond strip) sit on a client's finger, or a
ring is on a gloved finger, is banned. Allowed: rings in their box, held between fingers, Rayane, renders, CAD,
castings, loose stones on the pad.
"""

BANNED = {
    # consultation B-roll: test ring, ring sizer or stone strip on the client's fingers (pinky)
    "b1632222", "b1632324", "b1632578", "b1632718", "b1632967", "b1631022", "b1617830", "b1618811",
    "b1631850", "b1630568", "b1628298", "b1619751",
    # added 10 Dec 2026 after a frame-by-frame check: strip on the hand (b1618094), sizer on a finger (b1631226, b1631638)
    "b1618094", "b1631226", "b1631638",
    # added 10 Dec 2026 (zoomed frame check): the trial ring is passed onto the client's pinky
    "b1622602", "b1623343", "b1624169",
    # ring held at the tip of a black-glove finger (b1625425); loose stones laid on the client's fingers (b1631410)
    "b1625425", "b1631410",
    # added 15 Dec 2026 (frame check): loose stones on the client's hand (b1630681); trial ring held by the black glove
    # on a finger that may be the pinky (b1623967)
    "b1630681", "b1623967",
    # laptop screen = a competitor's product page (brilliantearth.com « Secret Garden », « Choose this setting ») with
    # Rayane's personal browser tabs: never presented as our 3D design (found 12 Nov 2026). Use the real CAD instead.
    "b1626602", "b1627599",
    # photos: ring worn on a finger of the black glove
    "img:1c6e1795-image.jpg", "img:761f226b-image.jpg", "img:2637c0bf-image.jpg", "img:e9997fda-image.jpg",
    "img:0590e1e4-image.jpg", "img:ce39d97b-image.jpg", "img:37721e80-image.jpg", "img:bd2f379f-image.jpg",
    "img:6785b0ea-image.jpg", "img:14712e3f-image.jpg", "img:3b236e76-image.jpg", "img:18ea6566-image.jpg",
    "img:8dfe3461-image.jpg", "img:143bf367-image.jpg", "img:650d2b9f-image.jpg", "img:6643f215-image.jpg",
    "img:70e308db-image.jpg", "img:8e1064f9-image.jpg", "img:4e1768ba-image.jpg", "img:21e5b775-image.jpg",
    "img:cc29454f-image.jpg", "img:fdfd8b36-image.jpg", "img:f513086b-image.jpg", "img:589b7947-image.jpg",
    "img:241cce9f-image.jpg", "img:24415bb1-image.jpg", "img:54566917-image.jpg", "img:60c85281-image.jpg",
    "img:783455ee-image.jpg", "img:ba0c6f27-image.jpg", "img:31bb3b32-image.jpg", "img:002c71b8-image.jpg",
    # iPhone clips: ring at the tip of a black-glove finger
    "u:N1087307.mov", "u:N1087984.mov", "u:N1089094.mov",
    # added 10 Dec 2026 (zoomed frame check): the band is slid onto a black-glove finger while sanding
    "u:N1107433.mov", "u:N1107900.mov", "u:N1108248.mov", "u:N1109994.mov",
    # added 11 Dec 2026 (frame check of the English renders): same sanding session, the band sits on a black-glove finger
    "u:N1108791.mov", "u:N1107658.mov",
    # added 16 Dec 2026 (frame check of the English render): the marquise ring sits on the tip of a black-glove
    # finger in the first 2 s (and from ~3 s the laptop shows another brand's page); banque_plans already said
    # « cadrage ambigu, à éviter » for N1104967 (ring held in the glove, maybe on a finger): now enforced here
    "b1626012", "u:N1104967.mov",
}

# Clips that are fine only at the start (seconds of source).
MAXEND = {
    "b1626012": 3.5,   # loose stones with tweezers: laptop from ~3 s, Brilliant Earth page readable from ~4.5 s
    "b1620314": 1.1,   # Rayane talking (face sharp); from ~1.2 s he lays the diamond strip on the client's hand
    "b1619438": 0.9,
    "b1617419": 1.4,   # wide shot of Rayane and a client; from ~1.5 s he hands the stone strip to her hand   # Rayane shows the strip; from ~1 s it lies on the client's fingers
}


def check(clip, start=0.0, dur=0.0, speed=1.0, where=""):
    """Raise SystemExit when a shot breaks a footage rule."""
    if clip in BANNED:
        raise SystemExit(f"{where}: refused, banned footage (ring or stone on a finger, glove, or a competitor's page): {clip}")
    lim = MAXEND.get(clip)
    if lim is not None and start + dur * speed > lim + 1e-6:
        raise SystemExit(f"{where}: {clip} used up to {start + dur * speed:.2f}s of source, past its limit {lim}s")
