"""Timing, mechanics and acting of the 3D zen clip, in bars. Pure Python: no bpy.

A wooden toy sits on a rocker and wants to stop the world. He hammers two pegs until
nothing moves. Then he pulls them out.

Tilt is in degrees; + means that his (left) end goes down.
"""

import math
from bisect import bisect_right
from dataclasses import dataclass

BARS = 68
DREAM = (5.6, 10)
HOLD = (50.6, 58)
# (bar, strength): the dust shows the breath.
EXHALES = [(c + i, 0.5) for c in (10, 26, 42) for i in (0, 2)]
EXHALES += [(58, 1.6), (60, 0.5), (64, 0.5), (66, 0.4)]
RADIUS = 7.0  # of the runners
PEG_X = (-0.5, 0.5)
HOME = -2.5
EVENTS = {
    "asleep": 4.7,
    "scream": 6.5,
    "peg_1": (17.0, 17.4),
    "peg_2": (33.0, 33.3),
    "copy_falls": 35.0,
    "lid_opens": 40.2,
    "duck_jumps": 41.5,
    "duck_lands": 42.05,
    "peg_3": (48.75, 49.3),
    "breath_bursts": 58.0,
    "pull": (63.0, 63.5),
}


@dataclass(frozen=True)
class Timeline:
    bpm: float = 70
    fps: int = 24

    @property
    def per_bar(self):
        return 4 * 60 / self.bpm * self.fps

    def frame(self, bar):
        return 1 + round(bar * self.per_bar)

    def bar(self, frame):
        return (frame - 1) / self.per_bar

    @property
    def end(self):
        return self.frame(BARS) - 1


# --- tracks -----------------------------------------------------------------


def lerp(a, b, u):
    if isinstance(a, tuple):
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    return a + (b - a) * u


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class Track:
    """Values at bars, smooth between them."""

    def __init__(self, *keys):
        self.at = [k[0] for k in keys]
        self.val = [k[1] for k in keys]
        assert self.at == sorted(self.at), self.at

    def __call__(self, b):
        i = bisect_right(self.at, b)
        if i == 0:
            return self.val[0]
        if i == len(self.at):
            return self.val[-1]
        a, z = self.at[i - 1], self.at[i]
        return lerp(self.val[i - 1], self.val[i], smooth((b - a) / (z - a)))


def wobble(b, start, size, rate=5.0, decay=5.0):
    """A knock: a fast swing that dies out."""
    d = b - start
    return (
        size * math.sin(2 * math.pi * rate * d) * math.exp(-decay * d) if d >= 0 else 0
    )


def breathing(b):
    """-1 when the lungs are empty, 1 when they are full. One bar out, one bar in."""
    return math.cos(math.pi * b)


# --- mechanics --------------------------------------------------------------

_peg = (
    Track(
        (16.9, 1.0),
        (17.0, 0.5),
        (17.3, 0.5),
        (17.4, 0.05),
        (48.7, 0.05),
        (48.75, 0.0),
        (62.75, 0.0),
        (63.0, 1.5),
        (63.1, 1.7),
    ),
    Track(
        (32.9, 1.0),
        (33.0, 0.5),
        (33.22, 0.5),
        (33.3, 0.05),
        (49.25, 0.05),
        (49.3, 0.0),
        (63.25, 0.0),
        (63.5, 1.5),
        (63.6, 1.7),
    ),
)


def peg_height(side, b):
    """How far the lower end is above the table when the platform is level."""
    return _peg[side](b)


def peg_gap(side, b):
    """The real distance from the lower end of the peg to the table."""
    a = math.radians(tilt(b))
    down = RADIUS - peg_height(side, b)
    return RADIUS + PEG_X[side] * math.sin(a) - down * math.cos(a)


_tilt = Track(
    (0, 2.5),
    (0.5, -2),
    (1, 1.4),
    (1.5, -0.8),
    (2, 0),
    (3.5, -1),
    (4.2, -2),
    (5.2, -12),
    (5.5, -10.5),
    (5.8, -11.5),
    (6.4, -12),
    (6.75, 18),
    (7.15, 12),
    (7.6, 17),
    (8.0, 18),
    (9.95, 360),
)
_verse_3 = Track(
    (34, -2.5),
    (34.95, -2.5),
    (35.25, 3),
    (35.4, 1.4),
    (35.55, 3),
    (42.03, 3),
    (42.15, -3),
    (42.3, -1.2),
    (42.45, -3),
    (42.6, -2.4),
    (42.72, -3),
    (44.6, -3),
    (45.5, 3),
    (45.62, 2.2),
    (45.75, 3),
    (48.7, 3),
    (48.76, 0),
    (48.95, -3),
    (49.25, -3),
    (49.31, 0),
)
_free = Track(
    (62.9, 0),
    (63.45, 0),
    (64.0, -8),
    (64.7, 6),
    (65.4, -5),
    (66.1, 4),
    (67, -3.5),
    (68, 3),
)


def lean_talk(b):
    """Verse 2: he bows, and the rod pushes the other one back. Faster and faster."""
    u = b - 20
    return 15 * math.sin(2 * math.pi * (0.55 * u + 0.06 * u * u)) * smooth(u * 2)


def tilt(b):
    if b < 10:
        return _tilt(b)
    if b < 18:
        size = Track((10, 1.5), (12, 3), (13.6, 6), (14.6, 4), (16.6, 3), (18, 2.4))(b)
        mid = Track((10, 0), (16.8, 0), (17.4, -2), (18, -1.6))(b)
        return mid + size * math.sin(math.pi * b) + wobble(b, 17.4, 0.8)
    if b < 26:
        calm = -1.6 * (1 - smooth(b - 18)) + 2.4 * math.sin(math.pi * b) * (
            1 - smooth((b - 18.5) / 1.5)
        )
        return calm - 1.3 * smooth((b - 20) * 2) - 4.2 * lean_talk(b) / 15
    if b < 34:
        size = Track((26, 0), (27, 3), (30, 3), (32.8, 2), (33.3, 0.4))(b)
        mid = Track(
            (26, tilt(25.999)), (27, -1), (32.8, -0.6), (33.3, -2.2), (34, -2.5)
        )
        return mid(b) + size * math.sin(math.pi * b)
    if b < 50:
        knock = sum(wobble(b, k, 0.25, 6, 8) for k in KNOCKS if b < 41.5)
        return min(_verse_3(b) - abs(knock), 3.1)
    if b < 62.9:
        return 0.0
    return _free(b)


# The duck knocks in the head: again, faster, faster.
KNOCKS = [
    36.3,
    36.6,
    37.3,
    37.6,
    38.2,
    38.5,
    38.8,
    39.05,
    39.3,
    39.5,
    39.7,
    39.85,
    40.0,
]


def dust_time(b):
    """The clock of the dust in the light. It stops with the breath."""
    a, z = HOLD
    if b <= a:
        return b
    if b <= z:
        return a
    return a + (b - z) + 6 * (1 - math.exp(-2.2 * (b - z)))


# --- acting -----------------------------------------------------------------

REST_N, REST_F = ("body", (0.92, -0.42, 0.55)), ("body", (0.92, 0.42, 0.55))
CHIN = ("body", (0.98, -0.5, 1.28))
BELLY_N, BELLY_F = ("body", (0.95, -0.3, 0.75)), ("body", (0.95, 0.3, 0.75))
UP_N, UP_F = ("body", (-0.95, -1.15, 1.95)), ("body", (1.3, 1.1, 2.1))
SIDE_N, SIDE_F = ("body", (0.2, -1.3, 0.35)), ("body", (0.2, 1.3, 0.35))
HEAD_N, HEAD_F = ("body", (-0.40, -0.72, 2.72)), ("body", (0.12, 0.72, 2.74))
OPEN = ("body", (1.35, -0.45, 1.05))
KNOB = 0.18  # the hand is above the peg


def on_peg(side, up=0.0):
    return (f"peg{side}", (0.0, 0.0, KNOB + up))


class Hand:
    """Keys are (bar, (space, point)). The two spaces are blended by build.py."""

    def __init__(self, *keys):
        self.at = [k[0] for k in keys]
        self.val = [k[1] for k in keys]
        assert self.at == sorted(self.at), self.at

    def __call__(self, b):
        i = bisect_right(self.at, b)
        if i == 0:
            return self.val[0], self.val[0], 0.0
        if i == len(self.at):
            return self.val[-1], self.val[-1], 0.0
        a, z = self.at[i - 1], self.at[i]
        return self.val[i - 1], self.val[i], smooth((b - a) / (z - a))


def think(c):
    """The same gesture in every chorus: hand to the chin."""
    return [(c + 4.0, REST_N), (c + 4.5, CHIN), (c + 5.8, CHIN)]


_near = Hand(
    (0, SIDE_N), (0.6, SIDE_N), (1.4, REST_N), (6.35, REST_N), (6.7, UP_N), (7.9, UP_N),
    (8.6, SIDE_N), (9.9, SIDE_N), (10, REST_N),
    *think(10), (16.4, on_peg(0, 0.7)), (16.85, on_peg(0, 0.0)), (17.0, on_peg(0, 0.0)),
    (17.15, on_peg(0, 0.5)), (17.3, on_peg(0, 0.0)), (17.55, on_peg(0, 0.0)), (18, REST_N),
    (27.8, REST_N), (28.4, BELLY_N), (29.8, BELLY_N),
    *think(26), (32.4, on_peg(1, 0.9)), (32.75, on_peg(1, 1.0)), (32.98, on_peg(1, 0.0)),
    (33.12, on_peg(1, 0.8)), (33.29, on_peg(1, 0.0)), (33.5, on_peg(1, 0.0)), (34, REST_N),
    (34.4, SIDE_N), (34.9, SIDE_N), (35.4, REST_N),
    (36.3, REST_N), (36.9, HEAD_N), (40.0, HEAD_N), (40.25, UP_N), (41.4, UP_N),
    (42.1, SIDE_N), (45.8, SIDE_N),
    *think(42), (48.3, SIDE_N), (49.4, SIDE_N), (50, REST_N),
    (57.9, BELLY_N), (58.1, UP_N), (58.7, UP_N), (59.6, REST_N),
    (60.4, REST_N), (61.0, on_peg(0, 0.5)), (61.7, on_peg(0, 0.5)),
    *think(58)[:2], (62.58, CHIN), (62.75, on_peg(0, -0.1)), (63.0, on_peg(0, -0.1)), (63.08, on_peg(0, -0.1)),
    (63.24, on_peg(1, -0.1)), (63.58, on_peg(1, -0.1)), (64.2, UP_N), (65.0, REST_N),
)  # fmt: skip
_far = Hand(
    (0, SIDE_F), (0.6, SIDE_F), (1.4, REST_F), (6.35, REST_F), (6.7, UP_F), (7.9, UP_F),
    (8.6, SIDE_F), (9.9, SIDE_F), (10, REST_F), (27.8, REST_F), (28.4, BELLY_F),
    (29.8, BELLY_F), (30.4, REST_F), (36.3, REST_F), (36.9, HEAD_F), (40.0, HEAD_F),
    (40.25, UP_F), (41.4, UP_F), (42.1, SIDE_F), (45.8, SIDE_F), (46.4, REST_F),
    (48.2, SIDE_F), (49.4, SIDE_F), (50, REST_F), (57.9, BELLY_F), (58.1, UP_F), (58.7, UP_F),
    (59.6, REST_F), (63.6, REST_F), (64.2, UP_F), (65.0, REST_F),
)  # fmt: skip

_x = Track(
    (0, HOME), (4.6, HOME), (5.3, HOME + 0.75), (6.4, HOME + 0.75), (6.75, HOME), (32, HOME),
    (32.5, -1.75), (33.4, -1.75), (33.9, HOME), (48.85, HOME), (49.05, -1.65), (49.4, -1.65),
    (49.9, HOME), (63.05, HOME), (63.24, -1.8), (64.4, -1.8), (66, -1.0),
)  # fmt: skip
_lean = Track(
    (0, 6), (0.6, 14), (1.3, 8), (2, 0), (2.6, -5), (3.6, -3), (5.0, 24), (6.35, 27), (6.7, -16),
    (7.9, -13), (8.6, 4), (10, 4), (10.4, 0), (12.4, -4), (13, 6), (13.5, -7), (14, 0),
    (14.5, 9), (15.8, 9), (16.5, 30), (17.0, 42), (17.15, 34), (17.35, 43), (18, 0),
    (28.4, 12), (29.8, 8), (30.5, 9), (31.8, 9), (32.6, 30), (32.85, 22), (33.0, 40), (33.12, 30),
    (33.3, 43), (33.9, 0), (34.5, 10), (34.9, 4), (35.3, -4), (36.2, 0), (40.1, 0), (40.3, -5),
    (41.45, -3), (41.6, 6), (42.05, -4), (42.3, 8), (43, -8), (44.5, -10), (45.5, 10), (46, 0),
    (46.5, 9), (47.8, 9), (48.4, -14), (48.75, 62), (48.85, 30), (49.1, -6), (49.3, 68),
    (49.42, 40), (49.9, 0), (50.6, -7), (57.9, -9), (58.08, 13), (59.4, 4), (60.4, 6), (61, 27),
    (61.8, 24), (62.4, 9), (62.55, 12), (62.75, 38), (63.05, 14), (63.24, 40), (63.55, 12),
    (64.2, -8), (65, 4), (66, 14), (66.6, 20), (67, 32), (67.2, 30.5), (68, 32),
)  # fmt: skip
_nod = Track(  # + looks down
    (0, 12), (1.4, 8), (2, 0), (3.2, 4), (3.7, 24), (3.9, 2), (4.7, 34), (6.35, 40), (6.7, -26),
    (7.9, -22), (8.6, 26), (9.98, 26), (10, 22), (10.4, 0), (12.4, 6), (13, -6), (13.5, 8),
    (14.5, 20), (15.8, 20), (16.6, 0), (18, 0), (28.4, 26), (29.8, 22), (30.5, 20), (31.8, 20),
    (32.6, 0), (34, 4), (34.5, 22), (35, 0), (36.2, 0), (40.1, 6), (40.3, -4), (41.45, -4),
    (41.6, 14), (42.1, -6), (44, 6), (46.5, 20), (47.8, 20), (48.4, -8), (48.75, 46), (49.1, -6),
    (49.3, 44), (49.9, 0), (50.6, -8), (57.9, -8), (58.1, -4), (58.8, 2), (59.4, 0), (61, 6), (62.4, 20),
    (62.9, 4), (64.2, -8), (65, 8), (66.4, 14), (67, 8), (68, 8),
)  # fmt: skip
_turn = Track(  # degrees to the camera
    (0, 25), (2, 42), (9.98, 42), (10, 42), (14, 40), (14.5, 28), (16, 28), (18.6, 42),
    (19.3, 42), (19.7, 8), (25.9, 12), (26, 30), (30, 30), (30.5, 28), (32, 28), (34, 34),
    (34.5, 60), (35, 20), (36, 40), (40, 45), (41.5, 35), (42.1, 8), (45.5, 12), (46.5, 28),
    (48.2, 28), (49.9, 40), (52, 30), (55, 22), (57.9, 30), (59, 20), (60, 38), (62.4, 28),
    (63.5, 30), (64.6, 18), (66, 24), (68, 42),
)  # fmt: skip
_open = Track(  # eyelids
    (0, 0.8), (2, 0.8), (2.6, 0.35), (3.4, 0.0), (3.72, 0.0), (3.78, 1.0), (4.0, 0.7), (4.6, 0.0),
    (10.25, 0.0), (10.4, 1.0), (11.2, 0.75), (14.5, 0.7), (17.6, 0.8), (17.9, 0.0), (19.3, 0.0),
    (19.6, 1.0), (28, 0.8), (31.8, 0.7), (33.0, 0.9), (33.8, 0.0), (34.3, 0.0), (34.45, 0.8),
    (36.25, 0.4), (36.35, 1.0), (40, 1.0), (45.8, 1.0), (46.5, 0.7), (48.6, 0.7), (48.7, 0.0),
    (48.9, 0.5), (49.2, 0.5), (49.25, 0.0), (49.8, 0.0), (52.5, 0.0), (52.9, 0.7), (56, 0.8),
    (57.2, 1.0), (57.9, 1.0), (58.05, 0.1), (58.9, 0.2), (59.3, 0.9), (62.4, 0.8), (65, 0.8),
    (66.3, 0.3), (66.7, 0.0),
)  # fmt: skip
_look = Track(  # (to the camera, up), degrees
    (0, (0, -25)), (2, (0, 0)), (10.4, (0, 0)), (12.3, (-10, -20)), (14, (0, 0)), (14.6, (-8, -30)),
    (16, (-5, -20)), (18, (0, 0)), (30, (0, 0)), (30.6, (-8, -30)), (33.5, (0, -20)), (34, (0, 0)),
    (36.3, (0, 0)), (36.6, (0, 32)), (40.4, (0, 34)), (41.5, (0, 30)), (42, (-16, -8)),
    (46, (-16, -12)), (46.6, (-8, -30)), (48, (-5, -20)), (50, (0, 0)), (52.9, (-14, -12)),
    (58, (-14, -12)), (59.4, (-12, -10)), (60.2, (-5, -28)), (61.7, (-5, -28)), (62.05, (-8, -30)),
    (62.2, (-8, -30)), (62.35, (14, -26)), (62.6, (14, -26)), (62.8, (0, -20)),
    (64.4, (-14, -14)), (68, (-14, -18)),
)  # fmt: skip
_brow = Track(  # -1 angry, 0 calm, 1 surprised
    (0, -0.3), (2, 0), (6.4, 0), (6.6, -1), (8, -0.8), (8.6, 0), (10.3, 0), (10.4, 1), (12, 0.3),
    (13, -0.6), (14.5, 0.5), (16, 0.4), (16.8, -1), (17.5, -0.8), (18, 0.2), (19.5, 0.2),
    (19.65, 1), (20.4, 0.6), (21, -0.8), (26, -1), (27, 0), (28.4, -0.7), (30.5, 0.5), (32, 0),
    (32.8, -1), (33.4, -1), (34, 0.2), (36.2, 0), (36.35, 1), (38, 0.6), (39, 1), (42, 1),
    (45.8, 1), (46.5, 0.5), (48, -0.6), (48.6, -1), (49.5, -1), (50.2, 0), (52.8, 0), (53, 0.5),
    (56, 0.3), (57.8, 1), (58.1, -0.4), (59.4, 0.8), (60.5, -0.3), (62.0, 0.3), (62.5, 0.8),
    (63.5, 0.3), (65, 0.5), (68, 0.2),
)  # fmt: skip
_mouth = Track(  # how wide the mouth is open
    (6.35, 0), (6.45, 0.15), (6.6, 1), (7.8, 0.9), (8.1, 0.1), (8.3, 0), (19.55, 0), (19.65, 0.3),
    (20, 0), (40.15, 0), (40.3, 0.35), (41.45, 0.3), (41.6, 0.6), (42.6, 0.4), (43.2, 0.1),
    (43.5, 0), (57.95, 0), (58.05, 0.75), (58.9, 0.5), (59.4, 0),
)  # fmt: skip
_smile = Track(
    (0, 0), (17.4, 0), (17.8, 1), (18.8, 1), (19.5, 0), (33.5, 0), (33.9, 1), (34.4, 0.6),
    (36.2, 0), (49.6, 0), (49.9, 1), (52.4, 1), (53, 0), (62.4, 0), (62.6, 0.6), (64.6, 0.6),
    (65.2, 1), (68, 1),
)  # fmt: skip
_puff = Track((50, 0), (50.6, 0.55), (55.5, 0.6), (57.9, 1.25), (58.08, 0))
_shake = Track((55.9, 0), (57.9, 1), (58.05, 0))
_lid = Track(
    (40.15, 0), (40.3, 1.12), (40.4, 0.95), (40.55, 1), (41.7, 1), (41.95, 0), (68, 0)
)


def talk(b, lean):
    """The one who bows forward is the one who speaks."""
    if not 20.2 < b < 26 or lean < 1:
        return 0
    return min(1, lean / 8) * (0.35 + 0.35 * math.sin(2 * math.pi * 4 * b))


def pose(b):
    """Everything about the main figure at one moment."""
    talking = 20 <= b < 26
    lean = lean_talk(b) if talking else _lean(b)
    after = _lean(b)
    if 26 <= b < 28:
        lean = lerp(lean_talk(25.999), after, smooth((b - 26) / 1.2))
    p = {
        "x": _x(b), "lean": lean, "nod": _nod(b), "turn": _turn(b), "open": _open(b),
        "look": _look(b), "brow": _brow(b), "mouth": max(_mouth(b), talk(b, lean)),
        "smile": _smile(b), "puff": _puff(b), "lid": _lid(b),
        "hand_near": _near(b), "hand_far": _far(b), "breath": breathing(b),
    }  # fmt: skip
    if talking and lean > 0:
        up = smooth(lean / 12)
        wave = 0.25 * math.sin(2 * math.pi * 2 * b)
        p["hand_near"] = (REST_N, ("body", (1.3, -0.7, 1.5 + wave)), up)
        p["hand_far"] = (REST_F, ("body", (1.3, 0.7, 1.5 - wave)), up)
    if HOLD[0] <= b < HOLD[1]:
        p["breath"] = 1.6
    s = _shake(b)
    if s:
        p["turn"] += 2.5 * s * math.sin(2 * math.pi * 26 * b)
        p["lean"] += 1.2 * s * math.sin(2 * math.pi * 31 * b)
    for k in KNOCKS:
        p["nod"] += wobble(b, k, 3, 5, 9)
        p["lid"] += abs(wobble(b, k, 0.14 if k > 38 else 0.05, 4, 9))
    return p


def copy_pose(b):
    """The other one does what the rod tells him to."""
    lean = -pose(b)["lean"] if 18 <= b < 34.9 else 0
    if b >= 28:  # the rod is loose enough for small bows
        lean *= 0.6
    p = {
        "x": 2.5, "lean": lean, "nod": 4, "turn": Track((26, -14), (27, -34), (30, -34), (30.6, -12))(b),
        "open": Track((19, 0.0), (19.6, 0.9), (33, 0.9), (34.9, 0.8), (35, 1.0))(b),
        "look": (0, Track((30, 0), (30.6, -20), (34.6, 0))(b)), "brow": -0.7 if b < 26 else 0.3,
        "mouth": talk(b, lean), "smile": 0, "puff": 0, "lid": 0, "breath": breathing(b),
        "hand_near": (REST_N, REST_N, 0), "hand_far": (REST_F, REST_F, 0),
    }  # fmt: skip
    if 20 <= b < 26 and lean > 0:
        up = smooth(lean / 12)
        p["hand_near"] = (REST_N, ("body", (1.3, -0.7, 1.6)), up)
        p["hand_far"] = (REST_F, ("body", (1.3, 0.7, 1.3)), up)
    if b >= 34.9:
        p["mouth"], p["brow"] = 0.4, 1
        p["hand_near"], p["hand_far"] = (REST_N, UP_N, 1), (REST_F, UP_F, 1)
    return p


_duck_x = Track(
    (42.05, 2.3), (44.4, 2.3), (45.4, 1.5), (49.05, 1.5), (49.2, 2.55), (49.45, 2.55), (50.2, 1.9), (58, 1.9), (58.25, 2.5), (64.4, 2.5), (66.2, 0.72),
    (67.1, 0.72), (67.4, 0.65),
)  # fmt: skip


def duck(b):
    return {
        "x": _duck_x(b),
        "open": Track(
            (41, 1), (44, 1), (52, 1), (59, 1), (66.6, 1), (67.3, 0),
        )(b) * (0.0 if any(abs(b - k) < 0.035 for k in (43.3, 46.9, 53.8, 55.4, 60.8, 64.2)) else 1),
        "nod": Track(
            (42, 0), (47, 0), (47.3, 14), (48, 14), (48.3, 0), (53, 0), (53.6, -10), (57.9, -10),
            (58.1, 18), (59.2, 0), (62, 0), (62.3, -8), (64, 0), (66.6, 0), (67.3, 8),
        )(b),
        "turn": Track(
            (42, 0), (42.6, 50), (43.8, 50), (44.2, 0), (46.2, 25), (48, 25), (48.5, 10), (52, 10),
            (60, 20), (62, 5), (68, 12),
        )(b),
        "beak": Track((43.2, 0), (43.3, 1), (43.45, 0), (59.5, 0), (59.6, 1), (59.8, 0))(b),
    }  # fmt: skip


# --- camera and light -------------------------------------------------------


@dataclass(frozen=True)
class Shot:
    start: float
    end: float
    pos: tuple
    at: tuple
    pos2: tuple | None = None
    at2: tuple | None = None
    orbit: tuple | None = None  # degrees around `at`, instead of pos2
    bound: float = 0.0  # 1: the camera sits on the rocker
    settle: float = 0.0  # stay for a while, then move


THINK = ((2.6, -12, 3.6), (-1.5, 0, 2.95))
SHOTS = [
    Shot(0, 2, (0.6, -8.5, 1.0), (-0.2, 0, 0.6), (0.2, -13, 3.2), (-1.9, 0, 2.8)),
    Shot(2, 4, (0.4, -12, 3.6), (-2.0, 0, 3.05), (0.3, -11.3, 3.6), (-2.1, 0, 3.15)),
    Shot(4, 6, (0, -17, 3.0), (-0.4, 0, 2.3)),
    Shot(6, 6.5, (0.6, -12.5, 3.2), (0, 0, 2.6)),
    Shot(6.5, 8, (1.3, -10.5, 3.2), (-2.4, 0, 2.9), (1.0, -9.2, 3.1), (-2.8, 0, 3.0)),
    Shot(8, 10, (0, -20, 4.4), (0, 0, 4.1), (0, -23, 4.6), (0, 0, 4.1)),
    Shot(10, 12, (0.4, -12, 3.6), (-2.0, 0, 3.05), (0.3, -11.6, 3.6), (-2.0, 0, 3.1)),
    Shot(12, 14, (0, -17, 2.8), (-0.4, 0, 2.3)),
    Shot(14, 16, *THINK),
    Shot(16, 18, (0.4, -15.5, 2.8), (-1.0, 0, 2.5)),
    Shot(
        18,
        20,
        (-1.6, -12, 3.5),
        (-2.5, 0, 3.0),
        (0, -17.5, 3.2),
        (0, 0, 2.4),
        settle=0.35,
    ),
    Shot(20, 24, (0, -17.5, 3.2), (0, 0, 2.5), (0, -16, 3.0), (0, 0, 2.6)),
    Shot(
        24, 26, (4.2, -9.5, 0.75), (2.4, 0, 1.25), (-0.6, -9.5, 0.75), (-2.0, 0, 1.25)
    ),
    Shot(26, 30, (0, -17.5, 3.2), (0, 0, 2.45)),
    Shot(30, 32, *THINK),
    Shot(32, 34, (0.5, -15.5, 2.9), (-0.5, 0, 2.5)),
    Shot(34, 36, (0.8, -19, 3.1), (0.8, 0, 2.6), (0.9, -19.5, 3.1), (1.0, 0, 2.6)),
    Shot(36, 38, (0.9, -10.5, 3.9), (-2.4, 0, 3.4), (0.6, -9.8, 4.0), (-2.4, 0, 3.5)),
    Shot(38, 40, (0.4, -8.5, 6.0), (-2.5, 0, 3.9), (0.2, -7.6, 6.2), (-2.5, 0, 4.0)),
    Shot(
        40,
        42,
        (0.2, -7.6, 6.6),
        (-2.5, 0, 3.9),
        (0, -16.5, 4.2),
        (-0.1, 0, 2.7),
        settle=0.5,
    ),
    Shot(42, 44, (0, -17.5, 2.6), (0, 0, 2.4)),
    Shot(44, 46, (0, -16.5, 3.2), (-0.1, 0, 2.45)),
    Shot(46, 48, *THINK),
    Shot(48, 50, (0.6, -16, 3.1), (-0.3, 0, 2.45)),
    Shot(50, 58, (-0.8, -15, 3.2), (-0.8, 0, 2.6), orbit=(-52, 52)),
    Shot(58, 60, (0.3, -16.5, 3.1), (0, 0, 2.5), (0.3, -15.5, 3.1), (0, 0, 2.55)),
    Shot(60, 62, (0.4, -14.5, 3.1), (-0.8, 0, 2.7)),
    Shot(62, 64, *THINK, (0.2, -16.5, 3.1), (-0.2, 0, 2.5), settle=0.35),
    Shot(64, 68, (0, -17, 3.2), (-0.1, 0, 2.5), (0, -19, 3.8), (0, 0, 2.6), bound=1.0),
]


def shot_at(b):
    return next((s for s in SHOTS if s.start <= b < s.end), SHOTS[-1])


# 0 day, 1 night. The room gets dark when he falls asleep; the cut at 10 wakes him up.
night = Track((4.6, 0), (6.2, 1), (9.99, 1), (10, 0), (64, 0), (67, 0.35), (68, 0.6))
fade = Track((0, 0), (0.35, 1), (67.35, 1), (67.95, 0))
