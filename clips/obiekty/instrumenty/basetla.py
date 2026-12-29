# ABOUTME: Pale carved cello sunk in the sand, with a huge band of strings for a neck, in front of rocks with dials.
# ABOUTME: basetla_korpus is the cello, basetla_struny its strings; the totem of pots and the stele are separate.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import gitary
import kamien
import kit as k
import mechanika as m
import rzezba as r

PATTERN = "itoito 3600effe3e31de48_1.jpg: jasny rzeźbiony korpus, pęk złotych strun wysoki jak kolumna, skały, totem z garnków, stela z tarczami"
SIZE = (8.97, 5.00, 8.71)  # metres: x, y, z
PARTS = (
    "basetla_korpus",
    "basetla_struny",
    "basetla_gitara",
    "basetla_totem",
    "basetla_stela",
)
BODY = (
    (525, 300), (575, 318), (610, 362), (620, 415), (608, 468), (546, 482), (541, 505), (584, 530), (610, 575),
    (628, 640), (620, 672), (560, 692), (500, 705), (440, 712), (385, 700), (330, 678), (322, 645), (336, 600),
    (372, 550), (434, 505), (440, 482), (398, 458), (390, 405), (408, 350), (450, 312),
)  # fmt: skip


def spot(x, y):
    return (x - 480) / 85, (712 - y) / 85


def rock(low, high, forms, seed, rough=0.2):
    clay = r.Clay(low, high, 0.06)
    for form in forms:
        clay.add(form, 0.5)
    clay.carve(kamien.rough(0.8, rough, seed)).carve(kamien.rough(5, 0.025, seed + 1))
    clay.cut(r.slab((0, 0, -0.5), (30, 30, 1.0), 0.0))
    return clay.shape()


def guitar(root, gold):
    """The brown guitar between the totem and the cello."""
    skin = d.carved(
        "basetla_gitara_drewno",
        ["#4A2C12", "#85582A", "#B4854A"],
        "#A2743E",
        scale=3.4,
        depth=0.03,
    )
    black = k.paint("basetla_gitara_otwor", ["#060403", "#120B07"], rough=0.8)
    part = k.empty("basetla_gitara", root, (-2.95, -0.75, 0), (-4, 5, 14))
    line = gitary.guitar_line(1.2, 3.5)
    k.add(
        "basetla_gitara_boki",
        d.board(line * 0.98 + (0, 0.03), -0.3, 0.6, 0.08, (0, 1.6)),
        skin,
        part,
    )
    k.add(
        "basetla_gitara_wierzch",
        d.board(line, -0.4, -0.28, 0.05, (0, 1.6), 0.03),
        skin,
        part,
    )
    k.add(
        "basetla_gitara_brzeg",
        d.beads(line * 0.97 + (0, 0.05), -0.41, 0.04, 0.12),
        gold,
        part,
    )
    k.add(
        "basetla_gitara_otwor",
        f.ball((0.34, 0.04, 0.34), (0, -0.42, 2.35)),
        black,
        part,
    )
    hole = [
        (0.62, 1.55, 0.02),
        (0.55, 1.3, 0.06),
        (0.68, 1.05, 0.07),
        (0.82, 0.95, 0.02),
    ]
    k.add(
        "basetla_gitara_szczelina",
        f.tube([(x, -0.41, w, q) for x, w, q in hole], 30, 8),
        black,
        part,
    )
    rims = [
        f.tube(f.ring(q, q, 0.025, n=33), 60, 7, closed=True, hint=(0, 1, 0))
        for q in (0.38, 0.47)
    ]
    rims = [f.Shape(q.verts + (0, -0.43, 2.35), q.faces, q.s, q.c) for q in rims]
    rims.append(f.box((0.7, 0.12, 0.12), (0, -0.46, 1.05)))
    rims += [
        f.box((0.34, 0.04, 0.03), (0, -0.62, w)) for w in np.arange(2.8, 6.0, 0.16)
    ]
    k.add("basetla_gitara_okucia", f.gather(rims), gold, part)
    k.add(
        "basetla_gitara_gryf",
        f.gather(
            [
                f.box((0.32, 0.22, 3.5), (0, -0.5, 4.4)),
                f.box((0.46, 0.18, 0.75), (0, -0.46, 6.4)),
            ]
        ),
        skin,
        part,
    )
    k.add(
        "basetla_gitara_struny",
        d.strings(
            ((-0.13, -0.56, 1.05), (0.13, -0.56, 1.05)),
            ((-0.1, -0.65, 6.1), (0.1, -0.65, 6.1)),
            6,
            0.012,
        ),
        gold,
        part,
    )
    k.add(
        "basetla_gitara_kolki",
        f.gather(
            [
                f.ball((0.09, 0.05, 0.05), (s * 0.29, -0.46, w))
                for s in (-1, 1)
                for w in (6.2, 6.4, 6.6)
            ]
        ),
        gold,
        part,
    )


def figure():
    root = k.empty("basetla")
    pale = d.carved(
        "basetla_rzezba",
        ["#8C7A5C", "#BCA880", "#DCCCA4"],
        "#F0E4C4",
        "#4A3620",
        scale=1.7,
        depth=0.06,
    )
    wood = k.paint(
        "basetla_drewno",
        ["#3E2410", "#7A4C24", "#A87844"],
        scale=1.5,
        wrinkles=0.7,
        bands=0.5,
    )
    gold = k.paint(
        "basetla_zloto", ["#5C3E14", "#A07C34", "#DCBC70"], rough=0.35, metal=0.35
    )
    sand = kamien.pumice(
        "basetla_skala",
        ["#6E4A24", "#A87C48", "#D0A874"],
        pores=2.6,
        amount=0.1,
        dark="#5A3C1C",
        bump=0.06,
        wide=1.4,
    )
    body = k.empty("basetla_korpus", root, (0, -0.6, 0), (-9, 0, 0))
    line = d.outline([spot(*q) for q in BODY], 240)
    k.add(
        "basetla_plyta",
        d.board(line, -0.35, 0.0, 0.07, spot(500, 520), 0.12),
        pale,
        body,
    )
    k.add(
        "basetla_boki",
        d.board(line * 0.97 + (0.0, 0.05), -0.1, 0.75, 0.08, spot(500, 520)),
        wood,
        body,
    )
    inner = lambda a, b: abs(a - 0.12) < 0.55
    k.add(
        "basetla_spirale",
        d.swirls(line, 46, (0.16, 0.46), -0.5, 0.022, 3, inner),
        pale,
        body,
    )
    k.add(
        "basetla_brzeg",
        d.beads(line * 0.985 + (0, 0.02), -0.37, 0.045, 0.12),
        pale,
        body,
    )
    k.add(
        "basetla_srodek",
        d.board(
            d.outline(
                [spot(452, 706), spot(530, 706), spot(526, 330), spot(456, 330)],
                120,
                soft=False,
            ),
            -0.53,
            -0.3,
            0.04,
        ),
        wood,
        body,
    )
    cords = k.empty("basetla_struny", body, (0.1, -0.62, 1.9))
    k.add(
        "basetla_podstrunnica",
        m.block(0.86, 0.3, 6.0, (0, 0.2, 0.1), 0.72, 0.05, 0.05),
        wood,
        cords,
    )
    k.add(
        "basetla_pek",
        d.strings(
            ((-0.4, 0, 0), (0.4, 0, 0)), ((-0.3, 0, 6.2), (0.3, 0, 6.2)), 11, 0.026
        ),
        gold,
        cords,
    )
    bars = [
        m.moved(m.disc(0.1, 0.14, 2), (x, -0.05, 0.05))
        for x in np.linspace(-0.55, 0.55, 9)
    ]
    bars += [
        f.tube([(-0.6, 0, -0.08, 0.05), (0.6, 0, -0.08, 0.05)], 8, 10),
        f.tube([(-0.42, 0, 5.6, 0.05), (0.42, 0, 5.6, 0.05)], 8, 10),
    ]
    bars += [
        f.turned(m.moved(m.disc(0.09, 0.2, 2), (0, 0, 0)), 90, 2, (x, 0, w))
        for x in (-0.46, 0.46)
        for w in (5.3, 5.6, 5.9)
    ]
    k.add("basetla_mostek", f.gather(bars), gold, cords)
    tail = d.strings(
        ((-0.12, -0.0, -1.5), (0.12, 0, -1.5)),
        ((-0.38, 0, -0.1), (0.38, 0, -0.1)),
        8,
        0.012,
    )
    k.add("basetla_naciag", tail, gold, cords)

    slabs = [
        r.limb(
            [
                (-1.0, 2.0, 0, 1.7),
                (-0.8, 2.0, 4.5, 1.45),
                (-0.3, 2.1, 7.2, 0.8),
                (0.1, 2.1, 8.2, 0.3),
            ]
        ),
        r.limb(
            [
                (1.1, 2.2, 0, 1.3),
                (1.0, 2.2, 4.5, 1.1),
                (0.8, 2.2, 6.8, 0.6),
                (0.9, 2.2, 7.5, 0.25),
            ]
        ),
    ]
    slabs.append(
        r.limb(
            [
                (-1.75, 1.3, 0, 1.0),
                (-1.9, 1.3, 3.5, 0.9),
                (-1.75, 1.4, 6.0, 0.55),
                (-1.7, 1.4, 6.9, 0.3),
            ]
        )
    )
    slabs.append(
        r.limb([(-1.5, 0.6, 0, 0.75), (-1.45, 0.6, 2.5, 0.7), (-1.6, 0.8, 3.9, 0.5)])
    )
    k.add(
        "basetla_skala", rock((-3.6, -0.6, -0.2), (2.4, 3.6, 8.8), slabs, 2), sand, root
    )
    spindle = [
        (-0.75, 0.02),
        (-0.6, 0.12),
        (-0.3, 0.36),
        (0.15, 0.4),
        (0.5, 0.26),
        (0.6, 0.02),
    ]
    k.add(
        "basetla_wrzeciono",
        f.upright(
            f.lathe(spindle, 90, 40, relief=lambda s, t: 0.06 * np.sin(38 * s)),
            (-1.35, 0.1, 5.0),
        ),
        wood,
        root,
    )

    stele = k.empty("basetla_stela", root, (2.3, 0.6, 0), (0, 0, -8))
    stone = rock(
        (-1.2, -0.9, -0.2),
        (1.5, 0.9, 8.4),
        [
            r.limb(
                [
                    (0.1, 0, 0.2, 1.0),
                    (0.05, 0, 2.5, 0.85),
                    (-0.1, 0, 5, 0.72),
                    (-0.2, 0, 7.2, 0.62),
                ]
            )
        ],
        7,
        0.05,
    )
    k.add("basetla_stela_kamien", stone, sand, stele)
    # the front of the stele at (x, z)
    face = lambda x, w: (
        0.02 - np.sqrt(max((1.02 - 0.057 * w) ** 2 - (x - 0.1 + 0.042 * w) ** 2, 0.02))
    )
    dials = [
        m.moved(d.dial(q, i), (0.75 * x, face(0.75 * x, w), w))
        for i, (x, w, q) in enumerate(
            (
                (0.0, 7.0, 0.17),
                (0.22, 5.7, 0.27),
                (-0.05, 4.95, 0.16),
                (0.42, 5.05, 0.14),
                (0.3, 4.05, 0.3),
                (0.75, 3.6, 0.15),
                (-0.55, 5.9, 0.12),
                (0.55, 3.0, 0.16),
            )
        )
    ]
    k.add("basetla_tarcze", f.gather(dials), pale, stele)
    glass = k.paint(
        "basetla_oczko", ["#1E6A50", "#4CA888", "#A0DCC0"], rough=0.15, coat=0.8
    )
    k.add(
        "basetla_oczko",
        f.ball((0.12, 0.06, 0.14), (0.18, face(0.18, 6.3), 6.3)),
        glass,
        stele,
    )
    k.add(
        "basetla_prety",
        d.strings(
            ((-0.5, -0.95, 3.8), (-0.25, -0.98, 3.8)),
            ((-0.42, -0.62, 7.4), (-0.25, -0.62, 7.4)),
            3,
            0.035,
        ),
        wood,
        stele,
    )

    totem = k.empty("basetla_totem", root, (-4.7, 0.7, 0))
    pots = [
        (0, 0.02),
        (0.01, 0.36),
        (0.8, 0.5),
        (1.9, 0.85),
        (2.9, 0.75),
        (3.6, 0.62),
        (3.7, 0.7),
        (4.0, 0.74),
        (4.8, 0.62),
        (5.3, 0.3),
        (5.5, 0.22),
        (5.65, 0.32),
        (6.0, 0.52),
        (6.4, 0.5),
        (6.75, 0.25),
        (6.85, 0.02),
    ]
    ring = lambda s, t: 0.035 * np.sin(32 * s) * ((s < 3.6) | ((s > 4.4) & (s < 5.2)))
    k.add(
        "basetla_garnki",
        kamien.cold(f.upright(f.lathe(pots, 260, 60, relief=ring))),
        sand,
        totem,
    )
    curls = [
        f.turned(d.coil(q, 0.05, 2.4), a, 1, (x, y, w))
        for x, y, w, q, a in (
            (-0.3, -0.85, 2.8, 0.3, 20),
            (0.0, -0.9, 2.2, 0.25, 200),
            (-0.62, -0.6, 1.7, 0.18, 90),
        )
    ]
    belts = [
        f.turned(
            f.tube(f.ring(q, q, 0.04, n=33), 60, 8, closed=True, hint=(0, 1, 0)),
            90,
            0,
            (0, 0, w),
        )
        for q, w in ((0.76, 3.95), (0.74, 4.35), (0.54, 6.2))
    ]
    k.add("basetla_totem_ozdoby", f.gather(curls + belts), pale, totem)
    guitar(root, gold)
    return root
