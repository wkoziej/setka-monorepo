# ABOUTME: Upright ring of blue plates and small coloured bricks with a hole to another land; pale steps lead down.
# ABOUTME: krag_widok is the picture in the hole; krag_wlosie is the fringe round the ring; stones lie at the foot.
import zaplecze  # noqa: F401
import itertools

import numpy as np

import czesci
import forma as f
import kamien
import kit as k
import zielnik as z

PATTERN = "itoito 941948a9ee642f7c_2.jpg: pierścień, góra z błękitnych płyt, dół z drobnych cegiełek, jasne stopnie, ciemny poszarpany otwór z pomarańczową równiną"
SIZE = (11.03, 2.05, 10.48)  # metres: x, y, z
PARTS = ("krag_widok", "krag_wlosie", "krag_stopnie")
R, HOLE, HIGH = 5.0, 1.95, 4.95  # radii and height of the middle
TINTS = {
    "blekit": ["#1C5C8C", "#2E8CC0", "#58B4DC"],
    "granat": ["#141E50", "#22389A", "#3C64C0"],
    "ruda": ["#6A2412", "#B44A1E", "#DC7C38"],
    "braz": ["#4A3220", "#86603C", "#B4946C"],
}


def brick(r0, r1, a0, a1, front, deep, seed=0, power=0.35):
    """Stone with soft edges between two radii and two angles (0 is up, clockwise)."""
    rng = np.random.default_rng(seed)
    form = f.ball(1.0, steps=12, sides=16)
    v = np.sign(form.verts) * np.abs(form.verts) ** power
    v *= 1 + 0.05 * np.sin(form.verts @ rng.normal(0, 3, (3, 1)) + rng.uniform(0, 6))
    r = (r0 + r1) / 2 + v[:, 2] * (r1 - r0) / 2
    a = (a0 + a1) / 2 + v[:, 0] * (a1 - a0) / 2
    y = front + deep * v[:, 1] / 2
    return f.Shape(
        np.stack([r * np.sin(a), y, HIGH + r * np.cos(a)], -1),
        form.faces,
        form.s,
        form.c,
    )


def track(w):
    """Middle and half width of the pale steps at the distance w below the middle of the ring."""
    t = (w - HOLE) / (R - HOLE)
    return 0.55 - 1.0 * t + 0.25 * np.sin(np.pi * t), 0.5 + 0.45 * t


def figure():
    root = k.empty("krag")
    rng = np.random.default_rng(4)
    stones = {q: [] for q in TINTS}
    gap = 0.03
    # above: three rows of large flat plates that become smaller to the sides
    rows = (HOLE + 0.25, 3.05, 4.1, R - 0.03)
    for r0, r1 in itertools.pairwise(rows):
        a = -1.75 + rng.uniform(-0.1, 0.1)
        while a < 1.72:
            b = a + rng.uniform(0.75, 1.25) * (1 - 0.3 * abs(a)) / r1
            cut = r0 + rng.uniform(0.35, 0.65) * (r1 - r0)
            whole = rng.random() < 0.72 - 0.35 * abs(a)
            for s0, s1 in ((r0, r1),) if whole else ((r0, cut), (cut, r1)):
                tint = "ruda" if abs(a) > 1.2 and rng.random() < 0.25 else "blekit"
                stones[tint].append(
                    brick(
                        s0 + 0.012,
                        s1 - 0.012,
                        a + 0.02 / r1,
                        b - 0.02 / r1,
                        -0.45 + rng.uniform(-0.05, 0.03),
                        0.5,
                        rng.integers(1e6),
                        0.15,
                    )
                )
            a = b

    r = HOLE + 0.25
    while r < R - 0.05:
        # below: small bricks
        high = min(rng.uniform(0.24, 0.34), R - r)
        a = 1.72 + rng.uniform(0, 0.12)
        end = f.TAU - 1.72 - rng.uniform(0, 0.12)
        while a < end - 0.02:
            down = (1 - np.cos(a)) / 2  # 0 at the top, 1 at the bottom
            wide = rng.uniform(0.25, 0.5)
            b = min(a + wide / r, end)
            blue = 0.97 - 1.0 * np.clip((down - 0.42) / 0.4, 0, 1)
            if np.sin(a) > 0.25 and 0.45 < down < 0.9:  # deep blue on the right
                tint = "granat" if rng.random() < 0.62 else "ruda"
            elif rng.random() < blue:
                tint = "blekit"
            else:
                tint = "ruda" if rng.random() < 0.6 else "braz"
            if r > R - 0.6 and down > 0.7:
                tint = "braz"
            low = -r * np.cos(a / 2 + b / 2)
            middle, half = track(np.clip(low, HOLE, R))
            path = down > 0.6 and abs(r * np.sin(a / 2 + b / 2) - middle) < half - 0.12
            if not path:
                out = 0.0 if down < 0.5 else rng.uniform(-0.09, 0.06)
                stones[tint].append(brick(r, r + high - gap, a + gap / r, b - gap / r, -0.45 + out, 0.5, rng.integers(1e6)))  # fmt: skip
            a = b
        r += high
    for tint, forms in stones.items():
        look = k.paint(f"krag_{tint}", TINTS[tint], scale=1.2, wrinkles=0.6, rough=0.85, patches=("#8A6030", 0.18))  # fmt: skip
        k.add(f"krag_{tint}", f.gather(forms), look, root)
    dark = k.paint("krag_spoina", ["#120C0A", "#241812", "#3A281C"], scale=1.5, wrinkles=0.8, rough=0.95)  # fmt: skip
    side = [
        (-0.45, HOLE),
        (-0.45, R - 0.16),
        (0.75, R - 0.16),
        (0.75, HOLE),
        (-0.4, HOLE),
    ]
    body = f.turned(
        f.lathe(np.repeat(side, 2, 0), 90, 128, hollow=True), 90, 2, (0, 0, HIGH)
    )
    k.add("krag_rdzen", body, dark, root)
    rim = []
    for i, a in enumerate(np.linspace(-1.75, 1.75, 15)):  # broken edge over the hole
        deep = 0.36 + 0.2 * np.sin(2.3 * a + 1) + rng.uniform(-0.12, 0.16)
        half = rng.uniform(0.13, 0.24)
        rim.append(brick(HOLE - deep, HOLE + 0.3, a - half, a + half, -0.3 + rng.uniform(-0.1, 0.1), 0.7, 900 + i, 0.5))  # fmt: skip
    k.add("krag_zalom", f.gather(rim), dark, root)

    steps = []
    for i, w in enumerate(np.linspace(HOLE + 0.05, R - 0.35, 11)):
        middle, half = track(w)
        x = middle + rng.uniform(-0.12, 0.12)
        size = (half * rng.uniform(0.85, 1.1), 0.34, rng.uniform(0.15, 0.24))
        form = f.ball(size, steps=24, sides=28)
        form.verts *= (1 + kamien.rough(3, 0.12, i)(form.verts))[:, None]
        form = f.turned(form, rng.uniform(-10, 10), 1)
        steps.append(
            f.Shape(form.verts + (x, -0.72, HIGH - w), form.faces, form.s, form.c)
        )
    pale = k.paint("krag_stopien", ["#6E6A54", "#A8A488", "#D8D4B8"], scale=1.6, wrinkles=0.9, rough=0.9)  # fmt: skip
    k.add("krag_stopnie", f.gather(steps), pale, root)

    a = rng.uniform(0, f.TAU, 1500)
    way = np.stack([np.sin(a), 0 * a, np.cos(a)], -1)
    roots = way * (R - 0.08) + (0, 0, HIGH)
    roots[:, 1] = rng.uniform(-0.35, 0.7, len(a))
    long = 0.22 + 0.5 * rng.random(len(a)) ** 2 * (1.3 - np.cos(a))
    hair = czesci.hairs(roots, way + rng.normal(0, 0.12, way.shape), np.minimum(long, 0.6), np.full(len(a), 0.028), (0, 0, 0), 0.02, 5, 5, 3)  # fmt: skip
    hair.verts[:, 2] = np.maximum(
        hair.verts[:, 2], -0.25
    )  # the ring stands in the sand
    k.add("krag_wlosie", hair, dark, root)

    view = k.empty("krag_widok", root, (0, 0.35, HIGH))
    n = k.shader("krag_widok")
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    high = n("ShaderNodeSeparateXYZ", {0: place}, out=2)
    flat = n("ShaderNodeVectorMath", {0: place, 1: (0.6, 1, 5)}, operation="MULTIPLY")
    grain = n("ShaderNodeTexNoise", {0: flat, 2: 1.4, 3: 7.0, 4: 0.6})
    land = n.ramp(n.math("ADD", n.span(high, -2.0, 0.75), n.math("MULTIPLY", n.math("SUBTRACT", grain, 0.5), 0.7)),
                  [(0.0, "#8A3410"), (0.4, "#C85A16"), (0.8, "#E88020"), (1.0, "#D8842C")])  # fmt: skip
    air = n.ramp(n.math("ADD", n.span(high, 0.75, 2.0), n.math("MULTIPLY", n.math("SUBTRACT", grain, 0.5), 0.8)),
                 [(0.0, "#E8ECEC"), (0.5, "#A8CCDC"), (1.0, "#6CB0D8")])  # fmt: skip
    color = n.mix(n.span(high, 0.74, 0.78), land, air)
    look = z.finish(n, n("ShaderNodeEmission", {0: color, 1: 0.8}))
    k.add("krag_kraina", f.turned(f.lathe([(0, 0.01), (0, 1), (0, HOLE), (0.02, HOLE + 0.1)], 12, 80), 90, 2), look, view)  # fmt: skip
    post = [
        f.tube(
            [
                (-0.12, -0.12, -1.0, 0.08),
                (-0.1, -0.12, -0.55, 0.06),
                (-0.12, -0.12, -0.12, 0.045),
            ],
            20,
            10,
        )
    ]
    post += [f.ball(s, q) for s, q in (((0.3, 0.12, 0.2), (1.15, -0.1, -0.95)), ((0.2, 0.1, 0.12), (0.75, -0.1, -1.1)), ((0.4, 0.1, 0.1), (-0.6, -0.1, -1.15)))]  # fmt: skip
    k.add("krag_slup", f.gather(post), dark, view)

    rocks = []
    for i, (x, y, q) in enumerate(
        ((-4.6, -0.6, 0.55), (3.4, -0.9, 0.42), (4.7, -0.2, 0.36), (-2.8, -0.85, 0.26))
    ):
        form = f.ball((q, 0.8 * q, 0.75 * q), steps=30, sides=30)
        form.verts *= (1 + kamien.rough(1.6 / q, 0.16, 40 + i)(form.verts))[:, None]
        form.verts += (x, y, -form.verts[:, 2].min())
        rocks.append(form)
    grey = k.paint(
        "krag_glaz",
        ["#3A3430", "#6A6058", "#5C88A0"],
        scale=1.5,
        wrinkles=0.9,
        rough=0.95,
    )
    k.add("krag_glazy", f.gather(rocks), grey, root)
    return root
