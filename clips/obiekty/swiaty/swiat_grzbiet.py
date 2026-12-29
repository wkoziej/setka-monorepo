# ABOUTME: Sand ridge with a road of split logs and coloured stones; trees with fans of red twigs against a two-colour sky.
# ABOUTME: swiat_grzbiet_liscie are the twigs that the wind can move; the road is flat at z = 0 in the free middle.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kamien
import kit as k
import las
import mechanika
import pogoda
import zielnik as z

PATTERN = "itoito 442ed7597b6d52ff_0.jpg: droga z polan i barwnych kamieni skręca na grzbiet, piaskowy stok z lewej, drzewa z rudymi wachlarzami, brama z koron, niebo od pomarańczu do błękitu"
SIZE = (200.00, 200.00, 124.79)  # metres: x, y, z
PARTS = ("swiat_grzbiet_liscie",)
CAMERA = ((1, -44, 10), (1, 34, 14), 22)  # place, aim, lens
LINE = [(-9, -72, 0), (-5, -44, 0), (1, -18, 0), (5, 6, 0), (6, 28, 0.6), (3, 48, 3), (4, 68, 6), (12, 92, 8), (16, 120, 8)]  # fmt: skip
HALF = 7.0
TINTS = {
    "zolty": ["#6A5428", "#AC8A44", "#D0BC7C"],
    "turkus": ["#244C50", "#4C8488", "#90B8B0"],
    "ruda": ["#54241A", "#944426", "#BC7850"],
    "granat": ["#1C2C5C", "#3458A0", "#7C9CD0"],
}


def road(y):
    """Middle and height of the road."""
    p = f.curve(np.array(LINE, float), 200)
    return np.interp(y, p[:, 1], p[:, 0]), np.interp(y, p[:, 1], p[:, 2])


def ground(x, y):
    """Left: a round dune beside the road that falls away; right: a flat shoulder and a slope."""
    middle, base = road(y)
    far = x - middle
    dune = 5.2 * np.exp(-(((far + 24) / 11) ** 2)) * np.clip((y + 26) / 40, 0.12, 1)
    left = dune - 0.045 * np.maximum(-far - 26, 0) ** 1.6
    right = -0.4 - 0.035 * np.maximum(far - 22, 0) ** 1.7
    return (
        base
        - 0.15
        + np.where(far < 0, left, right)
        + 0.12 * np.sin(0.5 * x + 0.8 * np.sin(0.3 * y))
    )


def figure():
    root = k.empty("swiat_grzbiet")
    rng = np.random.default_rng(14)
    k.air("#7894B8", 60, 200, 0.85)
    sand = k.paint("swiat_grzbiet_piasek", ["#3E2A1C", "#7C5232", "#B07848"], scale=0.13, wrinkles=0.8, rough=0.95, patches=("#54504C", 0.2))  # fmt: skip
    wood = k.paint("swiat_grzbiet_polana", ["#2E1C14", "#7A5238", "#C09468"], scale=0.7, wrinkles=1.0, rough=0.95, ribs=0.5, rib_rate=6)  # fmt: skip
    bark = k.paint(
        "swiat_grzbiet_kora",
        ["#120C0A", "#30201A", "#5C4030"],
        scale=0.5,
        wrinkles=1.0,
        rough=0.95,
    )
    leaf = k.paint(
        "swiat_grzbiet_lisc",
        ["#5A1E12", "#B04820", "#E07C3C"],
        scale=0.12,
        wrinkles=0.4,
        rough=0.9,
    )
    looks = {
        q: k.paint(f"swiat_grzbiet_{q}", c, scale=0.8, wrinkles=0.7, rough=0.7)
        for q, c in TINTS.items()
    }

    sheet = z.sheet(
        lambda u, v: (200 * u - 100, 200 * v - 75, ground(200 * u - 100, 200 * v - 75)),
        260,
        260,
    )
    k.add("swiat_grzbiet_ziemia", sheet, sand, root)
    line = f.curve(np.array(LINE, float), 500)
    right = las.side_of(line)
    way = np.concatenate(
        [[0], np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]
    )
    logs, stones, at = [[], []], {q: [] for q in TINTS}, 0.0
    names = list(TINTS)
    while at < way[-1] - 3:
        i = np.searchsorted(way, at)
        q, r = line[i], rng.uniform(0.28, 0.62)
        a = -HALF - rng.uniform(-0.8, 1.6)
        end = HALF + rng.uniform(-0.8, 1.6)
        if rng.random() < 0.5:  # a short log leaves space for stones
            if rng.random() < 0.5:
                a = rng.uniform(-1, 3)
            else:
                end = rng.uniform(-3, 1)
        b0, b1 = q + right[i] * a, q + right[i] * end
        tilt = rng.normal(0, 0.25)
        logs[rng.integers(2)].append(f.tube([(b0[0], b0[1] - tilt, b0[2] + 0.02, r), (*(0.5 * b0 + 0.5 * b1)[:2], q[2] + 0.02, 1.05 * r), (b1[0], b1[1] + tilt, b1[2] + 0.02, 0.9 * r)], 14, 9, relief=f.folds(0.9, 0.16, int(at * 10))))  # fmt: skip
        for _ in range(11 if q[1] < 40 else 5):
            size = (0.12 + 0.3 * rng.random() ** 2) * np.array(
                (rng.uniform(1, 1.8), 0.9, 0.7)
            )
            place = (
                q + right[i] * rng.uniform(-HALF, HALF) + (0, rng.normal(0, 0.5), 0.3)
            )
            form = f.ball(size, tuple(place), 7, 9)
            stones[names[rng.choice(4, p=(0.25, 0.3, 0.3, 0.15))]].append(form)
        at += 1.7 * r
    grey = k.paint(
        "swiat_grzbiet_polana_jasne",
        ["#4A3A30", "#94806A", "#CCB898"],
        scale=0.7,
        wrinkles=1.0,
        rough=0.95,
        ribs=0.5,
        rib_rate=6,
    )
    for name, forms, look in (("droga", logs[0], wood), ("droga_jasna", logs[1], grey)):
        k.add(f"swiat_grzbiet_{name}", f.gather(forms), look, root)
    for i, (x, y, s, tint) in enumerate(((-4.6, -14, 2.1, "zolty"), (4.4, -11, 2.2, "zolty"), (-4.4, -3, 1.9, "zolty"), (4.9, -17, 1.5, "turkus"), (4.6, 1, 1.7, "turkus"), (-4.9, -18, 1.2, "ruda"), (4.4, 14, 1.4, "zolty"), (-4.2, 12, 1.3, "granat"))):  # fmt: skip
        middle, base = road(y)
        form = mechanika.block(
            2 * s, 1.25 * s, 0.8 * s, (0, 0, -0.2 * s), 0.94, 0.12, 0.2
        )
        form.verts *= (1 + kamien.rough(1.2, 0.05, 30 + i)(form.verts))[:, None]
        form = f.turned(form, rng.uniform(-25, 25), 2)
        stones[tint].append(
            f.Shape(
                form.verts + (middle + x, y, base + 0.3), form.faces, form.s, form.c
            )
        )
    for tint, forms in stones.items():
        k.add(f"swiat_grzbiet_kamienie_{tint}", f.gather(forms), looks[tint], root)

    trunks, leaves = [], []
    # x, y, height of the stem, radius, lean, first length of the branches, side of the crown
    for i, (x, y, high, r, lean, long, side) in enumerate(((-22, 24, 20, 0.8, 7, 9, 0.0), (-13, 32, 13, 1.1, -1, 10, -0.2), (-9.5, 30, 18, 1.9, 0.5, 12, 0.25), (7, 78, 18, 1.3, 2, 6, 0.0), (28, 44, 21, 2.4, -1, 11, -0.5), (33, 46, 30, 3.4, 0, 9, -0.2))):  # fmt: skip
        around = np.linspace(0, f.TAU, 24)
        low = float(
            np.min(ground(x + 2.7 * r * np.cos(around), y + 2.7 * r * np.sin(around)))
        )
        foot = np.array((x, y, low - 0.5))
        high = high * (1.0 if i == 3 else 0.82) + float(ground(x, y)) - low
        trunks.append(
            las.trunk(foot, high, r, (lean, 0), 2.6, 0.18, 0.9, i, 60, 24, 0.42)
        )
        top = foot + (lean, 0, high - 0.5)
        count = 5 if i != 3 else 2
        for j in range(count):  # an even fan of about 140 degrees
            a = side + (2.4 * j / (count - 1) - 1.2 if count > 2 else j - 0.5)
            turn = (np.sin(a), rng.normal(0, 0.25), 0.25 + np.cos(a))
            form, tips = las.crown(
                top - (0, 0, 0.5 * j),
                turn,
                long,
                0.44 * r,
                5 if i == 3 else 4,
                3,
                0.36,
                0.22,
                7 * i + j,
                0.09,
            )
            trunks.append(form)
            if i == 3:
                continue
            ends, ways = np.array([q for q, _ in tips]), np.array([w for _, w in tips])
            ends, ways = np.repeat(ends, 30, 0), np.repeat(ways, 30, 0)
            m = len(ends)
            ends = ends + rng.normal(0, 1.0, ends.shape)
            leaves.append(czesci.hairs(ends, ways + rng.normal(0, 0.32, ways.shape), rng.uniform(1.5, 5.0, m), np.full(m, 0.1), (0, 0, 0), 0.03, 4, 3, i))  # fmt: skip
    for x, y, high in ((22, 104, 17), (30, 112, 9), (38, 100, 13)):  # far thorns
        trunks.append(
            las.trunk(
                (x, y, float(ground(x, y)) - 1),
                high,
                0.9,
                (1, 0),
                3,
                0.1,
                0.8,
                int(x),
                20,
                10,
                0.05,
            )
        )
    k.add("swiat_grzbiet_pnie", f.gather(trunks), bark, root)
    k.add("swiat_grzbiet_liscie", f.gather(leaves), leaf, root)
    k.air()
    return root


def mood(scroll=None, light=1.0):
    """Sky and light; the ridge is the only ground. scroll: not used. light: 0 is night."""
    stops = [(-0.5, "#5C6484"), (-0.1, "#7C8CAC"), (0.03, "#6CC0E4"), (0.16, "#74A0C0"), (0.23, "#9088A0"), (0.4, "#C87C5C")]  # fmt: skip
    k.sky(
        [(q, pogoda.dim(c, light)) for q, c in stops],
        fill="#8C98B4",
        fill_strength=0.42 * light,
    )
    k.lamp("warm", (-60, -24, 44), (-10, 24, 6), 80000 * light, "#FFB078", 16)
    k.lamp("blue", (30, 110, 40), (6, 40, 6), 80000 * light, "#90D0FF", 22)
    k.lamp("front", (14, -48, 28), (0, -6, 0), 26000 * light, "#FFE8CC", 10)
