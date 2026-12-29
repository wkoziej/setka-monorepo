# ABOUTME: Long dripping beam 11 metres up with a white fibre hammock that hangs from it like a crescent moon.
# ABOUTME: kolyska_siec swings from the beam; kolyska_krople are the drops of the beam.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import mechanika as m
import zielnik as z

PATTERN = "itoito 6878043ea2750509_4.jpg: pozioma belka z jasną krawędzią, czarne i rdzawe zacieki, biała włóknista kołyska w kształcie sierpa"
SIZE = (17.09, 2.25, 10.59)  # metres: x, y, z
PARTS = ("kolyska_siec", "kolyska_krople")
TOP = 10.8


def spot(x, y):
    return (x - 960) / 100, TOP - (y - 205) / 100


UPPER = [
    spot(*q)
    for q in (
        (1345, 225),
        (1352, 420),
        (1330, 560),
        (1250, 720),
        (1110, 860),
        (930, 985),
        (790, 1048),
        (735, 1030),
        (675, 930),
    )
]
LOWER = [
    spot(*q)
    for q in (
        (1225, 880),
        (1185, 1000),
        (1100, 1110),
        (985, 1172),
        (880, 1150),
        (790, 1085),
        (735, 1030),
        (690, 960),
        (675, 930),
    )
]


def fibres(path, count, wide, r, seed):
    """Bundle of threads along (x, z) that swells in the middle."""
    rng = np.random.default_rng(seed)
    out = []
    n = len(path)
    for _ in range(count):
        a, q = rng.uniform(0, f.TAU), wide * rng.random() ** 0.5
        t = np.linspace(0, 1, n)
        swell = 0.25 + np.sin(np.pi * np.clip(t, 0, 1)) ** 0.7
        off = q * swell * np.cos(a + 1.2 * t) + rng.normal(0, 0.03, n)
        deep = 1.6 * q * swell * np.sin(a + 1.2 * t) + rng.normal(0, 0.03, n)
        out.append(
            f.tube(
                [
                    (x + 0.7 * o, y, w + 0.7 * o, r * rng.uniform(0.5, 1.4))
                    for (x, w), o, y in zip(path, off, deep, strict=True)
                ],
                60,
                5,
            )
        )
    return f.gather(out)


def figure():
    root = k.empty("kolyska")
    rust = k.paint(
        "kolyska_belka",
        ["#1E0C0A", "#5A1E14", "#8E3C24"],
        scale=0.7,
        wrinkles=1.0,
        patches=("#0E1010", 0.35),
        rough=0.8,
    )
    black = k.paint(
        "kolyska_czern",
        ["#060808", "#141A1A", "#2C3434"],
        scale=1.0,
        wrinkles=1.0,
        bands=0.5,
        rough=0.7,
    )
    white = k.paint(
        "kolyska_wlokno",
        ["#8FA8B0", "#C5E5EC", "#F6FEFE"],
        scale=2,
        wrinkles=0.5,
        rough=0.5,
    )
    k.add(
        "kolyska_trawers",
        m.block(17, 1.3, 0.55, (0, 0, TOP - 0.55), 1.0, 0.05, 0.04),
        rust,
        root,
    )
    k.add(
        "kolyska_krawedz",
        f.tube(
            [
                (-8.5, -0.66, TOP, 0.045),
                (0, -0.67, TOP, 0.05),
                (8.5, -0.66, TOP, 0.045),
            ],
            60,
            8,
        ),
        white,
        root,
    )
    rng = np.random.default_rng(5)
    n = 1500
    x = np.concatenate([rng.uniform(-8.4, 8.4, 900), rng.normal(-3.6, 1.3, 600)]).clip(
        -8.4, 8.4
    )
    roots = np.stack([x, rng.uniform(-0.6, 0.6, n), np.full(n, TOP - 0.5)], -1)
    k.add(
        "kolyska_krople",
        f.gather(
            [
                m.drips(roots[:420], 0.2, 1.5, 0.05, 5, 0.01),
                m.drips(roots[420:490], 1.0, 5.5, 0.035, 6, 0.01),
            ]
        ),
        rust,
        root,
    )
    dark = [
        m.drips(roots[490:900], 0.2, 1.4, 0.06, 7, 0.01),
        m.drips(roots[900:], 0.4, 4.5, 0.07, 8, 0.01),
    ]
    k.add("kolyska_krople_czarne", f.gather(dark), black, root)
    tatter = lambda s, t: (
        0.08 * np.sin(29 * t + 2 * s)
        + 0.09 * np.sin(3.3 * s)
        + 0.03 * np.sin(11 * s + 5 * t)
    )
    slab = m.loft(
        [
            (TOP - 8.4, 0.12, 0.2, 5),
            (TOP - 7.4, 0.42, 0.35, 6),
            (TOP - 5.5, 1.0, 0.45, 7),
            (TOP - 3.4, 1.5, 0.5, 8),
            (TOP - 1.4, 1.9, 0.55, 8),
            (TOP - 0.4, 2.7, 0.6, 9),
        ],
        150,
        110,
        tatter,
    )
    # the right side of the pillar stays straight, down to the end of the hammock
    wide = np.interp(
        slab.verts[:, 2],
        TOP - np.array((8.4, 7.4, 5.5, 3.4, 1.4, 0.4)),
        (0.12, 0.42, 1.0, 1.5, 1.9, 2.7),
    )
    slab.verts[:, 0] -= 2.2 + wide
    k.add("kolyska_filar", slab, black, root)
    k.add(
        "kolyska_okienko",
        m.block(0.2, 0.1, 0.9, (-2.6, -0.5, TOP - 3.4), 1.0, 0.03, 0.03),
        white,
        root,
    )
    net = k.empty("kolyska_siec", root, (3.85, 0, TOP - 0.2))
    move = lambda form: m.moved(form, (-3.85, 0, 0.2 - TOP))
    k.add(
        "kolyska_wlokna",
        move(
            f.gather(
                [fibres(UPPER, 170, 0.56, 0.026, 1), fibres(LOWER, 60, 0.18, 0.024, 2)]
            )
        ),
        white,
        net,
    )
    a, b = f.curve(UPPER[3:], 60), f.curve(LOWER, 60)

    def sack(u, v):
        i = u * 59
        low = np.stack([np.interp(i, np.arange(60), b[:, j]) for j in (0, 1)])
        high = np.stack([np.interp(i, np.arange(60), a[:, j]) for j in (0, 1)])
        x, w = low * (1 - v) + high * v
        return (
            x,
            0.75 * np.sin(np.pi * v) * np.sin(np.pi * u) ** 0.6 * -1
            + 0.04 * np.sin(40 * u + 5 * v),
            w,
        )

    k.add("kolyska_worek", move(z.sheet(sack, 90, 30)), black, net)
    a = rng.integers(8, 50, 170)
    roots = np.stack([b[a, 0], rng.uniform(-0.3, 0.3, 170), b[a, 1]], -1)
    k.add(
        "kolyska_worek_krople",
        move(m.drips(roots, 0.1, 1.0, 0.03, 8, 0.01)),
        black,
        net,
    )
    return root
