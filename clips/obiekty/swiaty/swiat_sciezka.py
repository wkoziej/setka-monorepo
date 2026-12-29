# ABOUTME: Ridge of rusty moss with a winding path of pale stones, bare trees and a violet mist on both sides.
# ABOUTME: The path is flat at z = 0 in the free middle and climbs behind it; the mist hides the depth, so `scroll` does nothing.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kamienie
import kit as k
import las
import pogoda
import zielnik as z

PATTERN = "itoito ff2dc4f9484a0195_0.jpg: kręta ścieżka z jasnych kamieni na grzbiecie z rudego mchu, ogromny pień z lewej, nagie drzewa, różowo-fioletowo-błękitna mgła"
SIZE = (190.00, 230.00, 169.33)  # metres: x, y, z
PARTS = ("swiat_sciezka_mech",)
CAMERA = ((3, -44, 11), (0, 34, 13), 27)  # place, aim, lens
LINE = [(12, -72, 0), (10, -46, 0), (3, -22, 0), (0, 4, 0), (-3, 26, 0.6), (2, 46, 3), (9, 64, 6.5), (4, 84, 10), (-4, 106, 12.5), (4, 140, 14)]  # fmt: skip
HALF = 6.0


def road(y):
    """Middle and height of the path."""
    p = f.curve(np.array(LINE, float), 200)
    return np.interp(y, p[:, 1], p[:, 0]), np.interp(y, p[:, 1], p[:, 2])


def ground(x, y):
    """Height of the ridge: a flat top, a round shoulder, then a steep fall into the mist."""
    middle, base = road(y)
    far = np.abs(x - middle)
    left = x < middle
    edge = np.where(left, 25 + 5 * np.sin(0.06 * y), 11 + 2 * np.sin(0.08 * y + 2))
    moss = np.clip((far - HALF) / 3, 0, 1)
    knolls = 0.9 * np.abs(np.sin(0.21 * y + 0.1 * x)) + 0.5 * np.sin(
        0.33 * x - 0.13 * y
    )
    fall = np.maximum(far - edge, 0)
    drop = np.where(left, 0.055, 0.17) * fall**1.75
    return base - 0.1 + moss * (0.7 + knolls) - np.minimum(drop, 60)


def figure():
    root = k.empty("swiat_sciezka")
    rng = np.random.default_rng(12)
    k.air("#A898B0", 50, 190, 0.92)
    soil = k.paint(
        "swiat_sciezka_ziemia",
        ["#1C0C08", "#4A2410", "#7E4018"],
        scale=0.3,
        wrinkles=1.0,
        rough=0.95,
    )
    moss = k.paint(
        "swiat_sciezka_mech",
        ["#3A160A", "#8A3C12", "#C87028"],
        scale=0.12,
        wrinkles=0.4,
        rough=0.95,
    )
    bark = k.paint(
        "swiat_sciezka_kora",
        ["#14100E", "#382A1E", "#6A4A2C"],
        scale=0.45,
        wrinkles=1.0,
        rough=0.95,
    )
    pale = k.paint("swiat_sciezka_kamien", ["#7A6250", "#C0A488", "#ECD8BC"], scale=0.45, wrinkles=0.8, rough=0.85, patches=("#8C5A4A", 0.15))  # fmt: skip
    blue = k.paint(
        "swiat_sciezka_szkielko",
        ["#16405C", "#2C88B0", "#74C8D8"],
        scale=0.8,
        rough=0.3,
        coat=0.5,
    )

    sheet = z.sheet(
        lambda u, v: (190 * u - 95, 230 * v - 75, ground(190 * u - 95, 230 * v - 75)),
        300,
        300,
    )
    k.add("swiat_sciezka_grzbiet", sheet, soil, root)
    stones = las.paving(LINE, HALF - 0.2, 1.15, seed=5, flat=0.34, gap=0.94)
    k.add("swiat_sciezka_bruk", stones, pale, root)
    big, gems = [], []
    for i in range(26):  # large stones near the viewer
        y = -14 + 34 * rng.random() ** 1.3
        middle, base = road(y)

        size = rng.uniform(0.8, 2.2) * np.array((1, 0.8, 0.45))
        form = kamienie.stone(size, 60 + i)
        place = (
            middle + rng.choice((-1, 1)) * rng.uniform(0.6, 1.0) * HALF,
            y,
            base + 0.12,
        )
        (gems if i % 9 == 0 else big).append(f.Shape(form.verts * (0.55 if i % 9 == 0 else 1) + place, form.faces, form.s, form.c))  # fmt: skip
    k.add("swiat_sciezka_glazy", f.gather(big), pale, root)

    pebbles = []
    for _ in range(320):
        y = -16 + 60 * rng.random() ** 1.4
        middle, base = road(y)
        q = rng.uniform(0.12, 0.34)
        x = middle + rng.uniform(-1.05, 1.05) * HALF
        (gems if rng.random() < 0.1 else pebbles).append(
            f.ball((q * rng.uniform(1, 1.6), q, 0.7 * q), (x, y, base + 0.32), 6, 9)
        )
    k.add("swiat_sciezka_kamyki", f.gather(pebbles), pale, root)
    k.add("swiat_sciezka_szkielka", f.gather(gems), blue, root)

    n = 22000
    y = -46 + 150 * rng.random(n) ** 1.35
    middle, _ = road(y)
    side = rng.choice((-1, 1), n)
    x = middle + side * (HALF - 0.4 + 34 * rng.random(n) ** 1.5)
    roots = np.stack([x, y, ground(x, y) - 0.1], -1)
    ways = np.stack(
        [
            0.9 * side + rng.normal(0, 0.25, n),
            -0.35 + rng.normal(0, 0.25, n),
            np.full(n, 0.75),
        ],
        -1,
    )
    long = rng.uniform(1.1, 3.0, n)
    k.add("swiat_sciezka_mech", czesci.hairs(roots, ways, long, np.full(n, 0.085), (0, -0.2, -0.75), 0.02, 4, 3, 7), moss, root)  # fmt: skip

    trunks, twigs = [], []
    for i, (dx, dy, r) in enumerate(
        ((0, 0, 3.4), (5.5, 1, 3.0), (-4.5, 2, 2.5), (9.5, 3, 2.0), (2.5, -2.4, 2.2))
    ):
        x, y = -34 + dx, 28 + dy
        trunks.append(las.trunk((x, y, float(ground(x, y)) - 2), 80, r, (-7 + 0.5 * dx, 2), 2.7, 0.16, 0.5, i, 70, 34, 0.8))  # fmt: skip
    for i in range(60):
        near = i < 16
        y = rng.uniform(18, 72) if near else rng.uniform(70, 150)
        middle, _ = road(y)
        s = 1 if rng.random() < 0.62 else -1
        x = middle + s * (rng.uniform(13, 34) if near else rng.uniform(9, 62))
        if s < 0 and y < 60 and x < -18:
            x -= 26
        high, r = rng.uniform(62, 90), rng.uniform(0.55, 1.2)
        lean = (rng.normal(-1, 4), 0)
        foot = (x, y, float(ground(x, y)) - 1)
        trunks.append(
            las.trunk(foot, high, r, lean, 2.3, 0.14, 0.8, 20 + i, 30, 12, 0.08)
        )
        m = 26
        t = rng.uniform(0.45, 1.0, m)
        roots = np.stack(
            [foot[0] + lean[0] * t**1.4, y + 0 * t, foot[2] + high * t], -1
        )
        ways = np.stack(
            [rng.normal(0, 1, m), rng.normal(0, 0.6, m), np.full(m, 0.75)], -1
        )
        twigs.append(
            czesci.hairs(
                roots,
                ways,
                rng.uniform(4, 11, m),
                np.full(m, 0.13),
                (0, 0, 0.25),
                0.05,
                7,
                4,
                i,
            )
        )
    k.add("swiat_sciezka_pnie", f.gather(trunks), bark, root)
    k.add("swiat_sciezka_galezie", f.gather(twigs), bark, root)
    k.air()
    return root


def mood(scroll=None, light=1.0):
    """Sky and light; the ridge is the only ground. scroll: not used. light: 0 is night."""
    stops = [(-0.6, "#48649C"), (-0.15, "#7C90C4"), (0.0, "#D8C4C8"), (0.14, "#F0E0D8"), (0.34, "#B48CA4"), (0.7, "#7C4458")]  # fmt: skip
    k.sky(
        [(q, pogoda.dim(c, light)) for q, c in stops],
        fill="#A898B4",
        fill_strength=0.45 * light,
    )
    k.lamp("back", (6, 130, 50), (0, 30, 4), 90000 * light, "#FFE8DC", 24)
    k.lamp("rose", (-60, -20, 40), (-14, 20, 4), 50000 * light, "#FF9C84", 16)
    k.lamp("blue", (56, 20, 34), (10, 30, 4), 42000 * light, "#90ACF0", 16)
    k.lamp("front", (12, -48, 26), (4, -4, 0), 24000 * light, "#FFE8C8", 10)
