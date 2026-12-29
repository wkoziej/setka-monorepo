# ABOUTME: Crowd of carved guitars and ribbed boxes with ornate heads that stand in the sand.
# ABOUTME: Each gitary_<n> is one instrument with the origin on its foot, so it can lean or hop.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kit as k
import zielnik as z

PATTERN = "itoito 3510b88e586eb06a_3.jpg: grupa rzeźbionych gitar i żebrowanych skrzynek, długie gryfy, owalne ozdobne główki, turkusowe oczka"
SIZE = (7.41, 5.41, 7.18)  # metres: x, y, z
GUITARS = (  # x, y, height of the body, length of the neck, half width, turn, lean, head
    (0.85, -1.7, 3.3, 2.9, 1.15, 14, 2, 0.42),
    (-1.45, -1.9, 2.1, 1.0, 0.8, 24, 4, 0.0),
    (-1.75, -0.3, 2.7, 2.6, 0.95, 26, 0, 0.18),
    (-2.75, 0.2, 2.6, 1.6, 0.85, 20, -5, 0.28),
    (-0.75, 0.9, 3.3, 2.0, 0.85, 12, 3, 0.16),
    (-2.3, 1.3, 2.9, 2.3, 0.8, 16, -7, 0.28),
)
BOXES = (  # x, y, height, neck, half width, turn, head
    (3.05, -0.35, 3.1, 1.6, 0.42, 24, 0.36),
    (2.05, 0.35, 3.3, 2.0, 0.36, 24, 0.24),
    (1.3, 0.8, 3.4, 1.9, 0.36, 24, 0.17),
    (0.35, 1.6, 3.5, 2.2, 0.5, 20, 0.17),
    (-1.5, 2.0, 3.4, 0.0, 0.55, 20, 0.0),
)
PARTS = tuple(f"gitary_{i}" for i in range(len(GUITARS) + len(BOXES)))
FIGURE = (  # half outline of a guitar: x in half widths, z from 0 to 1
    (0.0, 0.0), (0.5, 0.02), (0.9, 0.14), (1.0, 0.3), (0.86, 0.46), (0.68, 0.58), (0.72, 0.72), (0.78, 0.85),
    (0.6, 0.96), (0.25, 1.0),
)  # fmt: skip


def guitar_line(wide, high, count=200):
    right = [(x * wide, w * high) for x, w in FIGURE]
    left = [(-x * wide, w * high) for x, w in FIGURE[:0:-1]]
    return d.outline(right + left, count)


def crown(name, parent, r, place, looks):
    """Oval ornate head with an eye of glass."""
    wood, gold, stone = looks
    a = np.linspace(0, f.TAU, 100, endpoint=False)
    q = r * (1 + 0.07 * np.cos(9 * a))
    line = np.stack(
        [0.85 * q * np.cos(a), 1.15 * q * np.sin(a) + 0.12 * r * (np.sin(a) > 0.95)], -1
    )
    k.add(
        f"{name}_glowka",
        d.board(line, -0.08, 0.1, 0.04, (0, 0), 0.05),
        wood,
        parent,
        loc=place,
    )
    rings = [d.dial(0.5 * r, 1)]
    rings += [f.Shape(d.coil(0.17 * r, 0.018, 1.8).verts + (0.62 * r * np.cos(t), -0.1, 0.85 * r * np.sin(t)), d.coil(0.17 * r, 0.018, 1.8).faces, d.coil(0.17 * r, 0.018, 1.8).s, d.coil(0.17 * r, 0.018, 1.8).c) for t in np.arange(8) * f.TAU / 8]  # fmt: skip
    rings[0].verts[:, 1] -= 0.12
    k.add(f"{name}_wieniec", f.gather(rings), gold, parent, loc=place)
    k.add(
        f"{name}_oczko",
        f.ball((0.17 * r, 0.06, 0.17 * r)),
        stone,
        parent,
        loc=np.array(place) + (0, -0.15, 0),
    )


def neck(name, parent, low, long, wide, y, looks):
    """Fingerboard with frets and strings, from the height `low`."""
    wood, gold, _ = looks
    side = f.Shape(
        (b := f.box((2 * wide, 0.2, long), (0, y, low + long / 2))).verts,
        b.faces,
        b.s,
        b.c,
    )
    k.add(f"{name}_gryf", side, wood, parent)
    frets = [
        f.box((2 * wide + 0.03, 0.04, 0.025), (0, y - 0.11, q))
        for q in np.arange(low + 0.1, low + long, 0.13)
    ]
    k.add(f"{name}_progi", f.gather(frets), gold, parent)


def hollow(name, parent, wide, high, skin):
    """Open case behind a small guitar: a shell with a rolled edge and a black inside."""
    black = k.paint(f"{name}_wnetrze", ["#040303", "#0E0A08"], rough=0.9)
    line = guitar_line(1.12 * wide, 1.3 * high, 160) + (0.34 * wide, 0.0)
    loop = np.vstack([line, line[:1]])
    middle = line.mean(0)

    def wall(scale, front, back):
        way = np.linspace(0, 1, 161)
        x, w = (middle[j] + scale * (loop[:, j] - middle[j]) for j in (0, 1))
        return z.sheet(
            lambda u, v: (
                np.interp(u, way, x),
                front + (back - front) * v,
                np.interp(u, way, w).clip(0.01),
            ),
            200,
            8,
        )

    k.add(f"{name}_plaszcz", wall(1.0, -0.3, 1.0), skin, parent)
    k.add(f"{name}_wnetrze", wall(0.93, -0.3, 0.95), black, parent)
    k.add(
        f"{name}_dno",
        d.board(middle + 0.97 * (line - middle), 0.92, 1.0, 0.04),
        black,
        parent,
    )
    rim = [
        (
            middle[0] + 0.965 * (x - middle[0]),
            -0.32,
            max(middle[1] + 0.965 * (w - middle[1]), 0.07),
            0.07,
        )
        for x, w in loop
    ]
    k.add(f"{name}_rant", f.tube(rim, 300, 10), skin, parent)


def figure():
    root = k.empty("gitary")
    wood = d.carved(
        "gitary_drewno",
        ["#4A2010", "#7E3C1C", "#A8602E"],
        "#A06C3A",
        scale=2.8,
        depth=0.05,
    )
    side = k.paint(
        "gitary_bok",
        ["#2C1810", "#5C3A22", "#8A6844"],
        scale=1.5,
        wrinkles=0.8,
        ribs=0.6,
        rib_rate=20,
    )
    grey = k.paint(
        "gitary_szare",
        ["#221C18", "#44382E", "#6E5E4E"],
        scale=1.5,
        wrinkles=1.0,
        rough=0.9,
    )
    dark = d.carved(
        "gitary_gryf", ["#2A1A10", "#54381E", "#7C5830"], "#C89C58", scale=4, depth=0.04
    )
    gold = k.paint(
        "gitary_zloto",
        ["#4A3014", "#8E6A34", "#CCA868"],
        rough=0.35,
        coat=0.2,
        metal=0.2,
    )
    stone = k.paint(
        "gitary_oczko", ["#0E4A48", "#2C8C84", "#7CC8B8"], rough=0.15, coat=0.8
    )
    looks = (dark, gold, stone)
    for i, (x, y, high, long, wide, turn, lean, head) in enumerate(GUITARS):
        name = f"gitary_{i}"
        part = k.empty(name, root, (x, y, 0), (0, lean, turn))
        line = guitar_line(wide, high)
        middle = (0, 0.45 * high)
        k.add(
            f"{name}_pudlo",
            d.board(line * 0.985, -0.32, 0.6, 0.08, middle),
            side,
            part,
            loc=(0, 0, 0.02),
        )
        k.add(
            f"{name}_wierzch",
            d.board(line, -0.42, -0.3, 0.05, middle, 0.03),
            wood,
            part,
        )
        edge = d.beads(line, -0.38, 0.03, 0.09)
        hole = (0, 0.56 * high)
        clear = lambda a, b, h=hole, w=wide: (
            abs(a) < 0.2 * w and b > 0.25 * h[1] or np.hypot(a, b - h[1]) < 0.42 * w
        )
        spirals = d.swirls(line, 64, (0.06 * wide, 0.13 * wide), -0.46, 0.014, i, clear)
        rosette = d.dial(0.36 * wide, i)
        rosette.verts += (0, -0.46, hole[1])
        k.add(
            f"{name}_ozdoby",
            f.gather([edge, spirals] + [rosette] * (i > 0)),
            gold,
            part,
        )
        if i == 1:
            hollow(name, part, wide, high, side)
        k.add(
            f"{name}_rozeta",
            f.ball((0.15 * wide, 0.05, 0.2 * wide) if i else (0.2, 0.05, 0.36)),
            stone,
            part,
            loc=(0, -0.5, hole[1]) if i else (0.36, -0.44, 0.45 * high),
        )
        neck(name, part, 0.74 * high, 0.26 * high + long, 0.13, -0.48, looks)
        cords = d.strings(
            ((-0.1, -0.56, 0.2 * high), (0.1, -0.56, 0.2 * high)),
            ((-0.07, -0.62, high + long), (0.07, -0.62, high + long)),
            6,
            0.008,
        )
        bridge = f.box((0.5 * wide, 0.12, 0.08), (0, -0.5, 0.2 * high))
        k.add(f"{name}_struny", f.gather([cords, bridge]), gold, part)
        if head:
            crown(name, part, head, (0, -0.48, high + long + 0.9 * head), looks)
    for i, (x, y, high, long, wide, turn, head) in enumerate(BOXES, len(GUITARS)):
        name = f"gitary_{i}"
        part = k.empty(name, root, (x, y, 0), (0, 0, turn))
        corner = 0.12
        line = d.outline(
            [
                (-wide, 0),
                (wide, 0),
                (wide, high - corner),
                (wide - corner, high),
                (corner - wide, high),
                (-wide, high - corner),
            ],
            120,
            soft=False,
        )
        k.add(
            f"{name}_skrzynia",
            d.board(line, -0.55, 0.65, 0.1, (0, high / 2)),
            grey,
            part,
        )
        slats = [
            f.tube([(0.1 - wide, -0.56, q, 0.024), (wide - 0.1, -0.56, q, 0.024)], 4, 8)
            for q in np.arange(0.2, high - 0.15, 0.068)
        ]
        k.add(f"{name}_zebra", f.gather(slats), gold, part)
        if long:
            neck(name, part, high - 0.1, long, 0.15, -0.35, looks)
        if head:
            crown(name, part, head, (0, -0.35, high + long + 0.75 * head), looks)
    return root
