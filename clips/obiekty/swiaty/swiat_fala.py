# ABOUTME: Orange wall of leaves that curls over a wet winding road like a wave; dark fields and a pale green sky.
# ABOUTME: swiat_fala_wlosie are the scales at the edge of the wave; the road at z = 0 goes through the free middle.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import las
import pogoda
import zielnik as z

PATTERN = "itoito 899edd4120175b0c_6.jpg: pomarańczowa fala z liści nad drogą, ciemne pręgi, kręta szara droga z pomarańczowymi pasami, czarno-bordowe pola, zielonkawe niebo"
SIZE = (220.40, 254.38, 66.76)  # metres: x, y, z
PARTS = ("swiat_fala_wlosie",)
CAMERA = ((2, -44, 10), (-3, 30, 17), 25)  # place, aim, lens
LINE = [(9, -75, 0), (7, -40, 0), (3, -5, 0), (-4, 30, 0), (-7, 55, 0), (2, 80, 0), (16, 100, 0), (10, 130, 0), (30, 175, 0)]  # fmt: skip


def wave(u, v):
    """u: along the road (0 near); v: from the foot (0) up and over to the edge (1)."""
    y = -52 + 150 * u
    foot = -31 + 9 * np.sin(2.2 * u) + 3 * np.sin(6 * u)
    big = 1 - 0.74 * u**1.25
    turn = np.pi * 0.68 * v  # half of a turn: up, then over the road
    x = foot + big * (30 * (1 - np.cos(turn)) * v**0.6 - 5 * np.sin(np.pi * v))
    w = (
        big
        * (
            66 * np.sin(np.minimum(0.93 * turn, np.pi / 2)) ** 0.9
            - 9 * np.maximum(v - 0.8, 0)
        )
        - 0.5
    )
    ripple = 0.5 * np.sin(60 * u + 7 * np.sin(4 * v)) + 0.35 * np.sin(23 * u + 5 * v)
    return x + ripple, y + 14 * v**2, w


def figure():
    root = k.empty("swiat_fala")
    rng = np.random.default_rng(9)
    k.air("#9CA894", 65, 220, 0.85)
    leaf = k.paint("swiat_fala_liscie", ["#2A120C", "#7C340E", "#C06414"], scale=0.3, wrinkles=1.0, rough=0.9, patches=("#1C1A1C", 0.24), low=("#0E1214", 1.0, 24.0))  # fmt: skip
    dark = k.paint(
        "swiat_fala_pregi",
        ["#120C0C", "#2A1410", "#5C2814"],
        scale=0.4,
        wrinkles=0.9,
        rough=0.95,
    )
    scale = k.paint(
        "swiat_fala_luski",
        ["#5A2A14", "#A85A24", "#8C8C84"],
        scale=0.25,
        wrinkles=0.6,
        rough=0.9,
    )
    road = k.paint("swiat_fala_droga", ["#5C605C", "#8A8E88", "#B4B8AC"], scale=0.35, wrinkles=0.9, rough=0.6, patches=("#7A4430", 0.22))  # fmt: skip
    paint = k.paint("swiat_fala_pasy", ["#8A3E0C", "#D87818", "#F0A838"], scale=0.7, wrinkles=0.9, rough=0.85, patches=("#6C6858", 0.25))  # fmt: skip
    rim = k.paint(
        "swiat_fala_brzeg",
        ["#3A120C", "#7A2C1A", "#A84E2C"],
        scale=0.5,
        wrinkles=0.9,
        rough=0.95,
    )
    field = k.paint(
        "swiat_fala_pola",
        ["#080406", "#1A080C", "#4C1018"],
        scale=0.12,
        wrinkles=0.8,
        rough=0.95,
    )

    k.add("swiat_fala_sciana", z.sheet(wave, 420, 130), leaf, root)
    # dark ribs that run up the wave
    ribs = []
    for i in range(100):
        main = i < 34  # a dense band that runs from the ground to the edge
        u = rng.normal(0.5, 0.022) if main else rng.uniform(0.02, 0.98)
        v0 = 0.0 if main else rng.uniform(0.0, 0.25)
        v = np.linspace(v0, 0.95 if main else v0 + rng.uniform(0.3, 0.7), 14)
        x, y, w = wave(u + 0.02 * np.sin(5 * v), np.minimum(v, 0.99))
        r = rng.uniform(0.07, 0.3) * np.sin(np.linspace(0.3, 3.0, 14))
        ribs.append(
            f.tube(
                np.stack(
                    [x + 0.25 * np.cos(2 * v), y, w - 0.3 * np.sin(1.5 * v), r], -1
                ),
                40,
                6,
                relief=f.folds(1.2, 0.4, i),
            )
        )
    k.add("swiat_fala_zebra", f.gather(ribs), dark, root)
    n = 15000  # scales, most of them near the edge
    u, v = rng.random(n), 1 - 0.6 * rng.random(n) ** 1.6
    roots = np.stack(wave(u, v), -1)
    ways = np.stack(wave(u, np.minimum(v + 0.02, 1.02)), -1) - roots
    ways = f.unit(ways) + rng.normal(0, 0.22, (n, 3)) + (0.15, -0.1, -0.1)
    k.add("swiat_fala_wlosie", czesci.hairs(roots, ways, rng.uniform(1.0, 3.6, n) * (1.2 - 0.5 * u), np.full(n, 0.16), (0, 0, -0.35), 0.03, 5, 4, 2), scale, root)  # fmt: skip
    m = 5200  # short dark strokes on the whole wall
    u, v = rng.random(m), rng.random(m) ** 0.8
    roots = np.stack(wave(u, v), -1) + (0.15, 0, 0)
    ways = np.stack(wave(u, np.minimum(v + 0.02, 1.02)), -1) + (0.15, 0, 0) - roots
    k.add("swiat_fala_kreski", czesci.hairs(roots, ways, rng.uniform(0.6, 2.6, m), np.full(m, 0.09), (0, 0, 0), 0.02, 4, 4, 5), dark, root)  # fmt: skip
    stems = []  # thin pale trunks in the dark at the near end
    for i in range(34):
        u = rng.uniform(0.0, 0.34)
        v = np.linspace(0, rng.uniform(0.3, 0.55), 6)
        x, y, w = wave(np.full(6, u), v)
        stems.append(
            f.tube(
                np.stack([x + 0.5, y, w, np.linspace(0.13, 0.04, 6)], -1),
                26,
                6,
                relief=f.folds(1.2, 0.3, i),
            )
        )
    pale = k.paint(
        "swiat_fala_pnie", ["#24140F", "#543022", "#7C4E36"], scale=0.6, rough=0.9
    )
    k.add("swiat_fala_lodygi", f.gather(stems), pale, root)
    n = 5000  # litter and roots at the foot of the wall
    u = rng.random(n)
    x, y, w = wave(u, np.zeros(n))
    roots = np.stack([x + rng.uniform(-0.5, 3.5, n), y, np.full(n, -0.1)], -1)
    ways = np.stack(
        [np.full(n, 0.7), rng.normal(0, 0.7, n), rng.uniform(0.2, 1.3, n)], -1
    )
    k.add(
        "swiat_fala_sciolka",
        czesci.hairs(
            roots,
            ways,
            rng.uniform(0.6, 2.4, n),
            np.full(n, 0.1),
            (0, 0, -0.5),
            0.05,
            4,
            4,
            6,
        ),
        dark,
        root,
    )
    top = [float(q) for q in np.ravel(wave(np.array(0.62), np.array(0.42)))]
    pole = [
        (-19.5, 42, -0.3, 0.6),
        (0.5 * (top[0] - 19.5) + 1.2, 0.5 * (top[1] + 42), 0.5 * top[2], 0.45),
        (*top, 0.25),
    ]
    k.add(
        "swiat_fala_slup",
        f.tube(pole, 60, 12, relief=f.folds(1.5, 0.25, 2)),
        dark,
        root,
    )

    half = 8.5
    k.add(
        "swiat_fala_szosa",
        las.ribbon(LINE, [(-half, 0.05), (0, 0.2), (half, 0.05)], 400),
        road,
        root,
    )
    marks = [las.ribbon(LINE, [(a - w, 0.2), (a + w, 0.2)], 400) for a, w in ((-1.9, 0.75), (0.2, 0.4), (3.0, 0.14), (5.2, 0.12))]  # fmt: skip
    k.add("swiat_fala_linie", f.gather(marks), paint, root)
    edges = [las.ribbon(LINE, [(s * half + q, w) for q, w in ((-0.9, 0.02), (-0.4, 0.55), (0.5, 0.6), (1.2, 0.0))], 400) for s in (-1, 1)]  # fmt: skip
    k.add("swiat_fala_krawedz", f.gather(edges), rim, root)
    x = lambda y: np.interp(y, [q[1] for q in LINE], [q[0] for q in LINE])

    def hill(u, v):
        y = -60 + 230 * v
        far = 150 * u
        w = (5.5 * np.sin(np.clip(far / 60, 0, 1) * np.pi / 2) + 0.03 * far) * (
            0.75 + 0.25 * np.sin(0.05 * y + 1)
        )
        return x(y) + half + 1.0 + far, y, w + 0.12 * np.sin(1.3 * far + 0.4 * y)

    k.add("swiat_fala_wzgorze", z.sheet(hill, 90, 160), field, root)
    k.air()
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, "#8C9890"), (0.08, "#A8AE8C"), (0.3, "#98AC9C"), (0.7, "#80988E")],
        "#94A494", 0.42, ["#120A0C", "#2A1012", "#4A1A18"], scroll, light,
        near=60, end=220, dunes=0.3, bump=0.08,
    )  # fmt: skip
    k.lamp("sky", (50, 10, 60), (-16, 20, 20), 90000 * light, "#F4F0C8", 20)
    k.lamp("under", (10, -30, 6), (-20, 20, 26), 9000 * light, "#FFA850", 10)
    k.lamp("road", (6, -46, 24), (2, 10, 0), 16000 * light, "#E0ECE4", 10)
