"""The house: the body. Old, heavy and patient. Its units: the body is 5 wide, its underside is y = 0."""

import math
from itertools import pairwise

from papier import BLACK, BLUE, NIGHT, PAPER, RED, SUN, WHITE, bend, rad
from postac import cup, kettle

FLOOR = 2.06
SOLE = 2.05  # height of the underside when the house stands
STAND = {
    "x": 0.0,  # place in the world
    "y": 0.0,  # change of the height
    "tilt": 1.5,
    "lids": (0.55, 0.5),  # 0 = open, 1 = shut
    "look": (0.0, -0.5),
    "feet": ((-1.15, 0.0), (1.0, 0.0)),  # places of the soles, measured from the body
    "sit": 0.0,
    "hand": None,  # place of the hand, measured from the body
    "bolt": 20.0,  # rotation of the bolt in the knee
    "heart": 1.0,
    "boil": 0.0,  # heat of the kettle, 0..1
    "kettle": 1,  # 1 = on the stove
    "pour": 0.0,  # 1 = the house holds the kettle over his cup
    "steam": 0.0,  # 1 = it reaches his nose
    "patch": 0,  # 1 = his cloth is on the heart
    "cup": 1,  # 1 = on the stove, 2 = next to the heart
}
ROOM = {
    "crack": 0.45,
    "frame": (1.0, 2.36, 12.0),  # x, y, rotation
    "plant_l": (-0.3, 0.0),  # x, rotation
    "plant_r": (0.75, -82.0),
    "stripes": -2.0,  # the wallpaper goes from the left wall to this x
    "blinds": 0.8,  # 1 = open
    "cage": 0.0,  # 1 = it hangs from the ceiling
    "bars": 0.0,
}
DIM = "#A79C86"  # the paper of a room without light
FAR = "#C9B998"


def leg(p, hip, sole, front):
    ankle = (sole[0], sole[1] + 0.5)
    knee = bend(hip, ankle, 0.86, 0.86, 1)
    for a, b, w in ((hip, knee, 0.34), (knee, ankle, 0.29)):
        d = math.dist(a, b) or 1
        nx, ny = -(b[1] - a[1]) / d * w, (b[0] - a[0]) / d * w
        p.cut(
            [
                (a[0] + nx, a[1] + ny),
                (b[0] + nx * 0.9, b[1] + ny * 0.9),
                (b[0] - nx * 0.9, b[1] - ny * 0.9),
                (a[0] - nx, a[1] - ny),
            ],
            WHITE,
            1,
        )
        for m, wide in ((1.05, 0.05), (-1.0, 0.035)):
            p.brush(
                [
                    (a[0] + nx * m, a[1] + ny * m),
                    (b[0] + nx * m * 0.95, b[1] + ny * m * 0.95),
                ],
                wide,
                BLACK,
                0.15,
            )
    p.spot(*knee, 0.3, WHITE)
    x, y = knee
    p.brush(
        [(x - 0.15, y + 0.06), (x + 0.02, y - 0.02), (x + 0.17, y + 0.06)], 0.035, BLACK
    )
    x, y = sole
    p.cut(
        [
            (x - 0.4, y + 0.72),
            (x + 0.36, y + 0.75),
            (x + 0.42, y + 0.43),
            (x + 1.0, y + 0.3),
            (x + 1.02, y),
            (x - 0.42, y),
        ],
        BLACK,
    )
    for d in (0.0, 0.15):
        p.brush(
            [(x + 0.05 + d * 0.4, y + 0.6 - d), (x + 0.38 + d * 0.4, y + 0.53 - d)],
            0.04,
            WHITE,
            0.1,
        )
    return knee


def arm(p, shoulder, wrist):
    """Black under white: the arm must also be clear in front of the white wall."""
    elbow = bend(shoulder, wrist, 1.3, 1.3, 1)
    x, y = wrist
    palm = [(-0.2, 0.12), (0.2, 0.12), (0.24, -0.14), (-0.22, -0.14)]
    fingers = [x - 0.17 + i * 0.125 for i in range(4)]
    for color, more in ((BLACK, 0.035), (WHITE, 0.0)):
        p.brush([shoulder, elbow, wrist], 0.3 + 2 * more, color, 0)
        p.cut(
            [(x + a * (1 + 4 * more), y + b + (more if b > 0 else 0)) for a, b in palm],
            color,
        )
        for fx in fingers:
            p.brush(
                [(fx, y - 0.08), (fx + 0.02, y - 0.32 - more)],
                0.1 + 1.4 * more,
                color,
                0,
                4,
            )
    for fx in fingers[1:]:
        p.brush([(fx - 0.062, y - 0.12), (fx - 0.045, y - 0.3)], 0.02, BLACK, 0, 4)


def bolt(p, knee, turn):
    """The knee is a part of a machine: this is what the tenant thinks."""
    with p.at(*knee, turn, seed="bolt"):
        p.cut(
            [
                (0.17 * math.cos(rad(a)), 0.17 * math.sin(rad(a)))
                for a in range(0, 360, 60)
            ],
            BLUE,
            1,
            0.006,
        )
        p.brush([(-0.1, 0), (0.1, 0)], 0.045, BLACK, 0, 3)


def rays(p, knee, near, far, color, angles):
    """Short lines around the knee: a squeak, a shine or a pain."""
    with p.at(*knee):
        for a in angles:
            c, s = math.cos(rad(a)), math.sin(rad(a))
            p.brush([(c * near, s * near), (c * far, s * far)], 0.06, color, 0, 4)


def wrench(p, knee, turn, size):
    with p.at(*knee, turn, seed="wrench"):
        p.brush([(0.2, 0), (size + 0.1, 0)], 0.1, BLACK, 0)
        p.cut(
            [
                (0.28, 0.12),
                (0.12, 0.27),
                (-0.08, 0.27),
                (0.03, 0.16),
                (0.12, 0),
                (0.03, -0.16),
                (-0.08, -0.27),
                (0.12, -0.27),
                (0.28, -0.12),
            ],
            BLACK,
            1,
            0.006,
        )


def levers(p, t):
    """The control box of the tenant."""
    p.box(-0.1, FLOOR - 0.02, 0.62, FLOOR + 0.3, BLACK)
    for i, x in enumerate((0.08, 0.42)):
        a = 0.1 * math.sin(t * 4 * math.pi + i * math.pi) if t < 13.4 else 0.05
        p.brush([(x, FLOOR + 0.28), (x + a, FLOOR + 0.62)], 0.04, BLACK, 0)
        p.spot(x + a, FLOOR + 0.64, 0.06, BLUE, n=8)


MIST = "#B7C3C2"
PALE = ("#EDB51F", "#EBC566", "#ECD6A2", WHITE)  # a bird that loses its colour


def bird(p, x, y, size, fade, face, flap, song, t):
    """Happiness. `fade` 1: no colour, only the stripes of a zebra. `flap` None: it sits."""
    color = PALE[round(fade * 3)]
    with p.at(x, y, 0, size, face < 0, seed=f"bird{int(t * 24) % 3}"):
        sad = 0.1 * fade
        if flap is None:
            for lx in (-0.03, 0.05):
                p.brush([(lx, 0.1), (lx + 0.01, 0.0)], 0.022, BLACK, 0, 3)
        p.cut(
            [(-0.2, 0.2), (-0.5, 0.2 - sad), (-0.47, 0.09 - sad), (-0.15, 0.1)],
            color,
            1,
        )
        p.cut(
            [
                (-0.24, 0.16),
                (-0.06, 0.32),
                (0.15, 0.3),
                (0.23, 0.18),
                (0.1, 0.06),
                (-0.1, 0.05),
            ],
            color,
            2,
            0.008,
        )
        # A black edge: it is seen on the yellow window and on the pale wall.
        edge = [
            (-0.24, 0.16),
            (-0.06, 0.32),
            (0.15, 0.3),
            (0.23, 0.18),
            (0.1, 0.06),
            (-0.1, 0.05),
        ]
        p.brush([*edge, edge[0]], 0.022, BLACK, 0)
        p.brush(
            [(-0.24, 0.19), (-0.5, 0.2 - sad), (-0.47, 0.09 - sad), (-0.15, 0.09)],
            0.022,
            BLACK,
            0,
        )
        for i in range(round(fade * 4) if fade > 0.3 else 0):
            sx = 0.1 - i * 0.09
            p.brush([(sx, 0.07), (sx + 0.03, 0.18), (sx, 0.3)], 0.045, BLACK, 0, 4)
        hx, hy = 0.2, 0.37 - 1.3 * sad
        p.spot(hx, hy, 0.148, BLACK)
        p.spot(hx, hy, 0.13, color)
        o = 0.05 if song else 0.0
        p.cut(
            [(hx + 0.1, hy + 0.05), (hx + 0.27, hy + 0.01 + o), (hx + 0.1, hy)],
            BLACK,
            1,
            0.004,
        )
        p.cut(
            [(hx + 0.1, hy + 0.01), (hx + 0.24, hy - 0.02 - o), (hx + 0.1, hy - 0.05)],
            BLACK,
            1,
            0.004,
        )
        if fade > 0.6:
            p.brush([(hx + 0.01, hy + 0.03), (hx + 0.07, hy + 0.03)], 0.02, BLACK, 0, 3)
        else:
            p.spot(hx + 0.04, hy + 0.03, 0.026, BLACK, n=7)
        if flap is None:
            p.brush([(0.08, 0.24), (-0.05, 0.14), (-0.24, 0.13)], 0.035, BLACK, 0.2, 5)
        else:
            tip = 0.62 if flap else -0.2
            p.cut(
                [(0.1, 0.24), (-0.12, 0.22), (-0.3, tip), (-0.1, tip * 0.95)], color, 1
            )
            p.brush([(0.1, 0.24), (-0.1, tip * 0.95)], 0.03, BLACK, 0.2, 4)


CAGE = (-0.8, 2.74)  # the middle of its bottom
CAGE_W, CAGE_H = 0.27, 0.42


def cage(p, amount, bars, door=False):
    """`bars` 0: an open ring with a perch. Each new bar makes the check closer."""
    x, y = CAGE
    top = 3.46
    with p.at(x, top, 0, max(0.02, amount), seed="cage"):
        b = y - top
        roof = b + CAGE_H
        p.brush([(0, 0), (0, roof + 0.14)], 0.025, BLACK, 0, 3)
        p.box(-CAGE_W - 0.03, b - 0.05, CAGE_W + 0.03, b, BLACK, 0.006)
        p.brush(
            [
                (-CAGE_W, roof),
                (-CAGE_W * 0.6, roof + 0.11),
                (0, roof + 0.15),
                (CAGE_W * 0.6, roof + 0.11),
                (CAGE_W, roof),
            ],
            0.035,
            BLACK,
            0,
        )
        n = int(bars)
        uprights = 2 if n == 0 else 4 + n
        for i in range(uprights):
            u = i / (uprights - 1) * 2 - 1
            high = roof + 0.14 * math.sqrt(max(0.0, 1 - u * u))
            p.brush([(u * CAGE_W, b), (u * CAGE_W, high)], 0.022, BLACK, 0, 3)
        rows = (n + 1) // 2
        for i in range(rows):
            h = b + CAGE_H * (i + 1) / (rows + 1)
            p.brush([(-CAGE_W, h), (CAGE_W, h)], 0.022, BLACK, 0, 3)

        if door:  # it is open on the side that he does not see
            x0, x1 = -CAGE_W - 0.24, -CAGE_W
            p.brush(
                [(x1, b + 0.04), (x0, b), (x0, b + 0.32), (x1, b + 0.34)],
                0.026,
                BLUE,
                0,
                3,
            )
            for v in (0.33, 0.66):
                p.brush(
                    [(x1, b + 0.04 + 0.3 * v), (x0, b + 0.32 * v)], 0.02, BLUE, 0, 3
                )
                p.brush(
                    [(x0 + 0.24 * v, b + 0.02), (x0 + 0.24 * v, b + 0.33)],
                    0.02,
                    BLUE,
                    0,
                    3,
                )


def feather(p, x, y, turn):
    """All that is left of the bird."""
    with p.at(x, y, turn, seed="feather"):
        p.cut(
            [(-0.13, 0), (-0.03, 0.055), (0.13, 0.05), (0.17, 0.0), (0.03, -0.045)],
            BLACK,
            1,
            0.003,
        )
        p.cut(
            [(-0.11, 0), (-0.02, 0.04), (0.12, 0.036), (0.15, 0.0), (0.03, -0.03)],
            SUN,
            1,
            0.003,
        )
        p.brush([(-0.21, -0.012), (0.12, 0.01)], 0.014, BLACK, 0, 3)
        for v in (0.0, 0.05):
            p.brush([(v, 0.0), (v + 0.03, 0.035)], 0.01, BLACK, 0, 2)


def steam(p, amount, t):
    """The smell of tea goes from the kettle through the hatch to his nose."""
    way = [
        (0.93, 1.33),
        (0.74, 1.46),
        (0.6, 1.6),
        (0.52, 1.78),
        (0.46, 1.98),
        (0.52, 2.2),
        (0.47, 2.42),
        (0.33, 2.55),
        (0.24, 2.5),
    ]
    with p.at(seed="steam"):
        n = 9
        for i in range(n):  # separate puffs, they become thinner on their way
            u = (i + (t * 2.5) % 1) / n
            if u > amount:
                continue
            k = u * (len(way) - 1)
            a, b = way[int(k)], way[min(int(k) + 1, len(way) - 1)]
            x = a[0] + (b[0] - a[0]) * (k % 1) + 0.035 * math.sin(t * 9 + i * 2)
            y = a[1] + (b[1] - a[1]) * (k % 1)
            r = 0.075 * min(1.0, 0.45 + u * 3) * (1.0 if u < 0.6 else 1.6 - u)
            for dx, dy, q in ((-0.95, 0.0, 0.65), (0.9, -0.05, 0.6), (0.0, 0.3, 1.0)):
                p.spot(x + dx * r, y + dy * r, r * q + 0.012, MIST)
            for dx, dy, q in ((-0.95, 0.0, 0.65), (0.9, -0.05, 0.6), (0.0, 0.3, 1.0)):
                p.spot(x + dx * r, y + dy * r, r * q - 0.008, WHITE)


def rope_ladder(p, x, top, low):
    """His way to the knee."""
    with p.at(seed="ladder"):
        for d in (0.0, 0.26):
            p.brush([(x + d, top), (x + d + 0.02, low)], 0.03, BLACK, 0)
        for i in range(round((top - low) / 0.22)):
            y = top - 0.12 - i * 0.22
            p.brush([(x - 0.01, y), (x + 0.28, y + 0.01)], 0.03, BLACK, 0, 3)


def eyes(p, lids, look, roof):
    for (x, y, r), lid in zip(
        ((-0.82, 4.68, 0.46), (0.72, 4.72, 0.5)), lids, strict=True
    ):
        p.spot(x, y, r, WHITE, n=15)
        if lid < 0.97:
            p.spot(x + look[0] * 0.2, y + look[1] * 0.2, 0.15, BLACK)
        edge = 1 - 2 * lid  # height of the eyelid, from 1 (open) to -1 (shut)
        a0 = math.degrees(math.asin(max(-1, min(1, edge))))
        n = 11
        arc = [a0 + (180 - 2 * a0) * i / n for i in range(n + 1)]
        q = r * 1.07
        if lid > 0.04:
            p.cut(
                [(x + q * math.cos(rad(a)), y + q * math.sin(rad(a))) for a in arc],
                BLUE,
                1,
                0.012,
            )
        w = max(0.25, math.cos(rad(a0))) * q
        yy = y + edge * q
        p.brush(
            [(x - w, yy + 0.02), (x, yy - 0.05), (x + w, yy + 0.02)],
            0.055,
            BLACK if lid > 0.1 else roof,
            0.1,
        )
        for d in (0.1, 0.22):
            p.brush(
                [
                    (x - r * 0.7, y - r - d * 0.6),
                    (x, y - r - d - 0.06),
                    (x + r * 0.7, y - r - d * 0.6),
                ],
                0.04,
                WHITE,
                0.3,
            )


def patch(p, x, y, a):
    with p.at(x, y, a):
        p.cut([(-0.17, -0.2), (0.16, -0.18), (0.18, 0.2), (-0.15, 0.18)], BLUE, 1, 0.02)
        for sy in (-0.12, 0.02, 0.14):
            p.brush([(-0.23, sy), (-0.1, sy)], 0.022, BLACK, 0)
            p.brush([(0.1, sy), (0.23, sy)], 0.022, BLACK, 0)


def heart(p, size, sewn=False):
    p.brush([(-1.25, 1.35), (-1.35, 1.72)], 0.14, BLUE, 0)
    p.brush([(-0.85, 1.35), (-0.62, 1.58), (-0.16, 1.55)], 0.12, BLUE, 0)
    with p.at(-1.1, 1.0, 0, size):
        pts = []
        for i in range(20):
            t = rad(i * 18 + 9)
            y = (
                13 * math.cos(t)
                - 5 * math.cos(2 * t)
                - 2 * math.cos(3 * t)
                - math.cos(4 * t)
            )
            pts.append((0.04 * 16 * math.sin(t) ** 3, 0.037 * y))
        p.cut(pts, RED, 1, 0.012)
        for i in range(4):
            p.brush(
                [
                    (-0.2 + i * 0.09, -0.02 - i * 0.05),
                    (-0.14 + i * 0.09, 0.1 - i * 0.05),
                ],
                0.025,
                WHITE,
                0,
            )
        if sewn:  # his cloth, sewn with the thread of the sweater
            p.cut(
                [(-0.29, -0.31), (0.25, -0.35), (0.28, 0.17), (-0.26, 0.2)],
                WHITE,
                1,
                0.008,
            )
            for i in range(3):
                u = -0.16 + i * 0.16
                p.brush([(u, -0.32), (u + 0.02, 0.18)], 0.03, BLUE, 0, 4)
                p.brush([(-0.27, u - 0.08), (0.26, u - 0.1)], 0.03, BLUE, 0, 4)
            for i in range(4):
                u = -0.21 + i * 0.135
                for y0 in (-0.33, 0.18):
                    p.brush([(u, y0 - 0.05), (u + 0.02, y0 + 0.05)], 0.022, BLACK, 0, 2)
                for x0 in (-0.27, 0.26):
                    p.brush(
                        [(x0 - 0.05, u - 0.07), (x0 + 0.05, u - 0.06)],
                        0.022,
                        BLACK,
                        0,
                        2,
                    )


def plant(p, x, turn, name):
    with p.at(x, FLOOR, turn, seed=name):
        for a in (-40, -14, 14, 40):
            tip = (0.42 * math.sin(rad(a)), 0.18 + 0.42 * math.cos(rad(a)))
            mid = (0.25 * math.sin(rad(a * 0.6)), 0.18 + 0.24 * math.cos(rad(a * 0.6)))
            p.brush([(0, 0.15), mid, tip], 0.05, BLACK, 0.25)
        p.cut([(-0.09, 0), (0.09, 0), (0.12, 0.21), (-0.12, 0.21)], BLUE, 1)


CRACK = [
    (-0.3, 2.86),
    (-0.18, 2.9),
    (-0.14, 3.0),
    (0.02, 2.98),
    (0.1, 3.08),
    (0.24, 3.06),
    (0.36, 3.2),
    (0.52, 3.18),
    (0.62, 3.3),
    (0.8, 3.27),
    (0.9, 3.4),
    (1.08, 3.46),
]
TWIGS = [(3, (0.08, 2.86)), (5, (0.3, 2.94)), (7, (0.62, 3.06)), (9, (0.86, 3.12))]


def crack(p, amount):
    n = amount * (len(CRACK) - 1)
    pts = CRACK[: int(n) + 1]
    if n % 1 and int(n) + 1 < len(CRACK):
        (ax, ay), (bx, by) = CRACK[int(n)], CRACK[int(n) + 1]
        pts = [*pts, (ax + (bx - ax) * (n % 1), ay + (by - ay) * (n % 1))]
    for a, b in pairwise(pts):
        p.brush([a, b], 0.03, BLACK, 0, 3)
    for i, end in TWIGS:
        if i <= n:
            p.brush([CRACK[i], end], 0.02, BLACK, 0.2, 4)


def room(p, r):
    """The tenant's room without the tenant."""
    for i in range(17):  # wallpaper
        x = -1.84 + i * 0.23
        if x < r["stripes"]:
            p.brush([(x, 3.42), (x + 0.01, 2.08)], 0.07, WHITE, 0.12)
    # The door.
    p.box(-1.8, 2.04, -1.16, 3.16, BLACK)
    p.box(-1.73, 2.05, -1.23, 3.09, NIGHT)
    p.spot(-1.3, 2.56, 0.03, WHITE, n=7)
    # The window with blinds.
    p.box(1.16, 2.3, 1.8, 3.16, BLACK)
    p.box(1.22, 2.36, 1.74, 3.1, SUN if r["blinds"] > 0.03 else NIGHT)
    for i in range(7):
        y = 2.36 + i * 0.106
        p.box(1.21, y, 1.75, y + 0.106 - 0.09 * r["blinds"], WHITE, 0.005)
    # The frame.
    x, y, turn = r["frame"]
    with p.at(x, y, turn):
        for a, b in (
            ((-0.46, -0.3), (0.46, -0.3)),
            ((0.46, -0.3), (0.46, 0.3)),
            ((0.46, 0.3), (-0.46, 0.3)),
            ((-0.46, 0.3), (-0.46, -0.3)),
        ):
            p.brush([a, b], 0.09, BLACK, 0, 6)
        for a in (-0.46, 0.46):
            for b in (-0.3, 0.3):
                p.spot(a, b, 0.07, BLUE, n=8)
    crack(p, r["crack"])
    plant(p, *r["plant_l"], "left")
    plant(p, *r["plant_r"], "right")


def body(p, h, t, paint_room, night):
    """The house without legs. `paint_room` draws the room and the people in it."""
    roof = BLACK
    walls = [
        (-2.35, 0.05),
        (0, -0.12),
        (2.4, 0.1),
        (2.62, 1.8),
        (2.4, 3.9),
        (0, 4.05),
        (-2.3, 3.85),
        (-2.6, 1.9),
    ]
    p.cut(walls, BLUE, 3, shift=(-0.14, -0.1))
    p.cut(walls, WHITE, 3, 0.02)
    p.cut([(1.15, 4.6), (1.75, 4.5), (1.95, 6.15), (1.3, 6.2)], BLUE, 1, 0.03)
    p.brush([(1.2, 6.2), (2.05, 6.12)], 0.16, BLACK, 0.15)
    p.cut(
        [
            (-3.05, 3.65),
            (-1.6, 3.82),
            (0, 3.72),
            (1.6, 3.85),
            (3.1, 3.6),
            (2.1, 4.75),
            (0.9, 5.85),
            (0.15, 6.0),
            (-0.5, 5.55),
            (-1.9, 4.85),
        ],
        roof,
        2,
        0.03,
    )
    p.brush([(-2.5, 4.0), (-1, 4.12), (0.6, 4.02), (2.5, 3.98)], 0.06, BLUE, 0.5)
    p.brush([(-0.7, 5.32), (0.2, 5.42), (1.15, 5.3)], 0.06, BLUE, 0.5)
    eyes(p, h["lids"], h["look"], roof)

    p.box(-1.98, 2.0, 2.02, 3.47, DIM if h["dim"] else PAPER, 0.025)
    p.box(-2.04, 0.32, -0.16, 1.7, NIGHT, 0.03)
    p.box(0.18, 0.34, 2.06, 1.73, PAPER, 0.03)
    heart(p, h["heart"], h["patch"])
    p.box(1.0, 0.36, 1.85, 0.94, BLACK)
    p.spot(1.72, 0.55, 0.055, WHITE)  # the knob
    for x in (0.3, 0.54):  # the ladder
        p.brush([(x, 0.36), (x + 0.01, 2.0)], 0.035, BLACK, 0)
    for i in range(7):
        p.brush([(0.3, 0.52 + i * 0.2), (0.55, 0.53 + i * 0.2)], 0.028, BLACK, 0, 3)
    if h["boil"] > 0.02:
        for i in range(4):
            x = 1.14 + i * 0.18
            p.brush([(x, 0.8), (x + 0.03, 0.8 + 0.1 * h["boil"])], 0.05, SUN, 0.2, 3)
    if h["kettle"]:
        b = h["boil"]
        shake = 0.02 * b * math.sin(t * 90)
        kettle(p, 1.42 + shake, 0.95, 1.0, 0.07 * b * abs(math.sin(t * 60)))
    if h["cup"] == 2:
        cup(p, -0.6, 0.36, 0.8)
    paint_room()
    p.brush([(-2.0, 1.98), (0, 2.0), (2.06, 2.02)], 0.08, BLACK, 0.1)

    patch(p, -2.3, 2.45, 8)
    patch(p, 2.3, 2.95, -10)
    p.brush([(2.44, 0.12), (2.68, 1.8), (2.46, 3.7)], 0.08, BLACK, 0.3)
    p.brush([(-2.3, 0.0), (0, -0.17), (2.3, 0.05)], 0.07, BLACK, 0.3)


def ground(x):
    """The top of the ridge. It ends above the abyss, just right of the seat of the house."""
    return 0.0 if x > -4 else 0.35 * math.sin((x + 4) * 0.45) - 0.12 * (-4 - x) ** 0.8


EDGE = 2.55


def landscape(p, cx, night, half=16, sun=None):
    """Sky, far mountains (they move slowly) and the ridge."""
    p.box(cx - 40, -40, cx + 40, 40, NIGHT if night else PAPER)
    if night:
        with p.at(seed="stars"):
            for i in range(-14, 26):
                p.spot(i * 1.1, 4.5 + 3.3 * math.sin(i * 2.4), 0.05, WHITE, n=6)
            p.spot(-4.6, 6.2, 0.75, WHITE, n=14)
            p.spot(-4.25, 6.4, 0.66, NIGHT, n=14)
    if sun is not None:
        with p.at(seed="sun"):
            p.spot(6.1, 1.2 + 3.6 * min(1.0, sun), 1.15, SUN, n=15)
    for part, color, base, high, step in (
        (0.75, FAR if not night else BLUE, 0.4, 3.0, 5.2),
        (0.45, BLUE if not night else "#566B73", -2.2, 2.6, 4.1),
    ):
        shift = cx * part
        with p.at(shift, 0, seed=f"far{part}"):
            i0 = math.floor((cx - half * 1.6 - shift) / step)
            i1 = math.ceil((cx + half * 1.6 - shift) / step)
            top = [
                (
                    i * step + 0.9 * math.sin(i * 7.3),
                    base + (high if i % 2 else -0.6) + 0.8 * math.sin(i * 3.1),
                )
                for i in range(i0, i1 + 1)
            ]
            p.cut([(top[0][0], -30), *top, (top[-1][0], -30)], color, 1)


def ridge(p, cx, half=16):
    xs = [
        x * 0.8
        for x in range(math.floor((cx - half) / 0.8), math.ceil((cx + half) / 0.8))
        if x * 0.8 < EDGE - 0.3
    ]
    if not xs:
        return
    with p.at(seed="ridge"):
        top = [(x, ground(x)) for x in xs]
        cliff = [
            (EDGE, 0.0),
            (EDGE + 0.15, -0.5),
            (EDGE - 0.6, -1.8),
            (EDGE - 0.3, -3.1),
            (EDGE - 1.6, -5),
            (EDGE - 1.2, -7),
            (EDGE - 2.4, -30),
        ]
        p.cut([(xs[0], -30), *top, *cliff], BLACK, 1, 0.03)
        for i in range(math.floor(xs[0] / 2.7), math.ceil(xs[-1] / 2.7)):
            x = i * 2.7 + 0.7 * math.sin(i * 5)
            y = ground(x) - 0.7
            p.brush([(x, y), (x - 0.7, y - 1.1), (x - 0.4, y - 2.2)], 0.07, BLUE, 0.5)
