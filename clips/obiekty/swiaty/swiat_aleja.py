# ABOUTME: Straight pale stone road through a forest of trees with flat orange crowns; a pillar of blue light at its end.
# ABOUTME: swiat_aleja_slup is the light; the road goes through the free middle at z = 0.
import zaplecze  # noqa: F401
import bpy
import numpy as np

import czesci
import forma as f
import kit as k
import las
import pogoda
import zielnik as z

PATTERN = "itoito ff2dc4f9484a0195_6.jpg: droga z jasnych płyt, pnie z siatką korzeni, płaskie pomarańczowe korony, słup turkusowego światła, ruda ziemia"
SIZE = (257.82, 296.85, 195.36)  # metres: x, y, z
PARTS = ("swiat_aleja_slup",)
CAMERA = ((3, -44, 9), (0, 30, 15), 26)  # place, aim, lens
MIST = "#5CA4C4"
# x, y, height, radius, lean, crowns (height, dx, half width)
TREES = (
    (-26, 4, 31, 2.3, (10, 4), ((21, 0, 9), (27, -3, 11), (32, 2, 8), (24, 8, 7))),
    (31, 8, 62, 2.6, (-3, 0), ((27, 2, 9),)),
    (27, 34, 40, 2.6, (-5, 0), ((21, -7, 10), (27, -6, 9), (33, -8, 9), (39, -4, 12))),
    (-24, 40, 70, 2.4, (1, 0), ((30, 4, 9), (24, 6, 8))),
    (-42, 34, 44, 2.2, (2, 0), ((36, 0, 8),)),
    (-52, 50, 42, 2.2, (2, 0), ((26, 0, 9), (33, 3, 8))),
    (40, 60, 46, 2.2, (-2, 0), ((30, -5, 10), (38, -4, 9))),
    (-20, 84, 44, 1.7, (0, 0), ((29, 3, 10), (37, 2, 8))),
    (24, 90, 42, 1.7, (-1, 0), ((26, -3, 8), (34, -3, 8))),
)


def canopy(place, wide, seed, n=900):
    """Flat crown: a lens with ragged leaves that lie like scales."""
    rng = np.random.default_rng(seed)
    body = f.ball((wide, 0.8 * wide, 0.4 * wide), steps=16, sides=28)
    body.verts[:, 2] = np.where(body.verts[:, 2] < 0, 0.18, 1.0) * body.verts[:, 2]
    a, q = rng.uniform(0, f.TAU, n), np.sqrt(rng.uniform(0, 1.0, n))
    under = np.arange(n) >= 0.7 * n  # these leaves hang below
    top = np.where(under, -0.16, 1.0) * 0.4 * wide * np.sqrt(np.maximum(1 - q**2, 0))
    roots = np.stack([wide * q * np.cos(a), 0.8 * wide * q * np.sin(a), top], -1)
    ways = np.stack([np.cos(a), np.sin(a), 0.15 - 0.6 * q], -1) + rng.normal(
        0, 0.2, (n, 3)
    )
    leaves = czesci.hairs(roots, ways, wide * rng.uniform(0.1, 0.24, n), np.full(n, 0.034 * wide), (0, 0, -0.3), 0.02, 4, 3, seed)  # fmt: skip
    form = f.gather([body, leaves])
    # one side is long and becomes a wedge
    side = rng.choice((-1, 1))
    u = np.clip(side * form.verts[:, 0] / wide, 0, 1.3)
    form.verts *= np.stack([1 + 0.45 * u, 1 - 0.35 * u, 1 - 0.45 * u], -1)
    return f.Shape(form.verts + place, form.faces, form.s, form.c)


def figure():
    root = k.empty("swiat_aleja")
    rng = np.random.default_rng(3)
    k.air(MIST, 45, 210, 0.92)
    bark = k.paint(
        "swiat_aleja_kora",
        ["#1E0E0A", "#5A2A16", "#98522A"],
        scale=0.9,
        wrinkles=1.0,
        rough=0.95,
    )
    leaf = k.paint(
        "swiat_aleja_lisc",
        ["#5E1C0C", "#B03C10", "#E0641C"],
        scale=0.35,
        wrinkles=0.8,
        rough=0.9,
    )
    pale = k.paint("swiat_aleja_kamien", ["#6C7468", "#A8B4A8", "#D8E0D0"], scale=0.5, wrinkles=0.9, rough=0.9, patches=("#7A4A24", 0.12))  # fmt: skip
    joint = k.paint("swiat_aleja_fuga", ["#3A2414", "#5C3A20"], scale=0.4, rough=0.95)

    line = [(1, -70, 0), (0, -20, 0), (0, 40, 0), (0, 130, 0), (0, 225, 0)]
    k.add("swiat_aleja_droga", las.ribbon(line, [(-7.2, -0.05), (-6.8, 0.06), (6.8, 0.06), (7.2, -0.05)]), joint, root)  # fmt: skip
    stones = las.paving(
        [(x, y, 0.06) for x, y, _ in line],
        6.9,
        1.7,
        seed=2,
        flat=0.2,
        gap=0.95,
        square=0.3,
    )
    k.add("swiat_aleja_plyty", stones, pale, root)

    trunks, crowns = [], []
    for i, (x, y, high, r, lean, tops) in enumerate(TREES):
        trunks.append(
            las.trunk((x, y, 0), high, 0.72 * r, lean, 3.4, 0.24, 0.9, i, 60, 30)
        )
        for a in np.linspace(0, f.TAU, 30, endpoint=False) + rng.uniform(
            0, 1
        ):  # roots on the ground
            far = rng.uniform(2.2, 3.4) * r
            path = [(x + q * np.cos(a + b), y + q * np.sin(a + b), h, w) for q, b, h, w in ((1.0 * r, rng.normal(0, 0.3), rng.uniform(3, 5), 0.2), (1.5 * r, 0.1, 1.7, 0.22), (0.7 * far, rng.normal(0, 0.3), 0.4, 0.15), (far, rng.normal(0, 0.5), -0.1, 0.05))]  # fmt: skip
            trunks.append(f.tube(path, 12, 7, relief=f.folds(1.5, 0.25, i)))
        for j, (w, dx, wide) in enumerate(tops):
            t = min((w - 0.45 * wide) / high, 1.0)
            stem = np.array(
                (x + lean[0] * t**1.4, y + lean[1] * t**1.4, w - 0.45 * wide)
            )
            middle = np.array((stem[0] + dx, stem[1] - 1, w))
            for a in np.linspace(0, f.TAU, 7, endpoint=False):
                end = middle + (
                    0.6 * wide * np.cos(a),
                    0.45 * wide * np.sin(a),
                    0.03 * wide,
                )
                trunks.append(f.tube([(*stem, 0.36), (*(0.5 * stem + 0.5 * end - (0, 0, 0.06 * wide)), 0.24), (*end, 0.1)], 10, 6))  # fmt: skip
            crowns.append(canopy(middle, wide, 100 * i + j))
    for i in range(140):  # the deep forest
        y = 62 + 150 * rng.random()
        x = rng.choice((-1, 1)) * rng.uniform(16 + 0.03 * y, 30 + 0.5 * y)
        high = 0.5 * (y + 44) + rng.uniform(15, 30)
        trunks.append(las.trunk((x, y, 0), high, rng.uniform(0.6, 1.5), (rng.normal(0, 2), 0), 2.6, 0.12, 0.6, 50 + i, 18, 12))  # fmt: skip
        if i % 4 == 0:
            crowns.append(
                canopy((x, y - 2, rng.uniform(18, 42)), rng.uniform(5, 9), 900 + i, 260)
            )
    k.add("swiat_aleja_pnie", f.gather(trunks), bark, root)
    k.add("swiat_aleja_korony", f.gather(crowns), leaf, root)
    k.air()

    n = k.shader("swiat_aleja_slup")
    n.material.surface_render_method = "BLENDED"
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    side = n.math("ABSOLUTE", n("ShaderNodeSeparateXYZ", {0: place}, out=0))
    near = n.math("POWER", n.span(side, 17.0, 0.0), 2.0)
    streak = n(
        "ShaderNodeVectorMath", {0: place, 1: (0.35, 1, 0.012)}, operation="MULTIPLY"
    )
    grain = n("ShaderNodeTexNoise", {0: streak, 2: 1.0, 3: 5.0, 4: 0.6})
    near = n.math("MULTIPLY", near, n.span(grain, 0.2, 0.62))
    shine = n("ShaderNodeEmission", {0: k.rgba("#A4ECF4"), 1: 1.0})
    clear = n("ShaderNodeBsdfTransparent")
    look = z.finish(
        n,
        n(
            "ShaderNodeMixShader",
            {0: n.math("MULTIPLY", near, 0.85), 1: clear, 2: shine},
        ),
    )
    curtain = z.sheet(lambda u, v: (34 * u - 17, 0 * u, 190 * v - 1), 12, 4)
    k.add("swiat_aleja_slup", curtain, look, root, loc=(-2, 226, 0))
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, MIST), (0.12, "#4C94AC"), (0.35, "#3A6A70"), (0.7, "#4A3A24")],
        "#6C98A4", 0.45, ["#3E1408", "#7E3210", "#B4581C"], scroll, light,
        near=55, end=230, dunes=0.4, bump=0.08,
    )  # fmt: skip
    slup = bpy.data.materials.get("swiat_aleja_slup")
    if slup:
        next(q for q in slup.node_tree.nodes if q.type == "EMISSION").inputs[
            "Strength"
        ].default_value = light
    k.lamp("end", (0, 120, 40), (0, 0, 6), 90000 * light, "#A8E8F4", 24)
    k.lamp("left", (-30, -34, 34), (4, 24, 12), 42000 * light, "#FFC890", 12)
    k.lamp("right", (34, -30, 28), (20, 30, 14), 26000 * light, "#FFB070", 10)
