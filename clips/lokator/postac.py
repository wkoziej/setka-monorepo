"""The tenant: a tender grumbler. He threatens the house and wipes it at the same time."""

import math

from papier import BLACK, BLUE, DARK_RED, PAPER, RED, SKIN, WHITE, bend, curve, rad

# Local units: he is 2.65 high, his feet are at y = 0 and he faces right.
STAND = {
    "x": 0.0,
    "y": 0.0,
    "rot": 0.0,
    "face": 1,
    "hem": (0.0, 0.78),
    "neck": (0.18, 1.76),
    "head": (0.32, 0.42),  # from the top of the sweater
    "nod": 6.0,
    "fb": (-0.2, 0.07),
    "ff": (0.2, 0.07),
    "hb": (-0.1, 0.92),
    "hf": (0.42, 0.98),
    "brow": -0.2,  # > 0 angry, < 0 worried
    "mouth": -0.4,  # > 0 smile
    "open": 0.0,  # open mouth
    "look": (0.8, 0.0),
    "lids": (0.0, 0.0),  # 1 = shut; the far eye, the near eye
    "fist": 0,
    "rag": "B",  # the hand with the cloth: B(ack), F(ront) or None
    "prop": None,
    "unravel": 0.0,  # how much of the sweater is gone
    "walk": 1,
}

BEG = {
    "hem": (-0.05, 0.72),
    "neck": (0.3, 1.66),
    "head": (0.36, 0.38),
    "nod": 18.0,
    "hb": (0.86, 1.42),
    "hf": (0.8, 1.36),
    "brow": -1.0,
    "look": (0.5, 1.0),
}
THREAT = {
    "hem": (0.0, 0.78),
    "neck": (0.16, 1.8),
    "head": (0.32, 0.42),
    "nod": 4.0,
    "hb": (-0.4, 2.3),
    "hf": (0.75, 1.15),
    "brow": 1.2,
    "mouth": -1.4,
    "look": (1.0, 0.0),
}
NORMAL = {
    k: STAND[k]
    for k in (
        "hem",
        "neck",
        "head",
        "nod",
        "hb",
        "hf",
        "brow",
        "mouth",
        "look",
        "fb",
        "ff",
    )
}
STOOP = {
    "hem": (-0.25, 0.68),
    "neck": (0.35, 1.3),
    "head": (0.42, 0.22),
    "nod": -14.0,
    "hb": (0.6, 0.5),
    "hf": (0.75, 0.45),
    "look": (0.8, -0.8),
}
REACH = {
    "hem": (0.0, 0.8),
    "neck": (0.14, 1.82),
    "head": (0.28, 0.45),
    "nod": 20.0,
    "hb": (0.45, 2.45),
    "hf": (0.62, 2.4),
    "look": (0.6, 1.0),
}
LIE = {
    "hem": (0.0, 0.75),
    "neck": (-0.06, 1.75),
    "head": (-0.02, 0.5),
    "nod": 2.0,
    "fb": (0.0, -0.05),
    "ff": (0.12, -0.05),
    "hb": (0.36, 1.3),
    "hf": (0.32, 1.2),
    "walk": 0,
}

SIT = {  # on the floor
    "hem": (-0.1, 0.3),
    "neck": (-0.12, 1.28),
    "head": (0.3, 0.42),
    "fb": (0.55, 0.07),
    "ff": (0.62, 0.07),
    "hb": (-0.4, 0.3),
    "hf": (0.4, 0.5),
    "nod": 0.0,
    "walk": 0,
}
SEAT = {
    "hem": (0.0, 0.28),
    "neck": (0.02, 1.26),
    "fb": (0.52, -0.32),
    "ff": (0.62, -0.28),
}


def cloth(p, x, y, swing=0.0):
    """The checked cloth hangs from a hand."""
    with p.at(x, y, swing, seed=f"rag{p.boil}"):
        a, b, c, d = (-0.13, 0.05), (0.13, 0.05), (0.2, -0.5), (-0.16, -0.54)
        p.cut([a, b, c, d], WHITE, 1)

        def on(u, v):
            return tuple(
                (a[m] * (1 - u) + b[m] * u) * (1 - v) + (d[m] * (1 - u) + c[m] * u) * v
                for m in (0, 1)
            )

        for s in (0.22, 0.5, 0.78):
            p.brush([on(s, 0.02), on(s, 0.98)], 0.035, BLUE, 0.1)
            p.brush([on(0.02, s), on(0.98, s)], 0.035, BLUE, 0.1)


def hand(p, x, y, angle, fist):
    """The black edge keeps the hand visible on white paper."""
    with p.at(x, y, angle):
        if fist:
            for color, g in ((BLACK, 0.022), (WHITE, 0.0)):
                p.cut(
                    [
                        (-0.03, -0.08 - g),
                        (0.12, -0.1 - g),
                        (0.17 + g, 0),
                        (0.12, 0.1 + g),
                        (-0.03, 0.08 + g),
                    ],
                    color,
                )
            for dy in (-0.045, 0.005, 0.05):
                p.brush([(0.07, dy), (0.16, dy)], 0.018, BLACK)
            return
        for color, g in ((BLACK, 0.022), (WHITE, 0.0)):
            p.cut(
                [
                    (-0.03, -0.05 - g),
                    (0.1, -0.06 - g),
                    (0.1, 0.06 + g),
                    (-0.03, 0.05 + g),
                ],
                color,
                1,
                0.004,
            )
            for dy, a in ((-0.045, -16), (0, 0), (0.045, 14)):
                r = 0.17 + g
                ex, ey = 0.09 + r * math.cos(rad(a)), dy + r * math.sin(rad(a))
                w = 0.022 + g * 0.8
                p.cut(
                    [
                        (0.07, dy - w),
                        (ex, ey - w * 0.7),
                        (ex, ey + w * 0.7),
                        (0.07, dy + w),
                    ],
                    color,
                    1,
                    0.003,
                )


def head(p, s):
    p.cut(
        [
            (-0.2, -0.06),
            (-0.27, 0.2),
            (-0.2, 0.47),
            (0.0, 0.56),
            (0.17, 0.44),
            (0.22, 0.22),
            (0.24, 0.06),
            (0.24, -0.12),
            (0.26, -0.2),
            (0.2, -0.32),
            (0.06, -0.4),
            (-0.08, -0.3),
        ],
        WHITE,
        2,
        0.008,
    )
    p.brush([(0.22, 0.3), (0.25, 0.08), (0.25, -0.18)], 0.02, BLACK, 0.3)
    p.brush(
        [(0.21, -0.33), (0.06, -0.42), (-0.1, -0.3), (-0.2, -0.05)], 0.03, BLACK, 0.4
    )
    p.cut(
        [(-0.17, 0.0), (-0.06, 0.02), (-0.05, 0.17), (-0.15, 0.2), (-0.21, 0.1)], WHITE
    )
    p.brush(
        [(-0.08, 0.02), (-0.17, 0.01), (-0.2, 0.12), (-0.13, 0.19), (-0.07, 0.14)],
        0.022,
        BLACK,
    )
    for x, lid in zip((0.02, 0.145), s["lids"], strict=True):
        if lid > 0.5:
            p.brush([(x - 0.05, 0.22), (x, 0.2), (x + 0.045, 0.22)], 0.025, BLACK, 0)
            continue
        p.spot(x, 0.225, 0.058, PAPER)
        p.spot(
            x + s["look"][0] * 0.022, 0.225 + s["look"][1] * 0.022, 0.028, BLACK, n=8
        )
        p.brush([(x - 0.05, 0.16), (x, 0.14), (x + 0.045, 0.16)], 0.014, BLACK, 0.1)
    b, m, o = s["brow"], s["mouth"], s["open"]
    p.brush(
        [(-0.07, 0.33 + b * 0.07), (0.05, 0.325), (0.22, 0.31 - b * 0.07)],
        0.06,
        BLACK,
        0.2,
    )
    # A small skin-coloured nose: he is not a clown.
    p.spot(0.275, 0.045, 0.082, SKIN, 0.95)
    p.brush(
        [(0.24, 0.12), (0.33, 0.11), (0.36, 0.03), (0.31, -0.04), (0.25, -0.03)],
        0.02,
        BLACK,
        0.15,
    )
    if o > 0.15:
        p.cut(
            [
                (0.2, -0.13),
                (0.08, -0.15),
                (0.03, -0.18 - o * 0.05),
                (0.1, -0.19 - o * 0.12),
                (0.2, -0.17 - o * 0.1),
            ],
            BLACK,
            2,
            0.004,
        )
    else:
        p.brush(
            [(0.21, -0.18), (0.1, -0.19 + m * 0.02), (0.02, -0.19 + m * 0.07)],
            0.028,
            BLACK,
            0.1,
        )
    for _ in range(16):
        x, y = p.rng.uniform(-0.08, 0.14), p.rng.uniform(-0.35, -0.27)
        p.brush([(x, y), (x + 0.012, y - 0.025)], 0.01, BLACK, 0)
    for d in (0, 0.045, 0.09):
        p.brush(
            [
                (-0.25 + d * 0.3, 0.26 + d),
                (-0.2 + d, 0.52 + d * 0.5),
                (0.02 + d, 0.6),
                (0.17 + d, 0.5),
            ],
            0.018,
            BLACK,
        )


def prop(p, kind, x, y, angle):
    """An object in the front hand."""
    if not kind:
        return
    with p.at(x, y, angle):
        if kind == "hammer":
            p.brush([(0, -0.15), (0, 0.55)], 0.07, BLUE, 0)
            p.box(-0.16, 0.5, 0.2, 0.68, BLACK)
        elif kind == "wrench":
            p.brush([(0, -0.15), (0, 0.6)], 0.08, BLACK, 0)
            p.cut(
                [
                    (-0.1, 0.55),
                    (0.1, 0.55),
                    (0.2, 0.85),
                    (0.07, 0.72),
                    (-0.07, 0.72),
                    (-0.2, 0.85),
                ],
                BLACK,
                1,
            )
        elif kind == "oil":
            with p.at(0, 0, 0, 1.35):
                p.cut([(-0.2, -0.24), (0.2, -0.24), (0.1, 0.14), (-0.1, 0.14)], BLUE, 1)
                p.brush(
                    [
                        (-0.2, -0.24),
                        (0.2, -0.24),
                        (0.1, 0.14),
                        (-0.1, 0.14),
                        (-0.2, -0.24),
                    ],
                    0.03,
                    BLACK,
                    0,
                )
                p.brush([(0.02, 0.12), (0.2, 0.34), (0.5, 0.38)], 0.05, BLACK, 0)
        elif kind == "roller":
            p.brush([(0, -0.1), (0, 0.3)], 0.05, BLACK, 0)
            p.box(-0.25, 0.3, 0.25, 0.5, BLACK, 0.006)
            p.box(-0.22, 0.33, 0.22, 0.47, WHITE, 0.006)
        elif kind == "kettle":  # the spout points away from him
            with p.at(0, 0, flip=True):
                kettle(p, 0.0, -0.8, 1.5)
        elif kind == "cup":
            cup(p, 0.24, -0.04, 1.6)
        else:
            raise ValueError(kind)


def cup(p, x, y, s):
    with p.at(x, y, 0, s):
        p.cut([(-0.09, 0.0), (0.09, 0.0), (0.12, 0.2), (-0.12, 0.2)], WHITE, 1)
        p.brush([(-0.12, 0.2), (-0.09, 0), (0.09, 0), (0.12, 0.2)], 0.02, BLACK, 0, 4)
        p.brush([(0.11, 0.16), (0.2, 0.11), (0.1, 0.05)], 0.025, BLACK, 0)


def kettle(p, x, y, s=1.0, lid=0.0):
    """`lid`: height of the jumping lid."""
    with p.at(x, y, 0, s):
        p.cut([(-0.26, 0), (0.24, 0.01), (0.26, 0.23), (0, 0.39), (-0.28, 0.23)], BLUE)
        p.brush([(-0.22, 0.11), (-0.4, 0.18), (-0.47, 0.33)], 0.07, BLUE, 0)
        p.brush([(-0.22, 0.31), (0, 0.55), (0.22, 0.31)], 0.035, BLACK, 0)
        p.box(-0.1, 0.34 + lid, 0.1, 0.39 + lid, BLACK, 0.008)


def tenant(p, state, t, scale=0.46):
    """Draw him. Returns the place on the hem where the thread starts, in the outer units."""
    s = {**STAND, **state}
    hem, neck = s["hem"], s["neck"]
    dx, dy = neck[0] - hem[0], neck[1] - hem[1]
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n

    def at(v, w):  # v along the back, w towards the front
        return (hem[0] + dx * v + uy * w, hem[1] + dy * v - ux * w)

    def arm(wrist, side, color, fist):
        a = at(0.86, 0.0)
        elbow = bend(a, wrist, 0.46, 0.46, side)
        angle = math.degrees(math.atan2(wrist[1] - elbow[1], wrist[0] - elbow[0]))
        hand(p, *wrist, angle, fist)
        for q, r, w0, w1 in ((a, elbow, 0.12, 0.12), (elbow, wrist, 0.11, 0.14)):
            # The lower part of the sleeve is gone at the end.
            shade = WHITE if r is wrist and s["unravel"] > 0.6 else color
            d = math.dist(q, r) or 1
            nx, ny = -(r[1] - q[1]) / d, (r[0] - q[0]) / d
            p.cut(
                [
                    (q[0] + nx * w0, q[1] + ny * w0),
                    (r[0] + nx * w1, r[1] + ny * w1),
                    (r[0] - nx * w1, r[1] - ny * w1),
                    (q[0] - nx * w0, q[1] - ny * w0),
                ],
                shade,
                1,
            )
            if shade == WHITE:
                for m in (-1, 1):
                    p.brush(
                        [
                            (q[0] + nx * w0 * m, q[1] + ny * w0 * m),
                            (r[0] + nx * w1 * m, r[1] + ny * w1 * m),
                        ],
                        0.022,
                        BLACK,
                        0,
                        4,
                    )
        p.spot(*elbow, 0.12, color)
        return angle

    with p.at(
        s["x"], s["y"], s["rot"], scale, s["face"] < 0, seed=f"tenant{p.boil}"
    ) as frame:
        swing = 14 * math.sin(t * math.pi * 4)
        if s["rag"] == "B":
            cloth(p, *s["hb"], swing)
        arm(s["hb"], -1, DARK_RED, s["fist"])
        for i, foot in enumerate((s["fb"], s["ff"])):
            hip = at(0.1, -0.08 + 0.16 * i)
            knee = bend(hip, (foot[0], foot[1] + 0.05), 0.4, 0.4, 1)
            p.brush([hip, knee], 0.075, BLACK, 0)
            p.brush([knee, (foot[0], foot[1] + 0.05)], 0.075, BLACK, 0)
            p.spot(*knee, 0.055, BLACK)
            with p.at(*foot):
                if i:
                    p.cut(
                        [
                            (-0.12, -0.06),
                            (0.32, -0.07),
                            (0.36, 0.03),
                            (0.2, 0.11),
                            (0.02, 0.07),
                            (-0.13, 0.03),
                        ],
                        BLUE,
                    )
                    p.brush([(-0.13, -0.07), (0.35, -0.08)], 0.03, BLACK)
                else:
                    p.cut(
                        [
                            (-0.09, -0.06),
                            (0.2, -0.07),
                            (0.24, 0.0),
                            (0.06, 0.06),
                            (0.05, 0.16),
                            (-0.06, 0.16),
                        ],
                        WHITE,
                    )
                    p.spot(0.25, -0.03, 0.045, PAPER, n=8)
                    p.brush([(0.2, 0.0), (0.27, 0.02), (0.29, -0.05)], 0.016, BLACK, 0)

        a = at(0.93, 0.02)
        b = (neck[0] + s["head"][0], neck[1] + s["head"][1])
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        p.brush([a, (mx + 0.05, my - 0.05), b], 0.15, WHITE, 0)
        p.brush(
            [(a[0] + 0.08, a[1]), (mx + 0.13, my - 0.05), (b[0] + 0.07, b[1] - 0.12)],
            0.018,
            BLACK,
        )

        low = 0.7 * s["unravel"]
        if low > 0.02:  # the vest that the sweater used to hide
            p.cut(
                [
                    at(0.9, -0.2),
                    at(0.9, 0.12),
                    at(0.4, 0.2),
                    at(0.02, 0.24),
                    at(-0.03, 0),
                    at(0.02, -0.24),
                    at(0.4, -0.26),
                ],
                WHITE,
            )
            for w in (-0.25, 0.22):
                p.brush([at(0.02, w), at(0.4, w), at(0.85, w * 0.8)], 0.024, BLACK, 0.1)
            for v in (0.08, 0.24, 0.4):
                if v < low:
                    p.brush(
                        [at(v, -0.23), at(v - 0.03, 0), at(v, 0.21)], 0.04, BLUE, 0.1
                    )

        def body(v, w):
            return at(low + (1 - low) * v, w)

        p.cut(
            [
                body(1.0, -0.1),
                body(1.0, 0.1),
                body(0.72, 0.2),
                body(0.35, 0.27),
                body(0.02, 0.38 - low * 0.2),
                body(-0.05, 0.0),
                body(0.03, -0.36 + low * 0.1),
                body(0.4, -0.31),
                body(0.75, -0.32),
                body(0.94, -0.24),
            ],
            RED,
            2,
            0.018,
        )
        p.brush(
            [
                body(0.97, -0.17),
                body(0.76, -0.35),
                body(0.4, -0.35),
                body(0.03, -0.4 + low * 0.1),
            ],
            0.045,
            BLACK,
            0.35,
        )
        for v in (0.22, 0.4, 0.58):
            for w in range(-2, 3):
                c = body(v, w * 0.1 + 0.02)
                for side in (-1, 1):
                    p.brush(
                        [(c[0] + side * 0.032, c[1] + 0.035), (c[0], c[1] - 0.02)],
                        0.017,
                        DARK_RED,
                        0,
                        3,
                    )
        for w in range(-3, 4):
            p.brush([body(0.1, w * 0.1), body(-0.02, w * 0.105)], 0.022, DARK_RED, 0, 4)
        if low < 0.15:
            p.cut(
                [body(0.12, 0.05), body(0.14, 0.24), body(0.32, 0.22), body(0.3, 0.03)],
                BLUE,
                1,
            )
            for v, w in (
                (0.12, 0.1),
                (0.13, 0.18),
                (0.32, 0.09),
                (0.31, 0.17),
                (0.2, 0.03),
                (0.22, 0.24),
            ):
                p.brush([body(v - 0.025, w), body(v + 0.025, w)], 0.016, BLACK, 0, 3)
        p.brush([at(1.0, -0.13), at(0.95, 0), at(1.0, 0.13)], 0.075, DARK_RED, 0)

        with p.at(*b, s["nod"]):
            head(p, s)
        if s["rag"] == "F":
            cloth(p, *s["hf"], swing)
        elbow = bend(at(0.86, 0), s["hf"], 0.46, 0.46, -1)
        angle = math.degrees(math.atan2(s["hf"][1] - elbow[1], s["hf"][0] - elbow[0]))
        prop(p, s["prop"], *s["hf"], s.get("prop_rot", angle - 60))
        arm(s["hf"], -1, RED, 0)
        # Back to the units of the caller.
        co, si, f = (
            math.cos(rad(s["rot"])) * scale,
            math.sin(rad(s["rot"])) * scale,
            s["face"],
        )
        hx, hy = body(0.0, -0.33)
        assert frame.size
        return (s["x"] + hx * f * co - hy * si, s["y"] + hx * f * si + hy * co)


def walking(state, speed, x):
    """Steps that fit the distance. `speed`: bars are the time unit."""
    s = {**STAND, **state}
    if not s["walk"] or abs(speed) < 0.12:
        return s
    phase = x / 0.62 * 2 * math.pi * s["face"]
    for key, shift in (("fb", 0.0), ("ff", math.pi)):
        a = phase + shift
        s[key] = (0.34 * math.sin(a), 0.07 + 0.2 * max(0.0, math.cos(a)))
    s["y"] += 0.018 * abs(math.sin(phase))
    return s


def thread(p, start, floor, anchor, seed="thread", taut=False):
    """The sweater comes undone. The thread lies on the floor and shows his way."""
    with p.at(seed=seed):
        if taut:
            p.brush([start, anchor], 0.02, RED, 0)
            return
        dx = anchor[0] - start[0]
        pts = [
            start,
            (start[0] + dx * 0.08, floor + 0.05),
            (start[0] + dx * 0.25, floor + 0.01),
            (start[0] + dx * 0.5, floor + 0.035),
            (start[0] + dx * 0.8, floor + 0.0),
            (anchor[0] - 0.03, floor + 0.1),
            anchor,
        ]
        p.brush(curve(pts, 3), 0.016, RED, 0, 4)


def loose_thread(p, pts):
    with p.at(seed="thread"):
        p.brush(pts, 0.018, RED, 0, 12)
