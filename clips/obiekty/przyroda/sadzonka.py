# ABOUTME: Young plant in a square white pot, in front of a glass disc with glowing moss.
# ABOUTME: Moving parts: six leaves (root of the leaf at its origin), the glass disc and the moss pane above it.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import zielnik as z

PATTERN = "organic inside light buble_2.jpg: kanciasta donica, okrągły szklany dysk, świecący mech, jasne liście na cienkiej łodydze"
SIZE = (4.12, 2.96, 6.65)  # metres: x, y, z
LEAVES = (  # root, way, length, width
    ((-0.72, -0.1, 3.75), (-1, -0.25, 0.75), 1.55, 0.85),
    ((0.78, -0.1, 3.72), (-0.72, -0.35, 0.9), 1.3, 0.8),
    ((0.8, -0.1, 3.75), (1, -0.25, 0.72), 1.55, 0.8),
    ((-0.02, -0.1, 4.75), (-0.85, -0.3, 0.8), 1.1, 0.7),
    ((0.0, -0.1, 4.75), (0.15, -0.35, 1), 0.95, 0.5),
    ((0.05, -0.1, 5.35), (0.75, -0.3, 0.9), 1.25, 0.7),
)
PARTS = (
    *(f"sadzonka_lisc_{i}" for i in range(len(LEAVES))),
    "sadzonka_dysk",
    "sadzonka_szyba",
)


def pot():
    """Square pot with soft edges and a round opening, one corner to the viewer."""
    t = np.arange(96) * f.TAU / 96
    square = (np.abs(np.cos(t)) ** 9 + np.abs(np.sin(t)) ** 9) ** (-1 / 9)
    rows = [(0, 0.0, 1), (0, 0.85, 1), (0.06, 0.9, 1), (1.0, 0.95, 1), (1.85, 1.0, 1), (1.97, 0.97, 0.9),
            (2.0, 0.9, 0.7), (1.96, 0.84, 0.35), (1.7, 0.8, 0.2), (1.6, 0.0, 0.2)]  # fmt: skip
    rows = f.curve(rows, 70)
    r = np.maximum(rows[:, 1:2], 1e-3) * (rows[:, 2:] * square + 1 - rows[:, 2:])
    verts = np.stack([r * np.cos(t), r * np.sin(t), rows[:, :1] + 0 * r], -1)
    s = np.repeat(rows[:, 0], 96)
    form = f.Shape(verts.reshape(-1, 3), f.skin(70, 96), s, 0 * s)
    return f.turned(form, 45, 2)


def moss(count, size, seed):
    """Tufts of moss: short hairs on lumps. s = 0 in the middle, 1 at the edge."""
    rng = np.random.default_rng(seed)
    way = f.unit(rng.normal(0, 1, (count, 3)))
    root = way * size * rng.uniform(0.35, 0.95, (count, 1))
    form = czesci.hairs(
        root,
        way + rng.normal(0, 0.5, way.shape),
        0.42,
        0.028,
        curl=0.25,
        steps=5,
        seed=seed,
    )
    form.s = np.clip(np.linalg.norm(form.verts / size, axis=1), 0, 1.3) / 1.3
    return form


def figure():
    root = k.empty("sadzonka")
    white = k.paint(
        "sadzonka_donica", ["#C8B498", "#E4D4B8", "#F4E8D0"], wrinkles=0.25, rough=0.8
    )
    earth = k.paint(
        "sadzonka_ziemia",
        ["#4A2E16", "#8A6030", "#B88C4C"],
        scale=3,
        wrinkles=1.0,
        rough=1.0,
    )
    bark = k.paint(
        "sadzonka_lodyga", ["#2A1810", "#5A3820", "#8A5C34"], scale=2, wrinkles=0.8
    )
    green = z.leaf_paint(
        "sadzonka_lisc", ["#2E5A14", "#5C9420", "#96C83C"], "#D8F080", 0.45
    )
    k.add("sadzonka_donica", pot(), white, root)
    rng = np.random.default_rng(5)
    lumps = [f.ball(rng.uniform(0.1, 0.24, 3), (q * np.cos(a), q * np.sin(a), 1.72 + rng.uniform(0, 0.12)), 9, 10)
             for a, q in zip(rng.uniform(0, f.TAU, 130), 0.75 * rng.random(130) ** 0.5, strict=True)]  # fmt: skip
    k.add("sadzonka_ziemia", f.gather(lumps), earth, root)
    stems = [
        [(0.1, -0.15, 1.7, 0.06), (0.06, -0.12, 2.8, 0.055), (0, -0.1, 3.8, 0.05), (-0.02, -0.1, 4.75, 0.04), (0.1, -0.1, 5.1, 0.03), (0.05, -0.1, 5.4, 0.02)],
        [(0.06, -0.12, 2.8, 0.045), (-0.35, -0.1, 3.3, 0.035), (-0.72, -0.1, 3.78, 0.03)],
        [(0.06, -0.12, 2.75, 0.045), (0.5, -0.1, 3.25, 0.035), (0.8, -0.1, 3.8, 0.03)],
    ]  # fmt: skip
    k.add("sadzonka_lodyga", f.gather([f.tube(q, 50, 12) for q in stems]), bark, root)
    for i, (place, way, long, wide) in enumerate(LEAVES):
        form = z.aim(
            z.leaf(long, wide, 0.15, 0.2, 0.75, seed=i), (0, 0, 0), way, (0, -1, 0.35)
        )
        k.add(f"sadzonka_lisc_{i}", form, green, root, loc=place)

    # the disc stands on the earth, behind the plant
    disc = k.empty("sadzonka_dysk", root, (0, 0.45, 1.75))
    lens = [(-0.12, 0.02), (-0.1, 1.0), (0, 1.72), (0.1, 1.0), (0.12, 0.02)]
    glass = z.bubble("sadzonka_szklo", "#8A8C70", body=0.2)
    centre = (0, 0, 1.75)
    k.add(
        "sadzonka_szklo",
        f.turned(f.lathe(lens, 40, 90), 90, 2),
        glass,
        disc,
        loc=centre,
    )
    k.add(
        "sadzonka_obrecz",
        f.tube(f.ring(1.72, 1.72, 0.03, n=60), 120, 8, closed=True, hint=(0, 1, 0)),
        k.paint("sadzonka_obrecz", ["#A88C50", "#E0C888"], rough=0.3),
        disc,
        loc=centre,
    )
    glow = z.lit(
        "sadzonka_mech", ["#4A4A18", "#8C8434", "#C8BC60"], "#FFF08C", 3.5, 1.15, 9
    )
    k.add(
        "sadzonka_mech",
        moss(3200, np.array((0.85, 0.3, 1.0)), 2),
        glow,
        disc,
        loc=(0, 0.2, 1.25),
    )
    lamp = z.light("sadzonka_swiatlo", "#FFF4B8", 1.6)
    k.add(
        "sadzonka_swiatlo_dol",
        f.ball((0.34, 0.12, 0.34)),
        lamp,
        disc,
        loc=(-0.12, 0.05, 1.85),
    )

    shine = z.halo("sadzonka_blask", "#FFF0A0", 1.6)
    k.add("sadzonka_blask_dol", f.ball(0.85), shine, disc, loc=(-0.12, 0.35, 1.85))

    # the oval pane of moss above it
    pane = k.empty("sadzonka_szyba", root, (0, 0.75, 4.0))
    t = np.linspace(0, np.pi, 15)
    oval = np.stack([-0.1 * np.cos(t), 1.0 * np.sin(t) ** 0.6], -1)
    form = f.turned(
        f.lathe(
            oval,
            40,
            90,
            relief=lambda s, a: 0.02 * np.sin(5 * a) + 0.012 * np.sin(17 * a),
        ),
        90,
        2,
    )
    form.s = np.linalg.norm(form.verts[:, [0, 2]], axis=1)
    form.verts[:, 2] *= 1.3
    form.verts[:, 0] *= 0.86 - 0.12 * form.verts[:, 2] / 1.3
    leafy = z.lit(
        "sadzonka_szyba", ["#1E3A0C", "#48741C", "#84AC38"], "#F0FF80", 1.5, 0.95, 16
    )
    k.add("sadzonka_szyba_mech", form, leafy, pane, loc=(0, 0, 1.3))
    k.add(
        "sadzonka_swiatlo_gora",
        f.ball((0.22, 0.08, 0.26)),
        lamp,
        pane,
        loc=(0.08, -0.12, 1.2),
    )
    k.add("sadzonka_blask_gora", f.ball(0.6), shine, pane, loc=(0.08, -0.1, 1.2))
    return root
