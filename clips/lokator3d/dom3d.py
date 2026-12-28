"""The house as a cardboard model: a box with two floors that is open at the front.

x and y are the same as in the 2D clip. The front of the wall is z = 0, the rooms go back to BACK.
"""

import math

import dom
from dom import DIM, FAR, FLOOR
from karton import PAINT
from papier import BLACK, BLUE, NIGHT, PAPER, RED, WHITE, bend, curve, rad

BACK = -1.35  # the back wall of the rooms
DEEP = -2.6  # the back of the house
PLACE = -0.5  # the tenant in a room
ATTIC = (-1.98, 2.0, 2.02, 3.47)
HEART = (-2.04, 0.32, -0.16, 1.7)
KITCHEN = (0.18, 0.34, 2.06, 1.73)
HATCH = (0.2, 0.72)
HATCH_Z = (-1.02, -0.66)  # behind the tenant
LADDER_Z = -0.8
STOVE = (-0.95, -0.12)  # back and front of the stove
POT = -0.42  # the kettle and the cup on the stove
CAGE_Z = -0.78
CUP_AT_HEART = -0.82
WALLS = [
    (-2.35, 0.05),
    (0, -0.12),
    (2.4, 0.1),
    (2.62, 1.8),
    (2.4, 3.9),
    (0, 4.05),
    (-2.3, 3.85),
    (-2.6, 1.9),
]
ROOF = [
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
]


def box_room(p, room, back, side, floor, hatch=None):
    """The inside of a room: the back wall, two side walls, the ceiling and the floor."""
    x0, y0, x1, y1 = room
    a, b = BACK, -0.05
    p.quad([(x0, y0, a), (x1, y0, a), (x1, y1, a), (x0, y1, a)], back)
    p.quad([(x0, y0, b), (x0, y0, a), (x0, y1, a), (x0, y1, b)], side)
    p.quad([(x1, y0, a), (x1, y0, b), (x1, y1, b), (x1, y1, a)], side)
    level(p, x0, x1, y1, a, b, side, hatch in ("top", "both"))
    level(p, x0, x1, y0, a, b, floor, hatch in ("bottom", "both"))


def level(p, x0, x1, y, back, front, color, hole):
    """A floor or a ceiling, if necessary with the hatch in it."""
    parts = [(x0, x1, back, front)]
    if hole:
        (h0, h1), (z0, z1) = HATCH, HATCH_Z
        parts = [
            (x0, x1, back, z0),
            (x0, x1, z1, front),
            (x0, h0, z0, z1),
            (h1, x1, z0, z1),
        ]
    for c, d, e, f in parts:
        p.quad([(c, y, f), (d, y, f), (d, y, e), (c, y, e)], color)


def leg(p, hip, sole, z, thick=0.62):
    """The 2D leg with real thickness: two boxes, a round joint and a heavy shoe."""
    ankle = (sole[0], sole[1] + 0.5)
    knee = bend(hip, ankle, 0.86, 0.86, 1)
    for n, (a, b, w) in enumerate(((hip, knee, 0.34), (knee, ankle, 0.29))):
        d = math.dist(a, b) or 1
        nx, ny = -(b[1] - a[1]) / d * w, (b[0] - a[0]) / d * w
        inside = 0.05 * n
        front = z - inside
        p.solid(
            [
                (a[0] + nx, a[1] + ny),
                (b[0] + nx * 0.9, b[1] + ny * 0.9),
                (b[0] - nx * 0.9, b[1] - ny * 0.9),
                (a[0] - nx, a[1] - ny),
            ],
            WHITE,
            front - thick + 2 * inside,
            front,
        )
        with p.stage(front):
            for m, wide in ((0.88, 0.05), (-0.88, 0.035)):
                p.brush(
                    [
                        (a[0] + nx * m, a[1] + ny * m),
                        (b[0] + nx * m * 0.95, b[1] + ny * m * 0.95),
                    ],
                    wide,
                    BLACK,
                    0.15,
                )
    x, y = knee
    ring = [
        (x + 0.3 * math.cos(rad(a)), y + 0.3 * math.sin(rad(a)))
        for a in range(0, 360, 30)
    ]
    p.solid(ring, WHITE, z - thick - 0.03, z + 0.03)
    x, y = sole
    front = z + 0.12
    p.solid(
        [
            (x - 0.4, y + 0.72),
            (x + 0.36, y + 0.75),
            (x + 0.42, y + 0.43),
            (x + 1.0, y + 0.3),
            (x + 1.02, y),
            (x - 0.42, y),
        ],
        BLACK,
        z - thick - 0.12,
        front,
        2,
        chamfer=0.04,
    )
    with p.stage(front):
        for d in (0.0, 0.15):
            p.brush(
                [(x + 0.05 + d * 0.4, y + 0.6 - d), (x + 0.38 + d * 0.4, y + 0.53 - d)],
                0.04,
                WHITE,
                0.1,
            )
    return knee


def kettle(p, x, y, z, s=1.0, lid=0.0):
    with p.at(x, y, 0, s):
        p.lathe(
            [(0.2, 0), (0.26, 0.06), (0.27, 0.22), (0.17, 0.33), (0.08, 0.36)],
            0,
            0,
            z,
            BLUE,
        )
        p.tube(
            [(-0.2, 0.09, z), (-0.38, 0.17, z), (-0.47, 0.33, z)], 0.05, BLUE, 6, 0.6
        )
        p.tube(
            [
                (-0.22, 0.28, z),
                (-0.14, 0.46, z),
                (0, 0.54, z),
                (0.14, 0.46, z),
                (0.22, 0.28, z),
            ],
            0.02,
            BLACK,
        )
        p.lathe([(0.11, 0.34 + lid), (0.09, 0.39 + lid)], 0, 0, z, BLACK)
        p.ball(0, 0.41 + lid, z, 0.03, BLACK, 6)


def cup(p, x, y, z, s):
    with p.at(x, y, 0, s):
        p.lathe([(0.08, 0.0), (0.12, 0.2), (0.1, 0.2), (0.08, 0.13)], 0, 0, z, WHITE)
        p.tube(
            [(0.1, 0.17, z), (0.19, 0.14, z), (0.18, 0.06, z), (0.09, 0.05, z)],
            0.014,
            BLACK,
        )
        ring = [
            (
                0.12 * math.cos(rad(a)),
                0.2,
                z + 0.12 * s * p.frame.size / s * math.sin(rad(a)),
            )
            for a in range(0, 361, 30)
        ]
        p.tube(ring, 0.01, BLACK, 4)


def plant(p, x, turn, z, name):
    with p.at(x, FLOOR, turn, seed=name):
        p.lathe([(0.09, 0), (0.125, 0.21), (0.1, 0.21), (0.09, 0.16)], 0, 0, z, BLUE, 7)
        for i, a in enumerate((-46, -24, -6, 14, 32, 50)):
            out = 0.2 * math.sin(i * 2.3)
            tip = (0.42 * math.sin(rad(a)), 0.18 + 0.42 * math.cos(rad(a)), z + out)
            mid = (
                0.22 * math.sin(rad(a * 0.6)),
                0.18 + 0.26 * math.cos(rad(a * 0.6)),
                z + out * 0.35,
            )
            p.tube([(0, 0.14, z), mid, tip], 0.034, BLACK, 5, 0.25, 0.35)


def cage(p, amount, bars, door=False):
    """Bars around the bird. Each new bar makes the check closer."""
    x, y = dom.CAGE
    top = 3.46
    w, high, z = dom.CAGE_W, dom.CAGE_H, CAGE_Z
    with p.at(x, top, 0, max(0.02, amount), seed="cage"):
        b = y - top
        roof = b + high
        p.tube([(0, 0, z), (0, roof + 0.14, z)], 0.012, BLACK)
        p.lathe([(w + 0.03, b - 0.05), (w + 0.03, b)], 0, 0, z, BLACK, 14, 0)

        def ring(h, r=w):
            p.tube(
                [
                    (r * math.cos(rad(a)), h, z + r * math.sin(rad(a)))
                    for a in range(0, 361, 24)
                ],
                0.008,
                BLACK,
                4,
            )

        ring(roof)
        n = int(bars)
        count = 4 if n == 0 else 6 + 2 * n
        for i in range(count):
            a = 2 * math.pi * (i + 0.5) / count
            c, s = math.cos(a) * w, math.sin(a) * w
            p.tube(
                [
                    (c, b, z + s),
                    (c, roof, z + s),
                    (c * 0.62, roof + 0.1, z + s * 0.62),
                    (0, roof + 0.15, z),
                ],
                0.0075,
                BLACK,
                5,
            )
        rows = (n + 1) // 2
        for i in range(rows):
            ring(b + high * (i + 1) / (rows + 1))
        if door:  # it is open on the side that he does not see
            c = 0.24

            def leaf(u, h):
                return (-w - c * u, b + 0.02 + h * 0.34, z + 0.16 * u)

            for a, d in (
                ((0, 0), (1, 0)),
                ((1, 0), (1, 1)),
                ((1, 1), (0, 1)),
                ((0, 0.33), (1, 0.33)),
                ((0, 0.66), (1, 0.66)),
                ((0.33, 0), (0.33, 1)),
                ((0.66, 0), (0.66, 1)),
            ):
                p.tube([leaf(*a), leaf(*d)], 0.012, BLUE, 5)


def steam(p, amount, t):
    """Paper clouds go from the kettle through the hatch to his nose."""
    way = [
        (0.93, 1.33, POT),
        (0.74, 1.46, -0.5),
        (0.6, 1.6, -0.72),
        (0.5, 1.78, LADDER_Z),
        (0.46, 1.98, LADDER_Z),
        (0.52, 2.2, -0.66),
        (0.47, 2.42, -0.5),
        (0.33, 2.55, -0.32),
        (0.24, 2.5, -0.3),
    ]
    n = 9
    with p.at(seed="steam"):
        for i in range(n):
            u = (i + (t * 2.5) % 1) / n
            if u > amount:
                continue
            k = u * (len(way) - 1)
            a, b = way[int(k)], way[min(int(k) + 1, len(way) - 1)]
            x, y, z = (a[m] + (b[m] - a[m]) * (k % 1) for m in range(3))
            x += 0.035 * math.sin(t * 9 + i * 2)
            r = 0.08 * min(1.0, 0.45 + u * 3) * (1.0 if u < 0.6 else 1.6 - u)
            for dx, dy, dz, q in (
                (-0.85, 0.0, 0.0, 0.65),
                (0.8, -0.05, 0.1, 0.6),
                (0.0, 0.25, 0.0, 1.0),
            ):
                p.ball(x + dx * r, y + dy * r, z + dz * r, r * q, WHITE, 16, 8)


def heart(p, size, sewn):
    z = -0.75
    p.tube([(-1.22, 1.3, z), (-1.3, 1.5, z), (-1.35, 1.72, z)], 0.075, BLUE, 8)
    p.tube(
        [(-0.88, 1.3, z), (-0.76, 1.52, z), (-0.55, 1.6, z), (-0.14, 1.55, z)],
        0.065,
        BLUE,
        8,
    )
    with p.at(-1.1, 1.0, 0, size, seed="heart"):
        ring = []
        for i in range(26):
            a = rad(i * 360 / 26 + 6)
            y = (
                13 * math.cos(a)
                - 5 * math.cos(2 * a)
                - 2 * math.cos(3 * a)
                - math.cos(4 * a)
            )
            ring.append((0.64 * math.sin(a) ** 3, 0.037 * y))
        # Three steps of cardboard make it round.
        for k, front in ((0.9, -0.5), (1.0, -0.42), (0.88, -0.34), (0.74, -0.28)):
            pts = [(x * k, y * k + 0.02 * (1 - k)) for x, y in ring]
            p.solid(
                pts,
                RED,
                front - (0.5 if k == 0.9 else 0.14),
                front,
                1,
                0.004,
                chamfer=0.035,
            )
        with p.stage(-0.28, 0.03):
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
                    p.brush([(u, -0.32), (u + 0.02, 0.18)], 0.03, BLUE, 0.02, 4)
                    p.brush([(-0.27, u - 0.08), (0.26, u - 0.1)], 0.03, BLUE, 0.02, 4)
                z = p.z + 0.004
                for i in range(4):
                    u = -0.21 + i * 0.135
                    for y0 in (-0.33, 0.18):
                        p.tube(
                            [(u, y0 - 0.05, z), (u + 0.02, y0 + 0.05, z)],
                            0.011,
                            BLACK,
                            5,
                        )
                    for x0 in (-0.27, 0.26):
                        p.tube(
                            [(x0 - 0.05, u - 0.07, z), (x0 + 0.05, u - 0.06, z)],
                            0.011,
                            BLACK,
                            5,
                        )


def crack(p, amount):
    """A gap in the back wall: black paint with a torn white edge."""
    dom.crack(p, amount)


def frame(p, x, y, turn):
    """The picture frame stands off the wall and has a shadow."""
    z = BACK + 0.14
    with p.at(x, y, turn, seed="frame"):
        w, h, e = 0.46, 0.3, 0.045
        for x0, y0, x1, y1 in (
            (-w, -h - e, w, -h + e),
            (-w, h - e, w, h + e),
            (-w - e, -h, -w + e, h),
            (w - e, -h, w + e, h),
        ):
            p.block(x0, y0, x1, y1, z - 0.07, z, BLACK, 0.008)
        for a in (-w, w):
            for b in (-h, h):
                ring = [
                    (a + 0.07 * math.cos(rad(q)), b + 0.07 * math.sin(rad(q)))
                    for q in range(0, 360, 45)
                ]
                p.solid(ring, BLUE, z - 0.08, z + 0.035, 1, 0.005)


def room(p, r, dim):
    """The room of the tenant without the tenant."""
    x0, y0, x1, y1 = ATTIC
    wall = DIM if dim else PAPER
    box_room(p, ATTIC, wall, wall, FAR, "bottom")
    with p.stage(BACK, seed="wallpaper"):
        for i in range(17):
            x = -1.84 + i * 0.23
            if x < r["stripes"]:
                p.brush([(x, 3.45), (x + 0.01, 2.04)], 0.07, WHITE, 0.12)
        crack(p, r["crack"])
    with p.at(seed="planks"):
        for i in range(4):  # the joints of the floor
            z = -0.2 - i * 0.29
            high = y0 + PAINT * 3
            split = HATCH_Z[0] < z < HATCH_Z[1]
            for c, d in ((x0, HATCH[0]), (HATCH[1], x1)) if split else ((x0, x1),):
                p.quad(
                    [
                        (c, high, z),
                        (d, high, z),
                        (d, high, z - 0.02),
                        (c, high, z - 0.02),
                    ],
                    DIM,
                )
        for x in HATCH:  # the edge of the hatch
            p.block(x - 0.02, y0, x + 0.02, y0 + 0.025, *HATCH_Z, BLACK, 0.002)
    b = BACK
    with p.at(seed="door"):
        p.block(-1.8, 2.0, -1.72, 3.16, b, b + 0.1, BLACK)
        p.block(-1.24, 2.0, -1.16, 3.16, b, b + 0.1, BLACK)
        p.block(-1.8, 3.08, -1.16, 3.17, b, b + 0.1, BLACK)
        p.block(-1.73, 2.0, -1.23, 3.09, b, b + 0.04, NIGHT)
        p.ball(-1.31, 2.56, b + 0.08, 0.035, WHITE)
    with p.at(seed="window"):
        for q in (
            (1.16, 2.3, 1.8, 2.37),
            (1.16, 3.09, 1.8, 3.16),
            (1.16, 2.3, 1.23, 3.16),
            (1.73, 2.3, 1.8, 3.16),
        ):
            p.block(*q, b, b + 0.12, BLACK, 0.006)
        p.quad(
            [
                (1.22, 2.36, b + 0.01),
                (1.74, 2.36, b + 0.01),
                (1.74, 3.1, b + 0.01),
                (1.22, 3.1, b + 0.01),
            ],
            "LIGHT" if r["blinds"] > 0.03 else NIGHT,
        )
        for i in range(7):
            y = 2.37 + i * 0.104
            p.block(
                1.225,
                y,
                1.735,
                y + 0.1 - 0.082 * r["blinds"],
                b + 0.05,
                b + 0.075,
                WHITE,
                0.003,
            )
    plant(p, *r["plant_l"], -0.95, "left")
    plant(p, *r["plant_r"], -0.95, "right")
    frame(p, *r["frame"])


def kitchen(p, h, t):
    box_room(p, KITCHEN, PAPER, PAPER, FAR, "top")
    back, front = STOVE
    with p.at(seed="stove"):
        p.block(1.0, 0.34, 1.85, 0.92, back, front, BLACK, 0.01)
        with p.stage(front):
            p.brush([(1.08, 0.78), (1.76, 0.78)], 0.02, BLUE, 0.2)
        p.ball(1.72, 0.55, front + 0.04, 0.055, WHITE)
        for i in range(3):
            a = 2.1 * i
            p.block(
                1.3 + 0.08 * i,
                0.92,
                1.34 + 0.08 * i,
                0.95,
                POT - 0.1,
                POT + 0.1,
                BLACK,
                0.002,
            )
            if h["boil"] > 0.02:
                for k in range(3):
                    q = a + k * 0.7
                    x, z = 1.42 + 0.19 * math.cos(q), POT + 0.19 * math.sin(q)
                    lick = 0.1 * h["boil"] * (1 + 0.25 * math.sin(t * 60 + k + i * 2))
                    p.tube(
                        [(x, 0.92, z), (x + 0.01, 0.92 + lick, z)],
                        0.035,
                        "FIRE",
                        5,
                        0.1,
                    )
    z = LADDER_Z
    for x in (0.3, 0.54):  # the ladder
        p.tube([(x, 0.35, z), (x + 0.01, 2.12, z)], 0.02, BLACK)
    for i in range(8):
        p.tube([(0.3, 0.52 + i * 0.2, z), (0.55, 0.53 + i * 0.2, z)], 0.015, BLACK)
    if h["kettle"]:
        b = h["boil"]
        shake = 0.02 * b * math.sin(t * 90)
        kettle(p, 1.42 + shake, 0.95, POT, 1.0, 0.07 * b * abs(math.sin(t * 60)))
    if h["cup"] == 1:
        cup(p, 1.07, 0.93, POT + 0.16, 0.6)


def eyes(p, lids, look):
    """Two heavy eyes. The eyelids are cardboard shells. The bags are paint on the roof."""
    base = p.z
    for (x, y, r), lid in zip(
        ((-0.82, 4.68, 0.46), (0.72, 4.72, 0.5)), lids, strict=True
    ):
        p.z = base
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
        p.spot(x, y, r, WHITE, n=20)
        if lid < 0.97:
            p.spot(x + look[0] * 0.2, y + look[1] * 0.2, 0.15, BLACK)
        edge = 1 - 2 * lid  # height of the eyelid, from 1 (open) to -1 (shut)
        a0 = math.degrees(math.asin(max(-1, min(1, edge))))
        n = 18
        arc = [a0 + (180 - 2 * a0) * i / n for i in range(n + 1)]
        q = r * 1.07
        if lid > 0.97:  # shut: the first and the last point are the same
            arc.pop()
        if lid > 0.08:
            pts = [(x + q * math.cos(rad(a)), y + q * math.sin(rad(a))) for a in arc]
            p.solid(pts, BLUE, base, base + 0.13, 1, 0.006, chamfer=0.03)
            p.z = base + 0.13
        w = max(0.25, math.cos(rad(a0))) * q
        yy = y + edge * q
        p.brush(
            [(x - w, yy + 0.02), (x, yy - 0.05), (x + w, yy + 0.02)], 0.055, BLACK, 0.1
        )


def shell(p, h, open_door):
    """All that has weight: the walls, the roof, the chimney."""
    holes = [ATTIC, HEART, KITCHEN]
    outline = curve(WALLS, 3, True)
    u = p.rng.uniform
    outline = [(x + u(-0.02, 0.02), y + u(-0.02, 0.02)) for x, y in outline]
    p.plate(outline, holes, WHITE, -0.1, 0.0, WHITE, WHITE)
    # The sides and the back.
    small = [(x * 0.985, 0.02 + y * 0.99) for x, y in outline]
    if small[0] == small[-1]:
        small.pop()
    for a, b in zip(small, [*small[1:], small[0]], strict=True):
        p.quad([(*a, DEEP), (*b, DEEP), (*b, -0.09), (*a, -0.09)], BLUE)
    p.add(
        [(*p.frame.out(q), DEEP) for q in small],
        [tuple(q) for q in small],
        [range(len(small))],
        BLUE,
    )
    p.solid(
        [(1.15, 4.4), (1.75, 4.3), (1.95, 6.15), (1.3, 6.2)], BLUE, -1.6, -0.9, 1, 0.03
    )
    p.block(1.18, 6.12, 2.07, 6.3, -1.7, -0.8, BLACK, 0.03)
    p.solid(ROOF, BLACK, DEEP - 0.3, 0.38, 2, 0.03, chamfer=0.05)
    with p.stage(0.38):
        p.brush([(-2.5, 4.0), (-1, 4.12), (0.6, 4.02), (2.5, 3.98)], 0.06, BLUE, 0.5)
        p.brush([(-0.7, 5.32), (0.2, 5.42), (1.15, 5.3)], 0.06, BLUE, 0.5)
    with p.stage(0.38, 0.07):
        eyes(p, h["lids"], h["look"])
    with p.stage(0.0, 0.02):
        dom.patch(p, -2.3, 2.45, 8)
        dom.patch(p, 2.3, 2.95, -10)
        low = [(2.52, 1.95), (2.5, 2.7)] if open_door else [(2.36, 0.16), (2.55, 1.8)]
        p.brush([*low, (2.36, 3.6)], 0.06, BLACK, 0.3)
        p.brush([(-2.2, 0.08), (0, -0.06), (2.2, 0.12)], 0.06, BLACK, 0.3)
    if open_door:
        with p.at(seed="side"):
            p.solid(
                [(2.1, 0.3), (2.56, 0.28), (2.6, 1.72), (2.1, 1.72)],
                NIGHT,
                0.0,
                0.02,
                1,
            )
            p.solid(
                [(2.04, 0.3), (2.1, 0.3), (2.1, 1.76), (2.04, 1.76)],
                BLACK,
                0.0,
                0.5,
                1,
                0.006,
            )


def body(p, h, r, t, people):
    dim = r["blinds"] < 0.03
    shell(p, h, t >= 38)
    room(p, r, dim)
    with p.at(seed="chamber"):
        box_room(p, HEART, NIGHT, NIGHT, NIGHT)
    heart(p, h["heart"], h["patch"])
    if h["cup"] == 2:
        cup(p, CUP_AT_HEART, 0.34, -0.3, 0.8)
    kitchen(p, h, t)
    # The edge of the floor is a stage.
    p.block(-2.02, 1.93, 2.06, 2.03, -0.1, 0.07, BLACK, 0.012)
    people()


def bolt(p, knee, turn, z):
    with p.at(*knee, turn, seed="bolt"):
        ring = [
            (0.17 * math.cos(rad(a)), 0.17 * math.sin(rad(a)))
            for a in range(0, 360, 60)
        ]
        p.solid(ring, BLUE, z, z + 0.09, 1, 0.006)
        with p.stage(z + 0.09):
            p.brush([(-0.1, 0), (0.1, 0)], 0.045, BLACK, 0.01, 3)


def rope_ladder(p, x, top, low, z):
    with p.at(seed="ladder"):
        for d in (0.0, 0.26):
            p.tube([(x + d, top, z), (x + d + 0.02, low, z)], 0.016, BLACK)
        for i in range(round((top - low) / 0.22)):
            y = top - 0.12 - i * 0.22
            p.tube([(x - 0.01, y, z), (x + 0.28, y + 0.01, z)], 0.016, BLACK)


def levers(p, t):
    z = PLACE + 0.12
    p.block(-0.1, FLOOR - 0.02, 0.62, FLOOR + 0.3, z - 0.3, z, BLACK)
    for i, x in enumerate((0.08, 0.42)):
        a = 0.1 * math.sin(t * 4 * math.pi + i * math.pi) if t < 13.4 else 0.05
        p.tube(
            [(x, FLOOR + 0.28, z - 0.12), (x + a, FLOOR + 0.62, z - 0.12)], 0.02, BLACK
        )
        p.ball(x + a, FLOOR + 0.64, z - 0.12, 0.06, BLUE)


def ridge(p, cx, half):
    """The ground is a thick slab. It ends above the abyss."""
    xs = [
        x * 0.8
        for x in range(math.floor((cx - half) / 0.8), math.ceil((cx + half) / 0.8))
        if x * 0.8 < dom.EDGE - 0.3
    ]
    if not xs:
        return
    e = dom.EDGE
    with p.at(seed="ridge"):
        top = [(x, dom.ground(x)) for x in xs]
        cliff = [
            (e, 0.0),
            (e + 0.15, -0.5),
            (e - 0.6, -1.8),
            (e - 0.3, -3.1),
            (e - 1.6, -5),
            (e - 1.2, -7),
            (e - 2.4, -30),
        ]
        p.solid([(xs[0], -30), *top, *cliff], BLACK, -4.2, 1.1, 1, 0.03, chamfer=0.05)
        with p.stage(1.1):
            for i in range(math.floor(xs[0] / 2.7), math.ceil(xs[-1] / 2.7)):
                x = i * 2.7 + 0.7 * math.sin(i * 5)
                y = dom.ground(x) - 0.7
                p.brush(
                    [(x, y), (x - 0.7, y - 1.1), (x - 0.4, y - 2.2)], 0.07, BLUE, 0.5
                )


def backdrop(p, camera, night, half, sun):
    """Painted sets far behind. Each one is scaled so that the camera sees the 2D composition."""

    cx, cy, _ = camera["at"]

    @p_scaled(p, camera, 30)
    def sky():
        p.quad(
            [
                (cx - 60, cy - 40, 0),
                (cx + 60, cy - 40, 0),
                (cx + 60, cy + 40, 0),
                (cx - 60, cy + 40, 0),
            ],
            "NIGHTSKY" if night else "SKY",
        )
        if night:
            with p.at(seed="stars"):
                for i in range(-14, 26):
                    p.spot(i * 1.1, 4.5 + 3.3 * math.sin(i * 2.4), 0.05, "STAR", n=6)
                p.spot(-4.6, 6.2, 0.75, "STAR", n=14)
                p.spot(-4.25, 6.4, 0.66, "NIGHTSKY", n=14)
        if sun is not None:
            with p.at(seed="sun"):
                p.spot(5.3, 1.2 + 3.6 * min(1.0, sun), 1.15, "SUNSKY", n=15)

    for part, color, base, high, step, z in (
        (0.75, FAR if not night else BLUE, 0.4, 3.0, 5.2, 20),
        (0.45, BLUE if not night else "#566B73", -2.2, 2.6, 4.1, 11),
    ):

        @p_scaled(p, camera, z)
        def far(part=part, color=color, base=base, high=high, step=step):
            shift = cx * part
            with p.at(shift, 0, seed=f"far{part}"):
                i0 = math.floor((cx - half * 2.2 - shift) / step)
                i1 = math.ceil((cx + half * 2.2 - shift) / step)
                top = [
                    (
                        i * step + 0.9 * math.sin(i * 7.3),
                        base + (high if i % 2 else -0.6) + 0.8 * math.sin(i * 3.1),
                    )
                    for i in range(i0, i1 + 1)
                ]
                p.cut([(top[0][0], -30), *top, (top[-1][0], -30)], color, 1)


def p_scaled(p, camera, back):
    """Draw at `back` units behind the target, as large as it was in the plane of the target.

    The sets follow the turn of the camera, but not completely: the rest is parallax.
    """
    cx, cy, target = camera["at"]
    dist = camera["dist"]
    yaw, pitch = rad(camera["yaw"]), rad(camera["pitch"])
    side = -0.85 * back * math.tan(yaw)
    down = -0.85 * back * math.tan(pitch)

    def run(paint):
        k = (dist + back) / dist
        start = len(p.verts)
        with (
            p.stage(target - back, 0.15),
            p.at(cx * (1 - k) + side, cy * (1 - k) + down, 0, k),
        ):
            paint()
        # Quads give their depth as 0: put them on the set.
        p.verts[start:] = [
            (x, y, target - back - 0.3 if z == 0 else z) for x, y, z in p.verts[start:]
        ]
        return paint

    return run
