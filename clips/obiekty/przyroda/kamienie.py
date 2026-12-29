# ABOUTME: Swarm of porous stones that hang in the air like a wall; the largest stand on the ground.
# ABOUTME: Each kamienie_<n> is one stone with the origin in its middle; the first four stand, the others float.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kamien
import kit as k

PATTERN = "organic made from stone ... hiperrealistic_0.jpg: kilkadziesiąt okrągłych porowatych kamieni w pionowej płaszczyźnie, duże gładkie na dole"
SIZE = (7.79, 3.53, 8.16)  # metres: x, y, z
# pixels of the picture: x, y, half width, half height, and depth in metres
STONES = (
    (668, 1285, 158, 165, -1.6), (190, 1140, 125, 145, -1.0), (460, 1100, 135, 220, 0.1), (662, 1020, 95, 95, -0.5),
    (224, 326, 138, 140, 0), (606, 150, 98, 100, 0), (910, 75, 104, 90, 0), (376, 182, 52, 56, 0), (482, 178, 36, 42, 0.1),
    (435, 296, 47, 47, 0), (370, 455, 64, 64, 0), (568, 430, 112, 118, 0), (733, 245, 56, 56, 0), (860, 262, 68, 44, 0),
    (1100, 137, 59, 66, 0), (1228, 228, 72, 70, 0), (1375, 146, 60, 58, 0), (1030, 294, 74, 60, 0), (840, 400, 92, 120, 0),
    (925, 470, 62, 108, -0.1), (1058, 405, 26, 36, 0), (1380, 310, 74, 72, 0), (1234, 470, 90, 86, 0), (1436, 465, 60, 60, 0),
    (112, 550, 76, 64, 0), (215, 504, 38, 32, 0), (327, 558, 44, 42, 0), (280, 612, 40, 36, 0), (443, 630, 76, 74, 0),
    (740, 605, 73, 94, 0), (1015, 612, 75, 72, 0), (1152, 627, 50, 45, 0), (1272, 675, 48, 52, 0), (1424, 636, 74, 68, 0),
    (140, 665, 62, 62, 0.1), (196, 712, 60, 72, -0.1), (315, 748, 66, 70, 0), (615, 664, 48, 45, 0), (575, 725, 50, 48, 0.1),
    (124, 885, 70, 104, 0), (229, 867, 43, 41, 0), (266, 945, 47, 62, 0), (690, 805, 83, 82, 0), (874, 738, 85, 80, 0),
    (1075, 812, 132, 114, 0), (1340, 812, 84, 80, 0), (500, 880, 102, 100, -0.3), (810, 916, 65, 55, 0), (948, 1030, 94, 97, 0),
    (1230, 965, 55, 53, 0), (1384, 988, 64, 54, 0), (1115, 1020, 46, 49, 0), (830, 1118, 51, 55, 0), (1236, 1100, 47, 41, 0),
    (1106, 1170, 70, 68, 0), (1345, 1166, 60, 50, 0), (956, 1223, 56, 64, 0), (898, 1335, 52, 66, -0.1), (1225, 1282, 58, 62, 0),
    (1022, 1368, 68, 88, -0.3), (1160, 1385, 58, 72, -0.2), (1428, 1355, 97, 97, -0.4), (1370, 1455, 98, 88, -0.7),
)  # fmt: skip
SMOOTH = (0, 1, 2, 3, 46)  # few pores
STAND = 4  # the first stones stand on the ground
SCALE = 190  # pixels in a metre
PARTS = tuple(f"kamienie_{i}" for i in range(len(STONES)))


def stone(size, seed):
    """Uneven stone: a pear or a wedge with soft lumps and flat sides. It fills 0.95 of `size` on each axis."""
    rng = np.random.default_rng(seed)
    form = f.ball(
        1.0, steps=64 if max(size) > 0.4 else 40, sides=64 if max(size) > 0.4 else 40
    )
    v = f.unit(form.verts)
    out = 1 + kamien.rough(1.6, 0.1, seed)(v) + kamien.rough(6, 0.014, seed + 90)(v)
    for way in f.unit(rng.normal(0, 1, (4, 3))):
        flat = v @ way
        limit = rng.uniform(0.7, 0.92)
        out = np.minimum(out, limit / np.maximum(flat, 0.2) * 0.7 + out * 0.3)
    v = v * out[:, None]
    way = f.unit(rng.normal(0, 1, 3))
    v *= 1 + rng.uniform(0.05, 0.28) * (v @ way)[:, None]  # one end is thicker
    low, high = v.min(0), v.max(0)
    form.verts = 0.95 * size * (2 * v - low - high) / (high - low)
    form.c[:] = 0  # no light of a near lamp
    return form


def figure():
    root = k.empty("kamienie")
    tones = ["#978B78", "#C6BAA4", "#EDE3CF"]
    porous = [kamien.pumice(f"kamienie_porowaty_{i}", tones, pores=q, amount=w, dark="#4A4034", bump=0.09) for i, (q, w) in enumerate(((10, 0.5), (13, 0.46), (16, 0.42)))]  # fmt: skip
    smooth = kamien.pumice(
        "kamienie_gladki",
        ["#8E8270", "#BDB19B", "#E2D8C4"],
        pores=12,
        amount=0.14,
        dark="#5A4F42",
    )
    for i, (x, y, a, b, deep) in enumerate(STONES):
        wide, high = a / SCALE, b / SCALE
        form = stone(np.array((wide, 0.9 * (wide + high) / 2, high)), i)
        low = -form.verts[:, 2].min()
        place = ((x - 768) / SCALE, deep, low if i < STAND else (1540 - y) / SCALE)
        if i == 2:  # the tall stone behind the others stands too
            place = (place[0], 0.4, low)
        if i == 3:  # it lies on the first one
            place = (place[0], deep, (1540 - y) / SCALE)
        k.add(
            f"kamienie_{i}",
            form,
            smooth if i in SMOOTH else porous[i % 3],
            root,
            loc=place,
        )
    return root
