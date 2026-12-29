# ABOUTME: Evening grove: an arch of thick boughs with hanging glass lanterns, round leaves at its foot, grass behind it.
# ABOUTME: Each swiat_gaj_lampa_<n>_wahadlo swings from the bough; swiat_gaj_ognik is a will-o'-the-wisp in the grass.
import zaplecze  # noqa: F401
import numpy as np

import banka
import czesci
import forma as f
import kit as k
import pogoda
import zielnik as z

PATTERN = "organic inside light buble_1.jpg: łuk z konarów, wiszące szklane lampy, okrągłe liście przy ziemi, zamglona trawa"
SIZE = (181.19, 117.62, 78.13)  # metres: x, y, z
LAMPS = (  # x, y, height of the ball, height of the bough, scale, look, disc
    (-9, 21, 8.5, 28.5, 2.3, "bursztyn", True),
    (8, 21, 20.5, 30, 2.3, "zielen", False),
    (-16, 32, 13.5, 44, 1.9, "zielen", False),
    (-1, 38, 18, 46, 1.8, "roza", False),
    (15.5, 27, 14.5, 38, 1.9, "bursztyn", True),
    (22, 31, 14, 40, 1.7, "bursztyn", False),
)
PARTS = (
    *(f"swiat_gaj_lampa_{i}_wahadlo" for i in range(len(LAMPS))),
    "swiat_gaj_ognik",
)
CAMERA = ((0, -40, 9), (0, 20, 15), 35)  # place, aim, lens
BOUGHS = (
    [(-29, 22, -1, 5.6), (-26.5, 22, 5, 4.2), (-26, 22, 14, 3.6), (-27, 22, 24, 3.6), (-30, 22, 36, 3.2), (-34, 22, 48, 2.6)],
    [(-26, 22, 19, 2.6), (-20, 22, 27, 2.3), (-10, 21.5, 31, 2.0), (0, 21, 33, 1.9), (10, 21, 32.5, 1.8), (20, 22, 29, 2.0), (28, 23, 21, 2.4)],
    [(-26, 23, 22, 2.2), (-17, 25, 31, 1.8), (-5, 27, 36, 1.6), (6, 28, 42, 1.2)],
    [(32, 24, -1, 5.0), (30, 24, 6, 3.6), (30, 24, 18, 3.2), (32, 24, 32, 3.0), (30, 24, 48, 2.6)],
    [(22, 18, -1, 1.5), (22.5, 18, 8, 0.95), (22, 18, 18, 0.9), (23, 19, 27, 0.9), (22, 20, 44, 0.8)],
    [(-4, 38, 40, 1.4), (8, 36, 36, 1.5), (20, 33, 33, 1.7), (31, 26, 27, 2.0)],
)  # fmt: skip


def bush(rng, x, y, wide, high, count):
    """Heap of round leaves that look at the viewer and at the sky."""
    out = []
    for i in range(count):
        a, q = rng.uniform(0, f.TAU), rng.random() ** 0.5
        h = high * (1 - q**2) * rng.uniform(0.5, 1.0)
        place = (x + wide * q * np.cos(a), y + 0.4 * wide * q * np.sin(a), h)
        way = (np.cos(a) + rng.normal(0, 0.4), 0.6 * np.sin(a), rng.uniform(0.1, 0.9))
        size = rng.uniform(1.3, 2.9)
        form = z.leaf(
            size, 1.05 * size, 0.2, 0.22, 0.45, 0.05, int(rng.integers(9999)), 12, 9
        )
        out.append(z.aim(form, place, way, (rng.uniform(-0.4, 0.4), -1, 0.8)))
    return f.gather(out)


def figure():
    root = k.empty("swiat_gaj")
    rng = np.random.default_rng(8)
    bark = k.paint("swiat_gaj_kora", ["#3A2A1C", "#74593F", "#AC9070"], scale=0.35, wrinkles=1.0, ribs=0.35, rib_rate=1.6, bands=0.7, rough=0.95)  # fmt: skip
    boughs = [
        f.tube(q, 120, 40, relief=f.folds(0.35, 0.05, i)) for i, q in enumerate(BOUGHS)
    ]
    k.add("swiat_gaj_konary", f.gather(boughs), bark, root)
    far = k.paint(
        "swiat_gaj_dalekie_pnie",
        ["#2E2A16", "#4E4624", "#6E6236"],
        scale=0.3,
        bands=0.5,
    )
    trunks = []
    for i in range(34):
        y = rng.uniform(55, 130)
        x = rng.uniform(-0.75, 0.75) * (y + 40)
        r = rng.uniform(0.7, 1.9)
        trunks.append(f.tube([(x, y, -1, 1.4 * r), (x + rng.normal(0, 1), y, 20, r), (x + rng.normal(0, 3), y, 70, 0.8 * r)], 24, 14))  # fmt: skip
    k.add("swiat_gaj_pnie", f.gather(trunks), far, root)
    green = z.leaf_paint(
        "swiat_gaj_liscie", ["#26300E", "#566018", "#8E8E34"], "#A8A04C", 0.04
    )
    bushes = [(-28, 17, 7, 6, 60), (-24, 23, 5, 4, 30), (27, 17, 8, 9, 90), (33, 20, 7, 8, 50), (-4, 24, 5, 3.2, 34), (12, 26, 6, 4.5, 40)]  # fmt: skip
    k.add("swiat_gaj_krzewy", f.gather([bush(rng, *q) for q in bushes]), green, root)
    twigs = []
    for path in (BOUGHS[1], BOUGHS[2], BOUGHS[5]):
        line = f.curve(path, 60)
        for at in rng.integers(8, 56, 26):
            place = line[at, :3] + (
                0,
                -0.6 * line[at, 3],
                rng.choice((-1, 1)) * 0.9 * line[at, 3],
            )
            form = z.leaf(
                rng.uniform(1, 2),
                rng.uniform(0.6, 1.1),
                0.3,
                0.2,
                0.8,
                0.05,
                int(at),
                12,
                9,
            )
            twigs.append(
                z.aim(form, place, rng.normal(0, 1, 3) + (0, 0, -0.5), (0, -1, 0.6))
            )
    k.add("swiat_gaj_pnacza", f.gather(twigs), green, root)
    count = 2600
    roots = np.stack(
        [rng.uniform(-60, 60, count), rng.uniform(30, 75, count), np.zeros(count)], -1
    )
    ways = np.stack(
        [rng.normal(0, 0.35, count), rng.normal(0, 0.2, count), np.ones(count)], -1
    )
    blades = czesci.hairs(
        roots, ways, rng.uniform(3, 9, count), 0.16, (0, -0.1, -0.25), 0.05, 7, 3, 1
    )
    grass = k.paint("swiat_gaj_trawa", ["#2C3010", "#5C6020", "#8E8A3C"], scale=0.4)
    k.add("swiat_gaj_trawa", blades, grass, root)
    for i, (x, y, ball, bough, size, look, disc) in enumerate(LAMPS):
        low = ball - size * (banka.R + 0.36)
        place = k.empty(f"swiat_gaj_lampa_{i}", root, (x, y, low), size=size)
        banka.build(
            f"swiat_gaj_lampa_{i}", place, (bough - low) / size, look, disc, 220, i
        )
    wisp = k.empty("swiat_gaj_ognik", root, (9, 48, 11))
    k.add(
        "swiat_gaj_ognik_jadro",
        f.ball(0.9),
        z.light("swiat_gaj_ognik_jadro", "#FFF6A0", 2.0),
        wisp,
    )
    k.add(
        "swiat_gaj_ognik_blask",
        f.ball(5),
        z.halo("swiat_gaj_ognik_blask", "#B8B030", 0.8),
        wisp,
    )
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, "#6A602C"), (0.08, "#5A5228"), (0.25, "#34341A"), (0.6, "#14160C")],
        "#7A7448", 0.35, ["#2A2410", "#4E4420", "#7A6C38"], scroll, light,
        near=45, end=170, dunes=0.3, bump=0.06,
    )  # fmt: skip
    k.lamp("low_sun", (-46, -18, 22), (-10, 24, 16), 26000 * light, "#FFD8A0", 8)
    k.lamp("lanterns", (6, 8, 16), (0, 26, 14), 9000 * light, "#FFD890", 8)
    k.lamp("side", (40, -10, 30), (26, 24, 14), 16000 * light, "#FFCC94", 8)
    k.lamp("deep", (0, 60, 30), (0, 90, 5), 30000 * light, "#C8B450", 20)
