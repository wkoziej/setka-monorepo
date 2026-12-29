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
SIZE = (178.47, 126.87, 79.20)  # metres: x, y, z
LAMPS = (  # x, y, height of the ball, scale, look, disc
    (-9, 21, 8.5, 2.3, "bursztyn", True),
    (8, 21, 20.5, 2.3, "zielen", False),
    (-16, 32, 13.5, 1.9, "zielen", False),
    (-1, 38, 18, 1.8, "roza", False),
    (15.5, 27, 14.5, 1.9, "bursztyn", True),
    (22, 31, 14, 1.7, "bursztyn", False),
)
PARTS = (
    *(f"swiat_gaj_lampa_{i}_wahadlo" for i in range(len(LAMPS))),
    "swiat_gaj_ognik",
)
CAMERA = ((0, -40, 9), (0, 20, 15), 35)  # place, aim, lens
BOUGHS = (
    [(-30, 22, -1, 6.6), (-27, 22, 5, 4.8), (-24.5, 22, 14, 3.9), (-25.5, 22, 24, 4.0), (-30, 22, 36, 3.2), (-34, 22, 48, 2.6)],
    [(-26, 22, 17, 3.6), (-20.5, 22, 26, 2.8), (-10, 21.5, 31, 2.0), (0, 21, 33, 1.9), (10, 21, 32.5, 1.8), (20, 22, 29, 2.3), (30.5, 24, 20, 2.6)],
    [(-26, 23, 22, 2.2), (-17, 25, 31, 1.8), (-5, 27, 36, 1.6), (6, 28, 42, 1.2)],
    [(33, 24, -1, 6.2), (30.5, 24, 6, 4.2), (30, 24, 18, 3.2), (32, 24, 32, 3.0), (30, 24, 48, 2.6)],
    [(22, 18, -1, 1.5), (22.5, 18, 8, 0.95), (22, 18, 18, 0.9), (23, 19, 27, 0.9), (22, 20, 44, 0.8)],
    [(-4, 38, 40, 1.4), (8, 36, 36, 1.5), (20, 33, 33, 1.7), (31, 26, 27, 2.0)],
    [(-27, 22, 33, 2.4), (-22, 29, 37, 1.7), (-14, 33, 39, 1.3), (-4, 38, 40, 1.4)],
    [(9, 21, 32.5, 1.3), (15.5, 27, 35, 0.9), (20, 33, 33, 1.2)],
    [(-14, 21.6, 30, 1.2), (-10, 21, 35, 0.8), (-9, 20, 41, 0.5), (-5, 19, 48, 0.3)],
    [(14, 21.4, 31.5, 1.1), (17, 20.5, 36, 0.8), (15, 20, 42, 0.5)],
)  # fmt: skip


def bush(rng, x, y, wide, high, count):
    """Heap of round leaves that look at the viewer and at the sky."""
    out = []
    for i in range(count):
        a, q = rng.uniform(0, f.TAU), rng.random() ** 0.5
        h = high * (1 - q**2) * rng.uniform(0.5, 1.0)
        place = (x + wide * q * np.cos(a), y + 0.4 * wide * q * np.sin(a), h)
        way = (np.cos(a) + rng.normal(0, 0.4), 0.6 * np.sin(a), rng.uniform(0.1, 0.9))
        size = rng.uniform(2.0, 4.2)
        form = z.leaf(
            size, 1.05 * size, 0.2, 0.14, 0.45, 0.025, int(rng.integers(9999)), 12, 9
        )
        out.append(z.aim(form, place, way, (rng.uniform(-0.4, 0.4), -1, 0.8)))
    return f.gather(out)


def figure():
    root = k.empty("swiat_gaj")
    rng = np.random.default_rng(8)
    bark = k.paint("swiat_gaj_kora", ["#2A1E14", "#5A4430", "#8E765A"], scale=0.35, wrinkles=1.0, ribs=0.3, rib_rate=2.3, bands=0.25, rough=0.95)  # fmt: skip
    boughs = [
        f.tube(q, 120, 40, relief=f.folds(0.35, 0.05, i)) for i, q in enumerate(BOUGHS)
    ]
    k.add("swiat_gaj_konary", f.gather(boughs), bark, root)
    k.air("#3C381C", 60, 135, 0.85)  # olive mist between the far trees
    far = k.paint(
        "swiat_gaj_dalekie_pnie",
        ["#2E2A16", "#4E4624", "#6E6236"],
        scale=0.3,
        bands=0.5,
    )
    trunks = []
    for i in range(18):
        y = rng.uniform(55, 130)
        x = rng.uniform(-0.75, 0.75) * (y + 40)
        r = rng.uniform(0.35, 2.3)
        trunks.append(f.tube([(x, y, -1, 1.4 * r), (x + rng.normal(0, 1.2), y, 20, r), (x + rng.normal(0, 4), y, 70, 0.7 * r)], 24, 14))  # fmt: skip
    k.add("swiat_gaj_pnie", f.gather(trunks), far, root)
    k.air()
    green = z.leaf_paint(
        "swiat_gaj_liscie", ["#26300E", "#566018", "#8E8E34"], "#7C7A34", 0.04
    )
    bushes = [(-27, 11, 8, 6.5, 52), (-22, 18, 5, 4, 34), (25, 9, 9, 9, 76), (31, 14, 8, 10, 54), (16, 14, 6, 4.5, 44), (-6, 24, 5, 2.8, 24), (12, 26, 6, 4, 30)]  # fmt: skip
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
    k.air("#3C381C", 60, 135, 0.7)
    grass = k.paint("swiat_gaj_trawa", ["#2C3010", "#5C6020", "#8E8A3C"], scale=0.4)
    k.air()
    k.add("swiat_gaj_trawa", blades, grass, root)
    lines = np.vstack([f.curve(q, 80) for q in BOUGHS])
    for i, (x, y, ball, size, look, disc) in enumerate(LAMPS):
        over = lines[lines[:, 2] > ball + 5]  # the cords go up to the nearest bough
        bough = over[np.argmin(np.hypot(over[:, 0] - x, over[:, 1] - y)), 2]
        low = ball - size * (banka.R + 0.36)
        place = k.empty(f"swiat_gaj_lampa_{i}", root, (x, y, low), size=size)
        banka.build(
            f"swiat_gaj_lampa_{i}", place, (bough - low) / size, look, disc, 220, i
        )
    tuft = []  # narrow leaves that the wisp lights from inside
    for i in range(26):
        a = np.pi * (i + 0.5) / 26 + rng.normal(0, 0.08)
        form = z.leaf(rng.uniform(5, 9), rng.uniform(0.5, 0.9), 0.15, 0.2, 1.4, 0.02, i, 14, 7)  # fmt: skip
        way = (np.cos(a), rng.normal(0, 0.35), 0.35 + np.sin(a))
        tuft.append(z.aim(form, (9 + rng.normal(0, 1), 48, 1.5), way, (0, -1, 0.3)))
    lime = z.leaf_paint("swiat_gaj_kepa", ["#6E7414", "#A2AC1E", "#CCD040"], "#D8DC60", 0.35)  # fmt: skip
    k.add("swiat_gaj_kepa", f.gather(tuft), lime, root)
    wisp = k.empty("swiat_gaj_ognik", root, (9, 48, 8.5))
    k.add(
        "swiat_gaj_ognik_jadro",
        f.ball(0.9),
        z.light("swiat_gaj_ognik_jadro", "#FFF6A0", 2.0),
        wisp,
    )
    k.add(
        "swiat_gaj_ognik_blask",
        f.ball(5),
        z.halo("swiat_gaj_ognik_blask", "#B8B030", 0.55),
        wisp,
    )
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, "#4A4220"), (0.08, "#3E3A1C"), (0.25, "#262614"), (0.6, "#14160C")],
        "#7A7448", 0.35, ["#2A2410", "#4E4420", "#7A6C38"], scroll, light,
        near=45, end=170, dunes=0.3, bump=0.06,
    )  # fmt: skip
    k.lamp("low_sun", (-46, -18, 22), (-10, 24, 16), 15000 * light, "#FFD8A0", 8)
    k.lamp("lanterns", (0, 27, 14), (-20, 22, 16), 14000 * light, "#FFD890", 8)
    k.lamp("side", (40, -10, 30), (26, 24, 14), 9000 * light, "#FFCC94", 8)
    k.lamp("deep", (0, 60, 30), (0, 90, 5), 30000 * light, "#C8B450", 20)
