"""The house: the body. Old, heavy and patient. Its units: the body is 5 wide, its underside is y = 0."""

import math
from itertools import pairwise

from papier import BLACK, BLUE, NIGHT, PAPER, RED, SUN, WHITE, bend, rad
from postac import kettle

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
    "flag": 0.0,
    "heart": 1.0,
    "boil": 0.0,  # heat of the kettle, 0..1
    "kettle": 1,  # 1 = on the stove
}
ROOM = {
    "crack": 0.45,
    "frame": (1.0, 2.36, 12.0),  # x, y, rotation
    "plant_l": (-0.3, 0.0),  # x, rotation
    "plant_r": (0.75, -82.0),
    "stripes": -2.0,  # the wallpaper goes from the left wall to this x
    "bricks": 0.0,
    "blinds": 0.8,  # 1 = open
}
BRICKS = 21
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
        p.brush(
            [(a[0] + nx * 1.05, a[1] + ny * 1.05), (b[0] + nx, b[1] + ny)],
            0.05,
            BLACK,
            0.3,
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
    elbow = bend(shoulder, wrist, 1.3, 1.3, 1)
    p.brush([shoulder, elbow, wrist], 0.3, WHITE, 0)
    p.brush(
        [
            (shoulder[0], shoulder[1] + 0.17),
            (elbow[0] + 0.15, elbow[1] + 0.13),
            (wrist[0] + 0.17, wrist[1]),
        ],
        0.045,
        BLACK,
        0.3,
    )
    x, y = wrist
    p.cut(
        [
            (x - 0.2, y + 0.12),
            (x + 0.2, y + 0.12),
            (x + 0.24, y - 0.14),
            (x - 0.22, y - 0.14),
        ],
        WHITE,
    )
    for i in range(4):
        fx = x - 0.18 + i * 0.13
        p.brush([(fx, y - 0.08), (fx + 0.02, y - 0.34)], 0.12, WHITE, 0, 4)
        p.brush([(fx + 0.07, y - 0.12), (fx + 0.09, y - 0.32)], 0.022, BLACK, 0, 4)


def flag(p, knee, amount, sit, t):
    """The knee surrenders. While the house stands, the flag leans out to the side."""
    x, y = knee
    lean = 0.12 + 1.25 * (1 - sit)
    tip = (x + lean * amount, y + 0.1 + (1.0 + 0.35 * sit) * amount)
    p.brush([(x, y), tip], 0.06, BLACK, 0)
    if amount > 0.4:
        up = [
            (tip[0] + i * 0.3, tip[1] + 0.07 * math.sin(t * 9 + i * 1.7))
            for i in range(4)
        ]
        low = [(a - 0.12 * (1 - sit), b - 0.55) for a, b in reversed(up)]
        p.cut([*up, *low], WHITE, 1)
        p.brush([*up, *low, up[0]], 0.03, BLACK, 0.1)


def levers(p, t, broken):
    """The control box of the tenant."""
    p.box(-0.1, FLOOR - 0.02, 0.62, FLOOR + 0.3, BLACK)
    for i, x in enumerate((0.08, 0.42)):
        if i and broken:
            p.brush([(x, FLOOR + 0.28), (x + 0.02, FLOOR + 0.38)], 0.05, BLUE, 0, 3)
            continue
        a = 0.1 * math.sin(t * 4 * math.pi + i * math.pi) if t < 13.2 else 0.05
        p.brush([(x, FLOOR + 0.28), (x + a, FLOOR + 0.62)], 0.04, BLACK, 0)
        p.spot(x + a, FLOOR + 0.64, 0.06, BLUE, n=8)


def light(p, x, y, size, bars):
    """A patch of sun on the wall. The bars of the window make a check of it."""
    with p.at(x, y, 0, size):
        a, b, c, d = (-0.27, -0.29), (0.2, -0.23), (0.28, 0.29), (-0.19, 0.23)
        p.cut([a, b, c, d], SUN, 1, 0.012)
        if bars:
            for u in (1 / 3, 2 / 3):
                p.brush(
                    [
                        (a[0] + (b[0] - a[0]) * u, -0.28 + 0.06 * u),
                        (d[0] + (c[0] - d[0]) * u, 0.23 + 0.06 * u),
                    ],
                    0.03,
                    BLACK,
                    0,
                )
                p.brush(
                    [
                        (a[0] + (d[0] - a[0]) * u, a[1] + (d[1] - a[1]) * u),
                        (b[0] + (c[0] - b[0]) * u, b[1] + (c[1] - b[1]) * u),
                    ],
                    0.03,
                    BLACK,
                    0,
                )


def ghost(p, x, y):
    """The light was here. The nail holds nothing."""
    with p.at(x, y, seed=f"ghost{x}"):
        q = [(-0.27, -0.29), (0.2, -0.23), (0.28, 0.29), (-0.19, 0.23)]
        for (ax, ay), (bx, by) in pairwise([*q, q[0]]):
            for i in range(4):
                u, v = (i + 0.15) / 4, (i + 0.65) / 4
                p.brush(
                    [
                        (ax + (bx - ax) * u, ay + (by - ay) * u),
                        (ax + (bx - ax) * v, ay + (by - ay) * v),
                    ],
                    0.018,
                    BLACK,
                    0,
                    2,
                )
        p.brush([(0, 0), (-0.05, 0.07)], 0.025, BLACK, 0, 2)
        p.spot(-0.055, 0.08, 0.03, BLACK, n=7)


def pillow(p, x, y):
    """The cloth, folded."""
    with p.at(x, y, 0, seed="pillow"):
        p.box(-0.26, 0.0, 0.24, 0.09, WHITE, 0.01)
        for i in range(5):
            p.brush([(-0.2 + i * 0.1, 0.0), (-0.2 + i * 0.1, 0.09)], 0.018, BLUE, 0, 3)
        p.brush([(-0.25, 0.045), (0.23, 0.045)], 0.018, BLUE, 0)


def zebra(p, amount):
    """Shadows of the blinds lie on everything."""
    for i in range(5):
        y = 2.2 + i * 0.28
        p.brush(
            [(-1.95, y + 0.06), (0, y + 0.02), (1.99, y - 0.03)],
            0.055,
            BLACK,
            0.06,
            12,
            amount,
        )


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


def heart(p, size):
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
    # The door, later a wall.
    p.box(-1.8, 2.04, -1.16, 3.16, BLACK)
    p.box(-1.73, 2.05, -1.23, 3.09, NIGHT)
    count = int(r["bricks"])
    for i in range(min(BRICKS, count)):
        row, col = divmod(i, 3)
        y = 2.06 + row * 0.147
        cuts = (0, 0.12, 0.33, 0.5) if row % 2 else (0, 0.21, 0.4, 0.5)
        p.box(-1.73 + cuts[col], y, -1.745 + cuts[col + 1], y + 0.133, WHITE, 0.008)
    if not count:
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
    p.box(-2.04, 0.32, -0.16, 1.7, BLACK, 0.03)
    p.box(0.18, 0.34, 2.06, 1.73, PAPER, 0.03)
    heart(p, h["heart"])
    p.box(1.0, 0.36, 1.85, 0.94, BLACK)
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
        for i in range(round(b * 5)):
            u = (t * 3 + i / 5) % 1
            x, y = 0.92 - u * 0.45, 1.3 + u * 0.36
            p.brush(
                [
                    (x, y),
                    (x - 0.06, y + 0.06),
                    (x + 0.02, y + 0.12),
                    (x - 0.05, y + 0.19),
                ],
                0.04 + 0.06 * u,
                WHITE,
                0.4,
            )
    paint_room()
    p.brush([(-2.0, 1.98), (0, 2.0), (2.06, 2.02)], 0.08, BLACK, 0.1)

    patch(p, -2.3, 2.45, 8)
    patch(p, 2.28, 1.1, -10)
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
        (0.45, BLUE if not night else BLACK, -2.2, 2.6, 4.1),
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
