# ABOUTME: Wet grey road with yellow lines on a dam between two still waters; thin trees whose twigs join a dark cloud.
# ABOUTME: swiat_szosa_drzewa are the trees with the cloud; the road at z = 0 goes through the free middle.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kamien
import kit as k
import las
import pogoda

PATTERN = "itoito 899edd4120175b0c_5.jpg: mokra szosa z żółtymi liniami, dwie wody po bokach, chude drzewa z wachlarzem gałązek, ciemna chmura, błękitny blask na horyzoncie"
SIZE = (140.00, 347.03, 113.39)  # metres: x, y, z
PARTS = ("swiat_szosa_drzewa",)
CAMERA = ((2, -44, 8), (4, 40, 20), 27)  # place, aim, lens
LINE = [
    (10, -75, 0),
    (5, -35, 0),
    (0, 5, 0),
    (-5, 45, 0),
    (-9, 85, 1),
    (-2, 125, 5),
    (12, 165, 11),
    (24, 210, 15),
]
WAY = [
    *LINE,
    (32, 236, 6),
    (40, 262, -14),
]  # behind the last hill the road goes below the water
# distance to the road, y, height of the stem, radius, seed
TREES = ((13, 26, 24, 1.0, 1), (12, 44, 19, 0.6, 2), (13, 47, 16, 0.42, 3), (11.5, 58, 17, 0.34, 4), (12.5, 62, 18, 0.36, 5), (13, 54, 13, 0.3, 6))  # fmt: skip


def middle(y):
    return np.interp(y, [q[1] for q in LINE], [q[0] for q in LINE])


def figure():
    root = k.empty("swiat_szosa")
    rng = np.random.default_rng(8)
    k.air("#7C9CA4", 55, 200, 0.85)
    road = k.paint("swiat_szosa_asfalt", ["#3E4446", "#5C6464", "#828A86"], scale=0.22, wrinkles=0.35, rough=0.55, patches=("#6C5442", 0.3))  # fmt: skip
    paint = k.paint("swiat_szosa_linie", ["#8A6418", "#D0A02C", "#F0D460"], scale=0.9, wrinkles=0.7, rough=0.8, patches=("#5A5040", 0.3))  # fmt: skip
    earth = k.paint(
        "swiat_szosa_brzeg",
        ["#14100C", "#32281C", "#5A4A30"],
        scale=0.5,
        wrinkles=1.0,
        rough=0.95,
    )
    bark = k.paint(
        "swiat_szosa_kora",
        ["#1E1810", "#4E4230", "#8A7A54"],
        scale=0.8,
        wrinkles=1.0,
        rough=0.95,
    )

    half = 9.0
    k.add(
        "swiat_szosa_droga",
        las.ribbon(WAY, [(-half, 0.16), (0, 0.2), (half, 0.1)]),
        road,
        root,
    )
    side = k.paint(
        "swiat_szosa_pobocze",
        ["#121416", "#24282A", "#3C4040"],
        scale=0.4,
        wrinkles=1.0,
        rough=0.8,
    )
    k.add("swiat_szosa_pas", las.ribbon(WAY, [(-half - 6, 0.12), (-half, 0.16)]), side, root)  # fmt: skip
    lines = [las.ribbon(WAY, [(a - w, 0.2), (a, 0.24), (a + w, 0.2)]) for a, w in ((-half - 5.4, 0.42), (-half, 0.3), (half - 0.3, 0.2))]  # fmt: skip
    path = f.curve(np.array(WAY, float), 400)
    for i in range(12, 380, 17):
        lines.append(las.ribbon(path[i : i + 8 : 2], [(-0.2, 0.26), (0.2, 0.26)], 8))
    k.add("swiat_szosa_pasy", f.gather(lines), paint, root)
    lumps = kamien.rough(0.5, 0.3, 3)
    banks = []
    for s, wide in ((-1, half + 6), (1, half)):
        across = [
            (wide + 0.1, 0.02),
            (wide + 1.2, 0.7),
            (wide + 3.5, 0.8),
            (wide + 6.5, 0.2),
            (wide + 9, -18.0),
        ]
        if s < 0:
            across = [(-a, w) for a, w in across[::-1]]
        form = las.ribbon(WAY, across, 500)
        form.verts[:, 2] += lumps(form.verts) * (np.abs(form.c) < 0.99)
        # on the hills the foot of the bank goes farther out, down to the bottom of the water
        rows = form.verts.reshape(500, 5, 3)
        foot, edge = (rows[:, 0], rows[:, 1]) if s < 0 else (rows[:, 4], rows[:, 3])
        way = f.unit((foot - edge) * (1, 1, 0))
        foot += way * np.maximum(foot[:, 2:] + 18, 0) * 1.3
        foot[:, 2] = -18
        banks.append(form)
    # strips of driftwood along the edges
    for i in range(150):
        y = -40 + 200 * rng.random() ** 1.5
        s = rng.choice((-1, 1))
        x = middle(y) + s * (half + (6 if s < 0 else 0) + rng.uniform(0.8, 3.2))
        long, high = (
            rng.uniform(2, 6),
            np.interp(y, [q[1] for q in LINE], [q[2] for q in LINE]),
        )
        turn = np.interp(y + long, [q[1] for q in LINE], [q[0] for q in LINE]) - middle(
            y
        )
        banks.append(f.tube([(x, y, high + 0.62, 0.16), (x + turn / 2, y + long / 2, high + 0.8, 0.13), (x + turn, y + long, high + 0.4, 0.05)], 8, 5))  # fmt: skip
    k.add("swiat_szosa_nabrzeza", f.gather(banks), earth, root)

    trees, wood, twigs = k.empty("swiat_szosa_drzewa", root), [], []
    for d, y, high, r, seed in TREES:
        x = middle(y) + d
        lean = (rng.uniform(0.5, 2.0), 0)
        wood.append(
            las.trunk((x, y, -1.0), high, r, lean, 1.9, 0.2, 1.4, seed, 60, 14, 0.6)
        )
        top = np.array((x + lean[0], y, high - 1.3))
        for s in (-1, 1):
            form, tips = las.crown(
                top,
                (0.42 * s, 0, 1),
                0.36 * high,
                0.45 * r,
                5,
                3,
                0.26,
                0.5,
                10 * seed + s,
                0.07,
            )
            wood.append(form)
            ends = np.array([q for q, _ in tips])
            ways = np.array([w for _, w in tips])
            ends, ways = np.repeat(ends, 13, 0), np.repeat(ways, 13, 0)
            ways = ways + rng.normal(0, 0.22, ways.shape) + (0, 0, 0.25)
            twigs.append(czesci.hairs(ends, ways, rng.uniform(4, 13, len(ends)), np.full(len(ends), 0.035), (0, 0, 0), 0.03, 5, 3, seed))  # fmt: skip
        n = 90  # dry twigs on the stem
        t = rng.uniform(0.05, 0.9, n)
        roots = np.stack([x + lean[0] * t**1.4, y + 0 * t, high * t], -1)
        twigs.append(czesci.hairs(roots, rng.normal(0, 1, (n, 3)) + (0, 0, 0.6), rng.uniform(0.6, 2.2, n) * (0.5 + r), np.full(n, 0.04), (0, 0, 0.2), 0.05, 5, 3, seed + 40))  # fmt: skip
    for i in range(22):  # far trees along the bend
        y = 88 + 110 * rng.random()
        x = middle(y) + rng.choice((-1, 1)) * rng.uniform(11, 22)
        base = np.interp(y, [q[1] for q in LINE], [q[2] for q in LINE])
        high = rng.uniform(9, 17)
        sway = rng.normal(0, 1.2)
        wood.append(
            las.trunk(
                (x, y, base - 1),
                high,
                0.3,
                (sway, 0),
                1.6,
                0.1,
                1,
                60 + i,
                12,
                6,
            )
        )
        n = 70
        t = rng.uniform(0.5, 0.97, n)
        roots = np.stack([x + sway * t**1.4, y + 0 * t, base - 1 + high * t], -1)
        ways = np.stack([rng.normal(0, 0.33, n), rng.normal(0, 0.2, n), np.ones(n)], -1)
        twigs.append(czesci.hairs(roots, ways, rng.uniform(3, 8, n), np.full(n, 0.06), (0, 0, 0), 0.03, 5, 3, i))  # fmt: skip
    k.add("swiat_szosa_pnie", f.gather(wood), bark, trees)
    k.add("swiat_szosa_galazki", f.gather(twigs), bark, trees)
    k.air()
    # the dark cloud: soft balls that hide the ends of the twigs
    cloud = k.haze("swiat_szosa_chmura", "#1C1712")
    for i, (x, y, w, r) in enumerate(((14, 62, 62, 25), (2, 72, 66, 24), (28, 58, 64, 24), (-12, 84, 72, 22), (16, 70, 48, 15), (40, 70, 72, 22), (13, 63, 40, 11), (13, 61, 33, 7), (-34, 80, 78, 22), (62, 74, 80, 22))):  # fmt: skip
        o = k.add(f"swiat_szosa_klab_{i}", f.ball((r, 0.5 * r, 0.7 * r), steps=40, sides=48), cloud, trees, loc=(x, y, w))  # fmt: skip
        o.color[3] = 0.45 if w < 45 else 0.8
    return root


def mood(scroll=None, light=1.0):
    """Sky, water and light. scroll: speed of the water. light: 0 is night."""
    pogoda.weather(
        [(0, "#7CA0AC"), (0.03, "#98C8D4"), (0.09, "#6C8488"), (0.35, "#4A5452"), (0.7, "#2C2822")],
        "#7C98A0", 0.4, ["#2C4048", "#4A6468", "#6C8A8C"], scroll, light,
        near=45, end=190, dunes=0.0, bump=0.12, streaks=0.15,
    )  # fmt: skip
    k.lamp("glow", (-30, 120, 24), (0, 10, 2), 42000 * light, "#A8E0F0", 24)
    k.lamp("left", (-36, -34, 34), (8, 20, 12), 42000 * light, "#FFE4B0", 10)
    k.lamp("low", (22, -40, 12), (6, 10, 0), 9000 * light, "#FFB468", 8)
