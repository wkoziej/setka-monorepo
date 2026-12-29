# ABOUTME: Landscape of the wasteland clip: sun, moon, eclipse, ruin, sea, birds, trees, window.
# ABOUTME: Each function builds one piece; the shots in ujecia.py put them together.
import numpy as np
from mathutils import noise as perlin

import forma as f
import kit as k
import ruch as r

ROOF = 19.6  # height of the roof of the ruin, on its hill


# --- the sky clock ---
def disc(
    name, radius, loc, colors, parent=None, streaks=0.35, bottom=None, strength=1.0
):
    """Painted sun or moon that looks along y. colors: from the bottom to the top.

    bottom: (color, height, height): the haze is full at the first height and ends at the second.
    """
    n = k.shader(name)
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    z = n("ShaderNodeSeparateXYZ", {0: place}, out=2)
    high = n("ShaderNodeMapRange", {0: z, 1: -radius, 2: radius})
    flat = n(
        "ShaderNodeVectorMath",
        {0: place, 1: (1.2 / radius, 1, 9 / radius)},
        operation="MULTIPLY",
    )
    lines = n("ShaderNodeTexNoise", {0: flat, 2: 1.6, 3: 8.0, 4: 0.7})
    dots = n("ShaderNodeTexNoise", {0: place, 2: 14 / radius, 3: 6.0, 4: 0.75})
    lift = n.math(
        "MULTIPLY", n.math("SUBTRACT", n.math("ADD", lines, dots), 1.0), streaks
    )
    k_ = len(colors)
    color = n.ramp(
        n.math("ADD", high, lift), [(i / (k_ - 1), c) for i, c in enumerate(colors)]
    )
    if bottom:
        tint, full, clear = bottom
        color = n.mix(n.span(high, clear, full), color, k.rgba(tint))
    n("ShaderNodeOutputMaterial", {0: n("ShaderNodeEmission", {0: color, 1: strength})})
    form = f.turned(
        f.lathe(
            [(0, 0), (0, radius / 2), (0, radius), (0.01, radius), (0.01, 0)], 40, 160
        ),
        90,
        2,
    )
    o = k.add(name, form, n.material, parent, loc=loc)
    o.visible_shadow = False
    return o


def eclipse(radius, loc, color="#FFF9E2", parent=None):
    """Ring of light, bright at the bottom, as the crescent over the sea."""
    n = k.shader("eclipse")
    n.material.surface_render_method = "BLENDED"
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    x, z = (n("ShaderNodeSeparateXYZ", {0: place}, out=i) for i in (0, 2))

    def far(dz):
        """Distance from a point under the centre, in radii."""
        dz = n.math("ADD", z, dz * radius)
        square = n.math("ADD", n.math("MULTIPLY", x, x), n.math("MULTIPLY", dz, dz))
        return n.math("DIVIDE", n.math("SQRT", square), radius)

    low = n.span(z, 0.95 * radius, -0.75 * radius)  # the light collects at the bottom
    outside = n.span(far(0.0), 0.985, 1.0)
    body = n.span(far(0.1), 1.03, 0.97)
    glow = n.math("POWER", n.span(far(0.12), 1.6, 0.95), 3.0)
    light = n.math("ADD", body, n.math("MULTIPLY", glow, 0.55), clamp=True)
    grit = n("ShaderNodeTexNoise", {0: place, 2: 9 / radius, 3: 6.0, 4: 0.8})
    light = n.math(
        "MULTIPLY", light, n.math("ADD", 0.75, n.math("MULTIPLY", grit, 0.5))
    )
    alpha = n.math("MULTIPLY", n.math("MULTIPLY", light, outside), low, clamp=True)
    shine = n("ShaderNodeEmission", {0: k.rgba(color), 1: 1.0})
    clear = n("ShaderNodeBsdfTransparent")
    n(
        "ShaderNodeOutputMaterial",
        {0: n("ShaderNodeMixShader", {0: alpha, 1: clear, 2: shine})},
    )
    size = 1.8 * radius
    form = f.Shape(np.array([(-size, 0, -size), (size, 0, -size), (size, 0, size), (-size, 0, size)]),
                   [(0, 1, 2, 3)], np.zeros(4), np.zeros(4))  # fmt: skip
    o = k.add("eclipse", form, n.material, parent, loc=loc)
    o.visible_shadow = False
    return o


# --- the ruin on the hill ---
def weathered(o, strength, scale=0.6, layers=0.0):
    """Eats the surface away: large dents and horizontal layers of brick."""
    p, n = k.places(o), k.normals(o)
    dent = np.array(
        [perlin.fractal(tuple(q), 0.9, 2.0, 5) for q in p * scale * (1, 1, 1.4)]
    )
    row = layers * (np.abs(np.sin(p[:, 2] * 4.4 + 0.8 * dent)) ** 0.5 - 0.6)
    moved = p + n * (strength * dent + row)[:, None]
    o.data.vertices.foreach_set("co", moved.astype(np.float32).ravel())
    o.data.update()
    k.pin(o.data)


def ruin(parent=None, loc=(0, 0, 0), rot=0, frost=False, globe=None):
    """Ruined hall with arches. Its roof is at the height ROOF.

    globe: (radius along the road, radius across it) of a round world under the hill.
    """
    colors = (
        ["#24262E", "#3E4048", "#5E6068"]
        if frost
        else ["#24130F", "#46281C", "#6E4229"]
    )
    dirt = (
        ["#4A4A55", "#6C6B74", "#93939A"]
        if frost
        else ["#8A4A1E", "#B56A2C", "#CF8A42"]
    )
    if globe:  # sand in the color of the shell
        dirt = ["#6E5238", "#94754E", "#B5946A"]
    wall = k.paint("ruin_wall", colors, scale=0.45, wrinkles=1.0, ribs=0.7, rib_rate=3.0, rough=0.9,
                   patches=("#9AA3B0", 0.3) if frost else ("#7E4A2A", 0.2))  # fmt: skip
    sand = k.paint("ruin_sand", dirt, scale=0.35, wrinkles=0.8, rough=0.95)
    stone = k.paint(
        "ruin_stone",
        colors,
        scale=0.6,
        wrinkles=1.0,
        rough=0.9,
        low=(dirt[0], -0.3, 0.5),
    )
    root = k.empty("ruin", parent, loc, (0, 0, rot))

    # the hill: sand between flat stones, like roots
    def hill(q):
        return 5.2 * np.exp(-((q / 13.5) ** 2.2))

    def drop(verts):
        """The hill follows the round world."""
        if globe:
            c, s = np.cos(np.radians(rot)), np.sin(np.radians(rot))
            x, y = verts[:, 0] * c - verts[:, 1] * s, verts[:, 0] * s + verts[:, 1] * c
            verts[:, 2] -= x**2 / (2 * globe[0]) + y**2 / (2 * globe[1])
        return verts

    ring_r = np.linspace(0, 27 if globe else 34, 90)
    a = np.arange(160) * r.TAU / 160
    bumps = (
        0.35
        * np.sin(5 * a[None] + 0.5 * ring_r[:, None])
        * np.exp(-(((ring_r - 14) / 8) ** 2))[:, None]
    )
    z = hill(ring_r)[:, None] + bumps - 0.12
    verts = np.stack(
        [ring_r[:, None] * np.cos(a), ring_r[:, None] * np.sin(a), z], -1
    ).reshape(-1, 3)
    verts = drop(verts)
    faces = [face for face in f.skin(len(ring_r), len(a)) if len(face) == 4]
    k.add(
        "ruin_hill",
        f.Shape(verts, faces, verts[:, 2], np.zeros(len(verts))),
        sand,
        root,
    )
    rng = np.random.default_rng(12)
    stones = []
    for _ in range(620):
        q, t = 9 + 17 * rng.random() ** 1.3, rng.uniform(0, r.TAU)
        size = rng.uniform(0.35, 1.0) * (0.7 + 0.03 * q)
        form = f.ball(
            (size * rng.uniform(1.1, 2.0), size * 0.75, size * 0.42), steps=9, sides=11
        )
        slope = np.degrees(np.arctan((hill(q) - hill(q + 0.5)) / 0.5))
        form = f.turned(form, slope, 1)
        stones.append(f.turned(form, np.degrees(t) + rng.normal(0, 25), 2,
                               (q * np.cos(t), q * np.sin(t), hill(q) + 0.05)))  # fmt: skip
    heap = f.gather(stones)
    drop(heap.verts)
    k.add("ruin_stones", heap, stone, root)

    # the walls: one block, arches cut through it in both directions
    base = 4.4
    low = k.add(
        "ruin_low", f.gather([f.box((15, 11, 7.4), (0, 0, base + 3.7))]), wall, root
    )
    for name, places, turn, long in (
        ("x", (-5.6, -1.9, 1.9, 5.6), 0, 14),
        ("y", (-3.4, 0, 3.4), 90, 18),
    ):
        arches = []
        for at in places:
            half = f.turned(
                f.lathe(
                    [
                        (-long / 2, 0),
                        (-long / 2, 1.15),
                        (long / 2, 1.15),
                        (long / 2, 0),
                    ],
                    30,
                    40,
                ),
                90,
                2,
            )
            hole = [f.Shape(half.verts + (at, 0, base + 3.9), half.faces, half.s, half.c),
                    f.box((2.28, long, 4.6), (at, 0, base + 1.6))]  # fmt: skip
            arches += [f.turned(q, turn, 2) for q in hole]
        for i, arch in enumerate(arches):
            k.cut(low, k.add(f"arch_{name}_{i}", arch, wall, root))
    blocks = [
        f.box((16.4, 12.4, 0.7), (0, 0, base + 7.6)),
        f.box((15.6, 11.6, 0.9), (0, 0, base + 8.3)),
        f.box((13.8, 10.0, 5.6), (0, 0, base + 11.4)),
        f.box((14.8, 11.0, 0.6), (0, 0, base + 14.3)),
        f.box((14.2, 10.4, 0.8), (0, 0, base + 14.8)),
    ]
    for sx in (-7.5, -3.75, 0, 3.75, 7.5):
        for sy in (-5.5, 5.5):
            blocks.append(
                f.tube(
                    [
                        (sx, sy, base - 1, 0.62),
                        (sx, sy, base + 6.2, 0.5),
                        (sx, sy, base + 7.3, 0.75),
                    ],
                    30,
                    20,
                )
            )
    for sy in (-2, 2):
        for sx in (-7.5, 7.5):
            blocks.append(
                f.tube(
                    [
                        (sx, sy, base - 1, 0.6),
                        (sx, sy, base + 6.2, 0.5),
                        (sx, sy, base + 7.3, 0.72),
                    ],
                    30,
                    20,
                )
            )
    for sx in np.linspace(-6.6, 6.6, 5):  # pilasters of the upper storey
        for sy in (-5.05, 5.05):
            blocks.append(f.box((0.7, 0.5, 5.8), (sx, sy, base + 11.4)))
    for sy in np.linspace(-4.6, 4.6, 4):
        for sx in (-6.95, 6.95):
            blocks.append(f.box((0.5, 0.7, 5.8), (sx, sy, base + 11.4)))
    for _ in range(26):  # broken bricks on the edge of the roof
        side, t = rng.integers(4), rng.uniform(-1, 1)
        x, y = ((t * 7, 5.1), (t * 7, -5.1), (7, t * 5.1), (-7, t * 5.1))[side]
        blocks.append(f.box(rng.uniform(0.5, 1.7, 3), (x, y, base + 15.2)))
    for sx in (-1, 1):  # broken walls beside the hall
        for i in range(6):
            blocks.append(
                f.box(
                    (0.9, 0.9, 5.5 - 0.8 * i),
                    (sx * (8.3 + 0.95 * i), -3 + 0.3 * i, base + 1.2 - 0.55 * i),
                )
            )
    walls = k.merge(
        "ruin_walls",
        [low, *(k.add("part", b, wall, root) for b in blocks)],
        0.13,
        soften=2,
    )
    weathered(walls, 0.3, 0.55, layers=0.07)
    p = k.places(walls)
    k.pour(walls, s=p[:, 2], c=np.zeros(len(p)))
    return root


# --- the sea ---
def sea(parent, far, rows=11, length=420, near=16.0):
    """Rows of painted waves with light crests. The water starts at y = near."""
    n = k.shader("water")
    c = n("ShaderNodeAttribute", out=2, attribute_name="c")
    place = n("ShaderNodeTexCoord", out=3)
    flat = n(
        "ShaderNodeVectorMath", {0: place, 1: (0.25, 1.0, 2.0)}, operation="MULTIPLY"
    )
    spots = n("ShaderNodeTexNoise", {0: flat, 2: 1.4, 3: 8.0, 4: 0.7})
    tone = n.math("ADD", c, n.math("MULTIPLY", n.math("SUBTRACT", spots, 0.5), 0.7))
    color = n.ramp(
        tone,
        [
            (0.05, "#4E6468"),
            (0.4, "#33444B"),
            (0.6, "#3B2A2E"),
            (0.78, "#8C7C66"),
            (0.88, "#F8EFCF"),
        ],
    )
    body = n(
        "ShaderNodeBsdfPrincipled",
        {"Base Color": color, "Roughness": 0.4, "Specular IOR Level": 0.3},
    )
    air = n("ShaderNodeEmission", {0: k.rgba(far)})
    depth = n("ShaderNodeCameraData", out=2)
    n(
        "ShaderNodeOutputMaterial",
        {
            0: n(
                "ShaderNodeMixShader",
                {0: n.math("MULTIPLY", n.span(depth, 60, 260), 0.75), 1: body, 2: air},
            )
        },
    )
    floor = f.box((length, 400, 0.02), (0, near + 200, 0.0))
    k.add("sea_floor", floor, n.material, parent)
    waves = []
    for i in range(rows):
        t = i / (rows - 1)
        y = near + 1.5 + 130 * t**1.8
        o = k.add(f"wave_{i}", f.wave_row(length, 1.5 + 1.6 * t, 1.8 + 9 * t, seed=i, step=0.25 + 0.5 * t),
                  n.material, parent, loc=(0, y, -0.1))  # fmt: skip
        k.sway(o, loc=lambda j, i=i, t=t: (1.6 * r.wave(j, 1, 17 * i), -0.7 * r.wave(j, 2, 23 * i) * (1 + 2 * t),
                                          0.3 * r.wave(j, 2, 23 * i + 30)))  # fmt: skip
        waves.append(o)
    return waves


def bird(name, parent, color="#2A1613"):
    """Dark bird that flaps. Length about 1.6 m."""
    ink = k.glass(f"{name}_ink", color, 0.9)
    body = f.ball((0.7, 0.1, 0.09), steps=20, sides=12)
    x = np.linspace(0, 1, 14)
    wings = []
    for side in (-1, 1):
        chord, lead = (
            0.62 * (1 - x) ** 0.7 + 0.02,
            0.15 + 0.35 * np.sin(x * 2.2) - 0.9 * x**2.5,
        )
        line = np.stack([lead, side * x * 1.5, 0 * x], -1)
        verts = np.vstack([line, line - np.stack([chord, 0 * x, 0 * x], -1)])
        m = len(x)
        wings.append(
            f.Shape(
                verts,
                [(i, i + 1, i + 1 + m, i + m) for i in range(m - 1)],
                np.zeros(2 * m),
                np.zeros(2 * m),
            )
        )
    o = k.add(name, f.gather([body, *wings]), ink, parent)
    span = np.abs(k.places(o)[:, 1])
    lag = sum(map(ord, name)) % 60
    lift = np.where(span > 0.14, span**1.3, 0)
    k.bend(
        o,
        "flap",
        lift[:, None] * np.array((0, 0, 0.75)),
        lambda i: 0.35 + r.wave(i, 12, lag) * (0.6 + 0.4 * r.wave(i, 1, lag)),
    )
    return o


def cypress(name, parent, loc, height):
    """Dark tree like a flame, far away."""
    leaf = k.paint(
        name, ["#2B3335", "#465050", "#66706A"], scale=0.5, wrinkles=1.0, rough=0.95
    )
    form = f.upright(
        f.lathe(
            [(-0.1, 0), (-0.08, 0.14), (0.05, 0.15), (0.4, 0.13), (0.75, 0.07), (1, 0)],
            60,
            24,
            relief=f.folds(9, 0.2, 3),
        )
    )
    form.verts *= height
    return k.add(name, form, leaf, parent, loc=loc)


# --- the window in the roots ---
HOLE = 2.6  # radius of the round window


def window(parent=None):
    """Round hole in a wall of dry roots. The wall stands in the plane y = 0, the room is at -y."""
    wood = k.paint("root", ["#2B1C14", "#6E5441", "#A88D72", "#D2BEA2"], scale=0.8, ribs=0.2, bands=1.0,
                   wrinkles=1.0, rough=0.85)  # fmt: skip
    earth = k.paint(
        "root_wall",
        ["#0C0807", "#241812", "#4A3527"],
        scale=1.0,
        cracks=0.8,
        crack_scale=3.5,
        wrinkles=1.0,
        rough=0.95,
    )
    root = k.empty("window", parent)
    rng = np.random.default_rng(21)

    def rim(t):
        return (
            HOLE
            + 0.10 * np.sin(3 * t + 1)
            + 0.07 * np.sin(5 * t)
            + 0.04 * np.sin(11 * t + 2)
        )

    a = np.linspace(0, r.TAU, 73)
    edge = [f.tube([(rim(t) * np.cos(t), 0.03 * np.sin(7 * t), rim(t) * np.sin(t), 0.2 + 0.05 * np.sin(4 * t)) for t in a],
                   500, 32, relief=lambda s, t: 0.08 * np.sin(6 * t + s * 1.4), closed=True, hint=(0, 1, 0))]  # fmt: skip
    for turn in range(3):  # roots that wind round the hole
        q0, phase = 0.28 + 0.2 * turn, rng.uniform(0, 6)
        path = [((rim(t) + q0 + 0.18 * np.sin(2 * t + phase)) * np.cos(t), -0.12 * np.sin(3 * t + phase),
                 (rim(t) + q0 + 0.18 * np.sin(2 * t + phase)) * np.sin(t), 0.09 + 0.04 * np.sin(3 * t)) for t in a]  # fmt: skip
        edge.append(
            f.tube(
                path,
                400,
                20,
                relief=lambda s, t: 0.1 * np.sin(5 * t + s * 2),
                closed=True,
                hint=(0, 1, 0),
            )
        )
    for i in range(84):  # and roots that leave it, with branches
        t = r.TAU * (i / 84) + rng.normal(0, 0.05)
        q, y, thick = rim(t) + 0.05, rng.uniform(-0.2, 0.25), rng.uniform(0.06, 0.17)
        path, way = [], t + rng.normal(0, 0.5)
        x, z = q * np.cos(t), q * np.sin(t)
        for j in range(8):
            path.append((x, y, z, thick * (1 - 0.09 * j)))
            way += rng.normal(0, 0.38) + 0.25 * np.sin(t - way)
            x, z, y = (
                x + 0.75 * np.cos(way),
                z + 0.75 * np.sin(way),
                np.clip(y + rng.normal(0, 0.12), -0.4, 0.35),
            )
            if j in (2, 4):
                turn = way + rng.choice([-1, 1]) * rng.uniform(0.5, 1.0)
                twig = [
                    (
                        x + 0.5 * m * np.cos(turn),
                        y,
                        z + 0.5 * m * np.sin(turn),
                        thick * 0.55 * (1 - 0.27 * m),
                    )
                    for m in range(4)
                ]
                edge.append(f.tube(twig, 40, 12))
        edge.append(
            f.tube(path, 110, 16, relief=lambda s, t: 0.12 * np.sin(4 * t + s * 2))
        )
    k.add("window_roots", f.gather(edge), wood, root)
    # the wall behind the roots
    q = np.linspace(0, 1, 40)
    rings = HOLE + 0.12 + 9 * q
    t = np.arange(180) * r.TAU / 180
    dent = 0.12 * np.sin(5 * t[None] + 6 * q[:, None]) + 0.1 * np.sin(
        13 * t[None] - 21 * q[:, None]
    )
    verts = np.stack(
        [rings[:, None] * np.cos(t), 0.42 + dent, rings[:, None] * np.sin(t)], -1
    ).reshape(-1, 3)
    faces = [face for face in f.skin(len(q), len(t)) if len(face) == 4]
    k.add(
        "window_wall",
        f.Shape(verts, faces, np.zeros(len(verts)), np.zeros(len(verts))),
        earth,
        root,
    )
    return root
