# ABOUTME: Chandelier of round paper discs on flat straps, with dark twigs across them and small bulbs.
# ABOUTME: Each zyrandol_tarcza_<n> is a disc with its strap and twig; it swings from the top of the strap.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import mechanika as m
import zielnik as z

PATTERN = "organic inside light buble_7.jpg: papierowe tarcze z postrzępionym brzegiem, płaskie taśmy, ciemne gałązki, małe żarówki"
SIZE = (9.29, 4.54, 8.29)  # metres: x, y, z
TOP = 7.6
DISCS = (  # x, y, z of the centre, radius, light, paper, twig in radii of the disc
    ((0.25, -1.5, 4.35), 1.72, 1.1, "white", ((0.05, 0.95), (0.2, 0.55), (0.02, 0.2), (0.06, -0.05), (-0.2, -0.36), (-0.45, -0.75))),
    ((-3.25, 0.8, 3.45), 1.4, 0.15, "blue", ()),
    ((-2.55, -0.9, 1.4), 1.45, 1.0, "cream", ((0.0, 0.92), (-0.4, 0.5), (-0.35, 0.05), (-0.55, -0.12), (-0.2, -0.5), (0.0, -0.9))),
    ((-0.2, 0.35, 2.0), 1.5, 0.3, "cream", ((-0.05, 0.55), (-0.15, 0.3), (-0.12, 0.1))),
    ((2.55, -0.5, 1.6), 1.65, 0.9, "cream", ((0.3, 0.5), (0.3, 0.05), (0.05, -0.2), (-0.1, -0.5), (-0.1, -0.88))),
    ((3.15, -1.9, 3.45), 1.35, 0.15, "blue", ()),
    ((-1.35, 1.5, 1.0), 1.1, 0.5, "cream", ()),
)  # fmt: skip
PARTS = tuple(f"zyrandol_tarcza_{i}" for i in range(len(DISCS)))
PAPER = {
    "white": ["#B4BEB4", "#D4DACE", "#F0F2E6"],
    "cream": ["#B4AC8C", "#D0C8A4", "#ECE6C8"],
    "blue": ["#9A9EBC", "#B8B8CA", "#D2D0D2"],
}
BULBS = (
    (-1.6, -1.95, 4.15),
    (-1.3, -1.95, 4.2),
    (1.68, -2.0, 3.4),
    (-0.1, -2.25, 2.98),
)
DEEP = 0.38  # half thickness of a disc, in radii


def disc(r, seed):
    """Two bowls of paper with a ragged seam. s = distance from the middle, 0 to 1."""
    p = np.random.default_rng(seed).uniform(0, f.TAU, 4)
    side = [(DEEP * np.sqrt(1 - q * q), q) for q in (0.02, 0.3, 0.55, 0.75, 0.89, 0.97)]
    side.append((0.05 * DEEP, 0.985))
    profile = [(-x, q) for x, q in side] + [(0, 1.03)] + side[::-1]

    def ragged(s, t):
        slow = 0.018 * np.sin(3 * t + p[0]) + 0.012 * np.sin(7 * t + p[1])
        torn = 0.012 * np.sin(23 * t + p[2]) + 0.01 * np.sin(41 * t + p[3])
        return slow + torn * (np.abs(s) < 0.1 * DEEP)

    form = f.turned(f.lathe(profile, 70, 140, relief=ragged), 90, 2)
    form.s = np.linalg.norm(form.verts[:, [0, 2]], axis=1)
    form.verts *= r
    return form


def front(u, v, r):
    """The place just in front of the paper, from the middle of the disc."""
    return np.array(
        (u * r, -r * (DEEP * max(1 - u * u - v * v, 0) ** 0.5 + 0.03), v * r)
    )


def twig(path, r, seed):
    """Knotty twig across a disc: (wood, leaves)."""
    rng = np.random.default_rng(seed)
    points = [(*front(u, v, r), 0.026 * r * rng.uniform(0.6, 1.2)) for u, v in path]
    wood = [f.tube(points, 50, 10, relief=f.folds(5, 0.25, seed))]
    leaves = []
    line = f.curve(points, 40)
    for i, at in enumerate(np.linspace(4, 37, 2 * len(path) - 3).astype(int)):
        way = f.unit(line[min(at + 1, 39), :3] - line[at, :3])
        side = np.array((way[2], 0, -way[0])) * (-1) ** i
        out = f.unit(side + way * rng.uniform(-0.7, 1.1) + (0, -0.25, 0))
        root = line[at, :3]
        neck = root + out * r * rng.uniform(0.08, 0.2)
        wood.append(f.tube([(*root, 0.018 * r), (*neck, 0.01 * r)], 6, 6))
        form = z.leaf(
            r * rng.uniform(0.3, 0.82),
            r * rng.uniform(0.2, 0.38),
            0.12,
            0.25,
            1.1,
            0.05,
            seed + i,
        )
        leaves.append(
            z.aim(form, neck, out + (0, 0, -0.3), (rng.uniform(-0.4, 0.4), -1, 0.3))
        )
    return f.gather(wood), f.gather(leaves)


def figure():
    root = k.empty("zyrandol")
    high = k.empty(
        "zyrandol_sufit", root, (0, 0, 0.36)
    )  # so the lowest leaf is above z = 0
    strap = k.paint(
        "zyrandol_tasma", ["#6E7272", "#9A9C98", "#B8B8B0"], wrinkles=0.2, rough=0.7
    )
    bark = k.paint(
        "zyrandol_galaz", ["#14180E", "#2A2E1A", "#4A4A2C"], scale=2, wrinkles=0.8
    )
    green = z.leaf_paint(
        "zyrandol_lisc", ["#1A3814", "#386226", "#74A038"], "#7CA848", 0.12, 6
    )
    lamp = z.light("zyrandol_zarowka", "#FFF6D0", 1.4)
    for i, (place, r, shine, tone, path) in enumerate(DISCS):
        name = f"zyrandol_tarcza_{i}"
        part = k.empty(name, high, (place[0], place[1], TOP))
        down = np.array((0, 0, place[2] - TOP))
        paper = z.lit(f"{name}_papier", PAPER[tone], "#FFF8C8", shine, 0.95, 28)
        k.add(f"{name}_papier", disc(r, i), paper, part, loc=down)
        long = -down[2] - 0.93 * r
        k.add(
            f"{name}_tasma", f.box((0.24, 0.05, long), (0, 0, -long / 2)), strap, part
        )
        plate = f.upright(
            f.lathe([(-0.05, 0.02), (-0.04, 0.24), (0, 0.27), (0, 0.02)], 20, 32)
        )
        k.add(f"{name}_oprawa", plate, strap, part)
        if path:
            wood, leaves = twig(path, r, 10 + i)
            k.add(f"{name}_galaz", wood, bark, part, loc=down)
            k.add(f"{name}_liscie", leaves, green, part, loc=down)
    first = k.obj("zyrandol_tarcza_0")
    place, r = np.array(DISCS[0][0]), DISCS[0][1]
    stalks = []  # from the seam of the first disc to its bulbs
    for q in np.array(BULBS):
        edge = place + r * f.unit((q - place) * (1, 0, 1))
        stalks.append(f.tube([(*edge, 0.022), (*q, 0.022)], 8, 6))
    offset = np.array(first.location)
    k.add(
        "zyrandol_zarowki",
        f.gather([f.ball(0.14, np.array(q) - offset, 14, 14) for q in BULBS]),
        lamp,
        first,
    )
    shine = [f.ball(0.34, np.array(q) - offset, 14, 14) for q in BULBS]
    k.add("zyrandol_poswiata", f.gather(shine), z.halo("zyrandol_poswiata", "#FFF0C0", 0.35), first)  # fmt: skip
    k.add("zyrandol_trzonki", m.moved(f.gather(stalks), -offset), bark, first)
    # thin wires from the ceiling to the edge of a disc; they swing with it
    for i, shifts in ((6, (-0.75, -0.55, -0.35, -0.15)), (4, (0.25, 0.4, 0.55))):
        (_, _, cz), r = DISCS[i][:2]
        wires = [f.tube([(x, 0, cz - TOP + np.sqrt(r * r - x * x), 0.015), (x, 0, 0, 0.015)], 4, 6) for x in shifts]  # fmt: skip
        k.add(f"zyrandol_druty_{i}", f.gather(wires), strap, k.obj(f"zyrandol_tarcza_{i}"))  # fmt: skip
    return root
