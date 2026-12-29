# ABOUTME: The six heads of the pictures 14-19, each with its glasses. All look to -y, eyes at z = 0.
# ABOUTME: Each function returns the empty that carries the head; "glass" objects are the lenses.
import numpy as np

import czesci as p
import glowa
import rzezba as z
import forma as f
import kit as k
from mathutils import noise as perlin

GOLD = ["#4A3A1C", "#94783E", "#D8C07E"]
STEEL = ["#2A2E30", "#6C7472", "#B9BEB2"]


def lens(name, form, parent, loc=(0, 0, 0), rot=(0, 0, 0), color="#05080A", slot=0):
    """Glass that later shows another picture: it writes its place to the pass "lens"."""
    n = k.shader(name)
    n(
        "ShaderNodeOutputAOV",
        {0: (float(slot == 0), float(slot == 1), 0.0, 1.0)},
        aov_name="lens",
    )
    n("ShaderNodeOutputMaterial", {0: n("ShaderNodeBsdfPrincipled",
      {"Base Color": k.rgba(color), "Roughness": 0.16, "Coat Weight": 0.5, "Coat Roughness": 0.05})})  # fmt: skip
    return k.add(name, form, n.material, parent, loc=loc, rot=rot)


def pane(rx, rz, bulge=0.12, power=2.0, notch=None, n=128, rings=26, lift=0.0):
    """Round or square glass in the plane y = 0 that bulges to -y. notch: (half width, height) for the nose."""
    edge = outline(rx, rz, power, notch, n, lift)
    q = np.linspace(0, 1, rings)[:, None]
    centre = np.array([0, 0.16 * rz + lift if notch else lift])
    flat = centre + (edge[None] - centre) * q[..., None]
    y = -bulge * (1 - q**2) * np.ones(n)
    verts = np.stack([flat[..., 0], y, flat[..., 1]], -1).reshape(-1, 3)
    faces = [g for g in f.skin(rings, n) if len(g) == 4]
    return f.Shape(verts, faces, np.repeat(q[:, 0], n), np.zeros(rings * n))


def outline(rx, rz, power=2.0, notch=None, n=128, lift=0.0):
    """Edge of a glass as (x, z). It starts at the right and goes up."""
    a = np.arange(n) * p.TAU / n
    c, s = np.cos(a), np.sin(a)
    x = rx * np.sign(c) * np.abs(c) ** (2 / power)
    h = rz * np.sign(s) * np.abs(s) ** (2 / power)
    if notch:
        wide, high = notch
        h = np.where(s < 0, h + high * np.exp(-((x / wide) ** 4)), h)
    return np.stack([x, h + lift], -1)


def frame(edge, r, y=0.0, steps=400, **more):
    points = [(x, y, h, r) for x, h in np.vstack([edge, edge[:1]])]
    return f.tube(points, steps, 12, closed=True, hint=(0, 1, 0), **more)


def round_glasses(
    parent,
    metal,
    radius=0.225,
    thick=0.012,
    y=-0.98,
    bar=False,
    color="#05080A",
    bulge=0.03,
):
    """Wire glasses. The lens 0 is on the right side of the picture."""
    root = k.empty("glasses", parent, (0, y, 0.0))
    wires = []
    for slot, s in ((0, 1), (1, -1)):
        x = glowa.EYES * s
        wires.append(f.turned(frame(outline(radius, radius), thick), 0, 0, (x, 0, 0)))
        lens(
            f"glass_{slot}",
            pane(radius, radius, bulge),
            root,
            (x, 0.0, 0),
            color=color,
            slot=slot,
        )
        out = x + s * radius
        wires.append(p.wire([(out, 0, 0.04), (out + 0.1 * s, 0.05, 0.05), (out + 0.2 * s, 0.3, 0.05), (0.8 * s, 0.75, 0.08),
                             (0.82 * s, 1.1, 0.02)], thick * 0.9))  # fmt: skip
        wires.append(f.ball(thick * 2.4, (out + 0.02 * s, 0, 0.04), 12, 12))
    inner = glowa.EYES - radius
    wires.append(
        p.wire(
            [
                (-inner, 0, 0.05),
                (-inner * 0.5, -0.03, 0.1),
                (inner * 0.5, -0.03, 0.1),
                (inner, 0, 0.05),
            ],
            thick,
        )
    )
    if bar:
        wires.append(
            p.wire(
                [
                    (-glowa.EYES - radius * 0.6, 0, radius * 0.86),
                    (0, -0.01, radius * 0.95),
                    (glowa.EYES + radius * 0.6, 0, radius * 0.86),
                ],
                thick * 0.8,
            )
        )
    k.add("glasses_wire", f.gather(wires), metal, root)
    return root


def rough(form, strength, scale, layers=3, seed=0.0):
    """Moves the skin in and out along its normals by noise."""
    quads = np.array(form.faces)
    v = form.verts
    normal = np.zeros_like(v)
    way = np.cross(v[quads[:, 2]] - v[quads[:, 0]], v[quads[:, 3]] - v[quads[:, 1]])
    for i in range(4):
        np.add.at(normal, quads[:, i], way)
    normal = f.unit(normal + 1e-12)
    dent = np.array(
        [perlin.fractal(tuple(q), 0.8, 2.0, layers) for q in v * scale + seed]
    )
    return f.Shape(v + normal * (strength * dent)[:, None], form.faces, form.s, form.c)


def fingerprints(form, mouth=(0, -0.7, -0.69)):
    """Attribute s for the lines of the skin: rings round the mouth and the eyes."""
    v = form.verts
    d = np.linalg.norm((v - mouth) * (0.8, 1, 1.2), axis=1)
    form.s = d + 0.05 * np.sin(5 * v[:, 0] + 3 * v[:, 2])
    form.c = np.arctan2(v[:, 0], -v[:, 1])
    return form


# --- picture 14: the orange face with one huge glass ---
def face_14():
    root = k.empty("face_14")
    skin = k.paint("f14_skin", ["#4E1D12", "#A5431C", "#D9702E", "#EE9A50"], scale=1.1, ribs=0.5, rib_rate=75, wrinkles=0.7,
                   dark="#2A0F14", rough=0.6, bump=0.6)  # fmt: skip
    form = glowa.face(
        0.0125, mouth=0.05, ears=False, neck=False, sad=0.02, wrinkles=0.7
    ).shape()
    k.add("f14_face", fingerprints(form), skin, root)
    metal = k.paint(
        "f14_metal", ["#20304E", "#5672A6", "#C2CDE6"], scale=3, rough=0.25, metal=0.6
    )
    glasses = k.empty("glasses", root, (0, -1.0, 0.06))
    shape = (0.78, 0.43, 2.5, (0.13, 0.36))
    lens("glass_0", pane(*shape[:2], 0.06, *shape[2:]), glasses)
    k.add("glasses_wire", frame(outline(*shape), 0.017), metal, glasses)
    hinges = []
    for s in (-1, 1):
        hinges += [
            f.box((0.2, 0.06, 0.075), (0.88 * s, 0.03, 0.02)),
            f.box((0.12, 0.05, 0.05), (1.02 * s, 0.08, 0.02)),
        ]
        hinges += [
            f.turned(
                f.lathe(
                    [
                        (-0.05, 0),
                        (-0.05, 0.035),
                        (0.02, 0.035),
                        (0.03, 0.02),
                        (0.03, 0),
                    ],
                    20,
                    20,
                ),
                -90,
                2,
                (0.86 * s, -0.02, 0.02),
            )
        ]
        hinges.append(
            p.wire(
                [(1.05 * s, 0.1, 0.02), (1.0 * s, 0.5, 0.03), (0.82 * s, 1.05, 0.05)],
                0.028,
            )
        )
        hinges.append(
            p.wire(
                [(0.8 * s, 0.02, 0.2), (0.9 * s, 0.02, 0.12), (0.97 * s, 0.04, 0.06)],
                0.012,
            )
        )
    k.add("glasses_hinges", f.gather(hinges), metal, glasses)
    # the hood: long folds that follow the top of the head
    folds = []
    for i in range(7):
        a = np.linspace(-15, 195, 24)
        q = 0.755 + 0.05 * i
        folds.append(f.tube([(q * 1.02 * np.cos(np.radians(t)), -0.2 + 0.1 * i, 0.2 + q * 1.04 * np.sin(np.radians(t)), 0.062) for t in a], 160, 14,
                            relief=f.folds(3, 0.08, i)))  # fmt: skip
    k.add("f14_hood", f.gather(folds), skin, root)
    return root


# --- picture 15: the bald head in the rain of balls ---
def face_15():
    root = k.empty("face_15")
    skin = k.paint("f15_skin", ["#2A2620", "#5E5346", "#8FA3A2", "#BCD0D2"], scale=0.8, ribs=0.25, rib_rate=50, wrinkles=0.8,
                   patches=("#5A3A26", 0.35), dark="#17120E", rough=0.55, bump=0.6)  # fmt: skip
    form = glowa.face(0.0135, heavy=0.4, sad=0.045, wrinkles=0.4).shape()
    k.add("f15_face", fingerprints(form), skin, root)

    def crown(v, n):
        x, y, h = v.T
        back = (y > -0.12 + 0.35 * np.maximum(h - 0.2, 0)) & (h > -0.75) & (h < 0.98)
        chops = (np.abs(x) > 0.42) & (y > -0.55) & (h < -0.35) & (h > -1.0)
        return np.where(back | chops, 1.0, 0.0) * (np.abs(x) > 0.1 * (y < 0.4))

    rng = np.random.default_rng(3)
    roots, ways = p.sow(form, 5200, crown, 1)
    long = rng.uniform(0.1, 0.42, len(roots)) * np.clip(
        0.55 + 0.5 * roots[:, 2] + 0.35 * roots[:, 1], 0.3, 1.2
    )
    ways = ways + rng.normal(0, 0.25, ways.shape) + (0, 0.25, 0.25)
    rust = k.paint(
        "f15_hair",
        ["#241510", "#5A2A1A", "#96482A", "#B96A3C"],
        scale=2.5,
        wrinkles=0.8,
        rough=0.9,
    )
    k.add(
        "f15_hair",
        p.hairs(roots, ways, long, 0.014, (0, 0.1, 0.12), 0.05, seed=2),
        rust,
        root,
    )
    round_glasses(
        root,
        k.paint("f15_wire", STEEL, scale=3, rough=0.25, metal=0.7),
        0.232,
        0.009,
        bar=True,
    )
    # shoulders of small machine parts, a collar and little levers
    body = z.Clay((-1.75, -1.0, -3.0), (1.75, 1.6, -1.35), 0.03)
    body.add(z.ball((0, 0.35, -2.75), (1.55, 0.95, 0.95)))
    trunk = body.shape()
    dark = k.paint(
        "f15_body",
        ["#1E1A14", "#54402A", "#8C6A44"],
        scale=1.5,
        wrinkles=1.0,
        patches=("#8C3A1E", 0.2),
        rough=0.7,
    )
    k.add("f15_body", trunk, dark, root)
    spots, normals = p.sow(
        trunk,
        1300,
        lambda v, n: (n[:, 2] > -0.1) & (np.hypot(v[:, 0], v[:, 1] - 0.3) > 0.55),
        4,
    )
    k.add(
        "f15_crust",
        p.crust(spots, normals, rng.uniform(0.04, 0.1, len(spots)), 5, (1, 0.2, 0)),
        dark,
        root,
    )
    collar = [f.tube([(q * np.cos(t), 0.3 + 0.95 * q * np.sin(t), -1.83 - 0.06 * i - 0.16 * np.sin(-t), 0.035) for t in np.linspace(0, p.TAU, 40)], 200, 10, closed=True)
              for i, q in enumerate((0.6, 0.72, 0.85))]  # fmt: skip
    for x, y in ((-1.2, 0.1), (-0.95, -0.15), (-0.8, 0.2), (0.95, 0.0), (1.15, 0.3)):
        h = -2.75 + 0.95 * np.sqrt(1 - (x / 1.55) ** 2 - ((y - 0.35) / 0.95) ** 2)
        collar += [
            p.wire([(x, y, h - 0.05), (x + 0.05, y, h + 0.22)], 0.022),
            f.ball(0.05, (x + 0.05, y, h + 0.25), 12, 12),
        ]
    k.add(
        "f15_collar",
        f.gather(collar),
        k.paint(
            "f15_brass",
            ["#3A2A18", "#80603A", "#C09A62"],
            scale=3,
            rough=0.4,
            metal=0.3,
        ),
        root,
    )
    return root


# --- picture 16: the head that grows roots, in a ring of coral ---
def face_16():
    root = k.empty("face_16")
    skin = k.paint("f16_skin", ["#221A14", "#5A4A34", "#988262", "#C9B78E"], scale=1.0, cracks=0.75, crack_scale=12, wrinkles=1.0,
                   dark="#0E0A08", rough=0.7, low=None, bump=1.0)  # fmt: skip
    form = glowa.face(0.0135, heavy=1.0, mouth=0.035, sad=0.05, wrinkles=2.0).shape()
    k.add("f16_face", rough(fingerprints(form), 0.02, 5.0), skin, root)
    moss = k.paint(
        "f16_moss",
        ["#0F0E0A", "#2E2A1C", "#5E5638", "#8C7E58"],
        scale=3,
        wrinkles=1.0,
        rough=0.9,
    )
    rng = np.random.default_rng(8)

    def scalp(v, n):
        _, y, h = v.T
        return np.where(
            (h > 0.62 + 0.35 * np.minimum(-y, 0.3)) | ((y > 0.12) & (h > -0.4)),
            1.0,
            0.0,
        ) * (h < 1.3)

    roots, ways = p.sow(form, 6500, scalp, 2)
    ways = ways + rng.normal(0, 0.5, ways.shape)
    k.add(
        "f16_hair",
        p.hairs(
            roots,
            ways,
            rng.uniform(0.06, 0.2, len(roots)),
            0.011,
            (0, 0, 0.1),
            0.25,
            seed=3,
        ),
        moss,
        root,
    )

    def beard(v, n):
        x, y, h = v.T
        low = (h < -0.42 + 0.35 * np.minimum(np.abs(x), 0.6)) & (h > -1.35) & (y < 0.3)
        lips = (np.abs(x) < 0.27) & (h > -0.8) & (h < -0.58)
        nose = (np.abs(x) < 0.17) & (h > -0.52)
        return np.where(low & ~lips & ~nose, 1.0, 0.0)

    roots, ways = p.sow(form, 4200, beard, 4)
    k.add("f16_beard", p.hairs(roots, ways + rng.normal(0, 0.3, ways.shape) + (0, 0, -0.4), rng.uniform(0.05, 0.24, len(roots)), 0.011,
                               (0, 0, -0.45), 0.22, seed=5), moss, root)  # fmt: skip
    # long pale threads that float from the crown
    roots, ways = p.sow(form, 34, scalp, 9)
    pale = k.paint("f16_thread", ["#5E6A60", "#9AA592", "#C4C8B0"], scale=2, rough=0.6)
    threads = k.add(
        "f16_threads",
        p.hairs(
            roots,
            ways + (0, 0, 0.5),
            rng.uniform(0.5, 0.95, 34),
            0.012,
            (0, 0, 0.15),
            0.11,
            24,
            6,
            7,
        ),
        pale,
        root,
    )
    threads["soft"] = 1
    round_glasses(
        root,
        k.paint("f16_wire", STEEL, scale=3, rough=0.3, metal=0.6),
        0.235,
        0.014,
        color="#0A5C96",
    )
    cloth = k.paint(
        "f16_cloth",
        ["#1C1512", "#3E302A", "#6A5448"],
        scale=1.0,
        wrinkles=0.8,
        rough=0.9,
    )
    shoulders = f.tube([(-1.1, 0.5, -2.55, 0.3), (-0.6, 0.35, -2.15, 0.5), (0, 0.25, -2.05, 0.62), (0.6, 0.35, -2.15, 0.5), (1.1, 0.5, -2.55, 0.3)], 120, 60,
                       relief=f.cloth(3, 0.05, 3))  # fmt: skip
    k.add("f16_shoulders", shoulders, cloth, root)
    return root


def coral_ring(radius=2.6):
    """The broken ring of red porous growths. It lies in the plane y = 0; the gap is at the upper right."""
    root = k.empty("coral")
    red = k.paint(
        "coral",
        ["#2E0C08", "#742012", "#A83A1C", "#C9602E"],
        scale=1.0,
        cracks=1.0,
        crack_scale=19,
        wrinkles=1.0,
        dark="#1E0806",
        rough=0.9,
    )
    rng = np.random.default_rng(5)
    c = z.Clay((-radius - 1, -0.8, -radius - 1), (radius + 1, 0.8, radius + 1), 0.036)
    path = []
    for a in np.arange(62, 318, 9.0):
        q = radius + 0.12 * np.sin(a * 0.11)
        path.append(
            (
                q * np.cos(np.radians(a)),
                0,
                q * np.sin(np.radians(a)),
                0.12 + 0.05 * np.sin(a * 0.3),
            )
        )
    c.add(z.limb(path, 70))
    knots = [(75, 0.4), (95, 0.62), (113, 0.48), (128, 0.42), (143, 0.5), (158, 0.34), (170, 0.4), (186, 0.6), (204, 0.42),
             (222, 0.44), (262, 0.3), (274, 0.34), (338, 0.44), (352, 0.34)]  # fmt: skip
    for a, size in knots:
        q = radius + rng.uniform(-0.05, 0.15)
        c.add(
            z.ball(
                (
                    q * np.cos(np.radians(a)),
                    rng.uniform(-0.1, 0.1),
                    q * np.sin(np.radians(a)),
                ),
                size * rng.uniform(0.9, 1.1, 3),
            ),
            0.22,
        )
    form = rough(c.shape(), 0.07, 5.0, 4)
    k.add("coral_ring", form, red, root)
    spots, ways = p.sow(form, 9000, None, 6)
    long = rng.uniform(0.03, 0.13, len(spots)) * np.where(
        rng.random(len(spots)) < 0.04, 3.2, 1
    )
    k.add(
        "coral_hair",
        p.hairs(
            spots,
            ways + rng.normal(0, 0.4, ways.shape),
            long,
            0.011,
            (0, 0, -0.1),
            0.2,
            seed=7,
        ),
        red,
        root,
    )
    return root


def urchin(name, parent, loc, size):
    """A red ball with long wavy hairs."""
    root = k.empty(name, parent, loc, size=size)
    red = k.paint(
        name,
        ["#2E0C08", "#8C2A16", "#C2502A"],
        scale=1.0 / size,
        cracks=0.8,
        crack_scale=7,
        wrinkles=1.0,
        rough=0.9,
    )
    ways = p.spread(90)
    k.add(f"{name}_ball", f.ball(1.0, steps=50, sides=50), red, root)
    rng = np.random.default_rng(2)
    k.add(
        f"{name}_hair",
        p.hairs(
            ways * 0.95,
            ways,
            rng.uniform(0.5, 1.2, 90),
            0.05,
            (0, 0, 0),
            0.12,
            14,
            5,
            3,
        ),
        red,
        root,
    )
    return root


# --- picture 17: the bearded face in the hanging helmet ---
def face_17():
    root = k.empty("face_17")
    skin = k.paint(
        "f17_skin",
        ["#5A3424", "#A46A48", "#D09A70", "#E6BC92"],
        scale=1.0,
        ribs=0.2,
        rib_rate=60,
        wrinkles=0.6,
        dark="#2E1610",
        rough=0.55,
        bump=0.5,
    )
    form = glowa.face(0.0135, heavy=0.4, sad=0.01, neck=False, wrinkles=1.3).shape()
    k.add("f17_face", fingerprints(form), skin, root)
    rng = np.random.default_rng(6)
    blond = k.paint(
        "f17_beard",
        ["#3E2C18", "#8C6A40", "#C4A06A", "#E2C894"],
        scale=4,
        wrinkles=0.5,
        rough=0.7,
    )

    def beard(v, n):
        x, y, h = v.T
        chin = (h < -0.8 + 0.5 * np.maximum(np.abs(x) - 0.2, 0)) & (y < -0.05)
        lip = (
            (h < -0.47 - 0.25 * np.abs(x))
            & (h > -0.62 - 0.3 * np.abs(x))
            & (np.abs(x) < 0.36)
            & (y < -0.6)
        )
        return np.where(chin, 1.0, 0.0) + np.where(lip, 3.5, 0.0)

    roots, ways = p.sow(form, 9000, beard, 2)
    lip = roots[:, 2] > -0.72
    ways = (
        ways * 0.6
        + np.stack(
            [
                np.sign(roots[:, 0]) * np.where(lip, 0.9, 0.12),
                np.full(len(roots), -0.1),
                np.where(lip, -0.45, -0.8),
            ],
            -1,
        )
        + rng.normal(0, 0.14, ways.shape)
    )
    k.add(
        "f17_beard",
        p.hairs(
            roots,
            ways,
            np.where(lip, 0.2, 0.36) * rng.uniform(0.5, 1.1, len(roots)),
            0.006,
            (0, 0, -0.22),
            0.05,
            seed=4,
        ),
        blond,
        root,
    )
    brow = lambda v, n: np.where(
        (np.abs(v[:, 2] - 0.19) < 0.035)
        & (np.abs(v[:, 0]) > 0.1)
        & (np.abs(v[:, 0]) < 0.5)
        & (v[:, 1] < -0.4),
        1.0,
        0.0,
    )
    roots, ways = p.sow(form, 700, brow, 3)
    k.add(
        "f17_brows",
        p.hairs(
            roots,
            ways + np.sign(roots[:, :1]) * (0.9, 0, 0.2),
            0.12,
            0.006,
            (0, 0, -0.1),
            0.05,
        ),
        blond,
        root,
    )
    fringe = lambda v, n: np.where((v[:, 2] > 0.75) & (v[:, 1] < 0.2), 1.0, 0.0)
    roots, ways = p.sow(form, 2600, fringe, 3)
    k.add(
        "f17_hair",
        p.hairs(roots, ways + (0, -0.6, -0.7), 0.3, 0.007, (0, -0.1, -0.4), 0.04),
        blond,
        root,
    )
    round_glasses(
        root,
        k.paint("f17_wire", GOLD, scale=3, rough=0.25, metal=0.6),
        0.215,
        0.011,
        y=-1.0,
    )

    # the helmet: a dome, a wide window, a heavy collar
    olive = k.paint(
        "f17_shell",
        ["#2C2C1E", "#5E5E44", "#8A8866", "#B2AA84"],
        scale=0.9,
        wrinkles=0.7,
        patches=("#6A4A2A", 0.15),
        rough=0.5,
        coat=0.15,
    )
    c = z.Clay((-1.75, -1.75, -2.35), (1.75, 1.75, 1.85), 0.026)
    c.add(z.ball((0, 0.05, 0.35), (1.22, 1.38, 1.3)))
    c.add(z.limb([(0, 0.05, 0.3, 1.24), (0, 0.05, -0.95, 1.24)]), 0.1)
    c.cut(z.ball((0, 0.05, 0.3), (1.08, 1.22, 1.16)), 0)
    c.cut(z.limb([(0, 0.05, 0.3, 1.09), (0, 0.05, -1.0, 1.09)]), 0)
    c.cut(z.slab((0, -1.3, -0.16), (1.78, 1.9, 1.75), 0.35), 0.04)  # the window
    c.cut(z.limb([(0, -1.0, -0.9, 0.66), (0, -1.6, -0.9, 0.66)]), 0.1)
    c.cut(z.slab((0, 0, -2.6), (4, 4, 1.7), 0), 0.02)
    k.add("f17_dome", c.shape(), olive, root)
    pitted = [f.tube(f.ring(0.96, 0.92, 0.045, -2, 182, 40), 160, 14)]
    pitted[0].verts += (0, -0.92, 0.1)
    round_ = np.linspace(0, p.TAU, 50)
    for q, h, r in (
        (1.3, -1.32, 0.12),
        (1.42, -1.5, 0.15),
        (1.36, -1.72, 0.13),
        (1.15, -1.9, 0.12),
    ):
        pitted.append(
            f.tube(
                [
                    (
                        q * np.cos(t),
                        0.05 + q * 0.98 * np.sin(t),
                        h - 0.13 * np.maximum(-np.sin(t), 0),
                        r,
                    )
                    for t in round_
                ],
                260,
                20,
                closed=True,
            )
        )
    bowl = f.turned(
        f.lathe(
            [(-2.35, 0), (-2.33, 0.25), (-2.2, 0.75), (-1.95, 1.18), (-1.7, 1.3)],
            40,
            80,
            hollow=True,
        ),
        -90,
        1,
    )
    pitted.append(bowl)
    for s in (-1, 1):
        pitted += [
            f.box((0.24, 0.42, 0.3), (1.17 * s, -0.55, 0.42)),
            f.box((0.2, 0.3, 0.2), (1.36 * s, -0.4, -1.42)),
        ]
        pitted.append(
            f.turned(
                f.lathe(
                    [
                        (0, 0),
                        (0, 0.16),
                        (0.25, 0.16),
                        (0.32, 0.1),
                        (0.5, 0.1),
                        (0.5, 0),
                    ],
                    24,
                    20,
                ),
                0 if s > 0 else 180,
                2,
                (1.4 * s, 0, -1.5),
            )
        )
    pitted += [
        f.box((0.36, 0.5, 1.7), (1.33, 0.25, -0.05)),
        f.box((0.26, 0.4, 0.5), (1.2, 0.2, 0.95)),
    ]
    k.add("f17_collar", f.gather(pitted), olive, root)
    rng = np.random.default_rng(4)
    ring = [(rng.uniform(0, p.TAU), rng.uniform(-1.85, -1.4)) for _ in range(330)]
    spots = np.array(
        [
            (1.5 * np.cos(t), 0.05 + 1.47 * np.sin(t), h - 0.13 * max(-np.sin(t), 0))
            for t, h in ring
        ]
    )
    ways = f.unit((spots - (0, 0.05, 0)) * (1, 1, 0) + 1e-9)
    side = rng.uniform((1.5, 0.0, -0.8), (1.52, 0.5, 0.75), (70, 3))
    k.add(
        "f17_crust",
        p.crust(
            np.vstack([spots, side]),
            np.vstack([ways, np.tile((1.0, 0, 0), (70, 1))]),
            0.075,
            3,
            (0, 0, 1),
        ),
        olive,
        root,
    )
    ribs = lambda s, t: 0.13 * np.sign(np.sin(s * 75))
    hoses = []
    for s in (-1, 1):
        hoses += [f.tube([(1.02 * s, -0.9, 0.2, 0.06), (1.05 * s, -0.95, -0.4, 0.06), (0.98 * s, -1.05, -0.95, 0.065), (0.72 * s, -1.33, -1.5, 0.065)], 320, 16, relief=ribs),
                  f.tube([(0.98 * s, -1.0, -0.42, 0.075), (0.72 * s, -1.12, -0.45, 0.075)], 60, 16, relief=ribs),
                  f.tube([(1.3 * s, -0.5, 0.3, 0.06), (1.36 * s, -0.55, -0.4, 0.06), (1.33 * s, -0.5, -1.3, 0.06)], 320, 16, relief=ribs)]  # fmt: skip
    k.add(
        "f17_hoses",
        f.gather(hoses),
        k.paint(
            "f17_hose", ["#262A24", "#5E6A5E", "#A4AE98"], scale=2, rough=0.4, metal=0.3
        ),
        root,
    )
    hang = k.empty("chain", root, (0, -0.35, -2.3))
    k.add(
        "chain_links",
        p.chain(30, 0.085),
        k.paint(
            "chain", ["#1A1814", "#4A463A", "#8A8468"], scale=4, rough=0.5, metal=0.4
        ),
        hang,
    )
    return root


# --- picture 19: the ball machine with a face and rods ---
VISOR_19 = (0.52, -1.72, 0.32)


def rods(count=44, seed=4):
    """Directions and lengths of the rods; none of them hides the face."""
    ways = p.spread(170, seed)
    x, y, h = ways.T
    good = ways[(np.abs(y) < 0.62) & (y > -0.55) & ~((h < -0.55) & (np.abs(x) < 0.5))]
    rng = np.random.default_rng(seed)
    pick = rng.permutation(len(good))[:count]
    return good[pick], rng.uniform(1.5, 3.4, count)


def machine_19(rod_paint=None):
    root = k.empty("face_19")
    skin = k.paint(
        "f19_skin",
        ["#1E120A", "#5A3A20", "#946238", "#B98A58"],
        scale=1.2,
        ribs=0.9,
        rib_rate=40,
        bands=0.5,
        wrinkles=1.0,
        dark="#0E0806",
        rough=0.7,
    )
    form = glowa.face(0.0145, heavy=0.6, ears=False, neck=False, wrinkles=1.0).shape()
    face = k.empty("f19_face_root", root, (VISOR_19[0], -0.72, 0.28), size=0.95)
    k.add("f19_face", fingerprints(form), skin, face)
    bronze = k.paint(
        "f19_crust",
        ["#14100A", "#3E3020", "#6E5636", "#A4875A"],
        scale=1.6,
        wrinkles=1.0,
        patches=("#5A2A18", 0.2),
        rough=0.55,
        metal=0.15,
    )
    pale = k.paint(
        "f19_hide",
        ["#6A5434", "#A88C5A", "#D2BC88", "#E6D6AC"],
        scale=0.7,
        wrinkles=0.8,
        low=None,
        rough=0.9,
        sheen=0.3,
    )
    R = 1.62
    c = z.Clay((-1.9, -1.9, -1.9), (1.9, 1.9, 1.9), 0.034)
    c.add(z.ball((0, 0, 0), R))
    c.cut(z.ball((0.52, -1.5, 0.0), (0.68, 1.15, 0.98)), 0.05)
    hide = c.shape()
    k.add("f19_hide", hide, pale, root)
    rng = np.random.default_rng(9)

    def front(v, n):
        x, y, h = v.T
        hole = ((x - 0.52) / 0.78) ** 2 + (h / 1.08) ** 2 < 1
        return np.where(
            (np.linalg.norm(v, axis=1) > R - 0.05)
            & (y < 0.25)
            & ~(hole & (y < -0.5))
            & (h < 0.95 - 0.55 * np.minimum(x + 0.6, 0) * -1),
            1.0,
            0.0,
        )

    spots, ways = p.sow(hide, 2600, front, 7)
    k.add(
        "f19_crust",
        p.crust(spots, ways, 0.05 + 0.1 * rng.random(len(spots)) ** 2, 8, (0, 0, 1)),
        bronze,
        root,
    )
    fur, ways = p.sow(
        hide,
        7000,
        lambda v, n: np.where(
            (np.linalg.norm(v, axis=1) > R - 0.05)
            & ((v[:, 1] > 0.0) | (v[:, 2] > 0.8) | (v[:, 2] < -0.95)),
            1.0,
            0.0,
        ),
        3,
    )
    k.add(
        "f19_fur",
        p.hairs(
            fur,
            ways + rng.normal(0, 0.3, ways.shape),
            rng.uniform(0.05, 0.14, len(fur)),
            0.007,
            (0, 0, -0.3),
            0.1,
        ),
        pale,
        root,
    )
    # the arch round the face, big pipes, eyes like shells
    arch = [
        (
            0.52 + 0.74 * np.cos(t),
            -1.32 - 0.12 * np.sin(2 * t) ** 2,
            0.02 + 1.03 * np.sin(t),
            0.085,
        )
        for t in np.linspace(0, p.TAU, 40)
    ]
    metal = [f.tube(arch, 400, 18, closed=True, relief=lambda s, t: 0.16 * np.sign(np.sin(s * 34)) * (np.cos(t) > 0)),
             f.tube([(x, y - 0.12, h, 0.045) for x, y, h, _ in arch], 300, 10, closed=True)]  # fmt: skip
    for i in range(5):
        x = -0.95 + 0.13 * i
        y = -np.sqrt(R**2 - x**2 - 0.2) - 0.02
        metal.append(
            f.tube(
                [
                    (x, y + 0.12, 0.72, 0.05),
                    (x, y - 0.08, 0.25, 0.055),
                    (x, y - 0.02, -0.35, 0.05),
                ],
                200,
                12,
                relief=lambda s, t: 0.15 * np.sign(np.sin(s * 60)),
            )
        )
    metal += [f.turned(f.tube(f.ring(0.36, 0.36, 0.05, n=41), 200, 12, closed=True, relief=lambda s, t: 0.2 * np.sign(np.sin(s * 40))), 0, 0, (0.75, -1.0, 1.5)),
              p.wire([(0.75, -1.0, 1.1), (0.72, -1.05, 0.9)], 0.09), f.box((0.5, 0.18, 0.2), (0.75, -1.05, 1.05)), f.box((0.5, 0.2, 0.14), (0.62, -1.55, -0.98)),
              p.wire([(-1.35, -0.9, -0.62), (-1.75, -1.15, -0.72)], 0.11)]  # fmt: skip
    k.add("f19_metal", f.gather(metal), bronze, root)
    for i, (x, h, q, long) in enumerate(
        (
            (-0.42, 0.72, 0.3, 1.4),
            (-0.5, -0.95, 0.34, 0.8),
            (-1.5, -0.1, 0.38, 1.9),
            (0.75, 1.5, 0.17, 0.8),
            (1.55, -0.3, 0.3, 1.2),
        )
    ):
        y = -np.sqrt(max(R**2 - x**2 - h**2, 0.25))
        eye = k.empty(
            f"f19_eye_{i}",
            root,
            (x, y if i != 3 else -1.05, h),
            rot=(0, 0, np.degrees(np.arctan2(x, -y)) * 0.6),
        )
        k.add(
            f"f19_cone_{i}",
            f.shell(q, turns=7, growth=1.45, spire=long, deep=0.7),
            pale,
            eye,
        )
        k.add(
            f"f19_pupil_{i}",
            f.ball(q * 0.22, (0, -q * long * 0.8, 0)),
            k.glass("f19_black", "#120806", 0.1),
            eye,
        )
    # rods with knots; s runs from the tip (0) to the ball
    ways, long = rods()
    knots = []
    sticks = []
    for way, reach in zip(ways, long, strict=True):
        tip, foot = way * (R + reach), way * (R - 0.1)
        stick = f.tube(
            [(*tip, 0.014), (*(tip * 0.5 + foot * 0.5), 0.018), (*foot, 0.026)], 60, 7
        )
        sticks.append(stick)
        for t in rng.uniform(0.1, 1, 3):
            q = rng.uniform(0.03, 0.055)
            a, b = (
                foot + (tip - foot) * t,
                foot + (tip - foot) * min(t + rng.uniform(0.03, 0.12), 1.02),
            )
            knots.append(
                f.tube(
                    [(*a, q), (*b, q)],
                    24,
                    9,
                    relief=lambda s, t: 0.25 * np.sign(np.sin(s * 90)),
                )
            )
    k.add("f19_rods", f.gather(sticks), rod_paint or bronze, root)
    k.add("f19_knots", f.gather(knots), bronze, root)
    for i, (x, long) in enumerate(
        ((-0.85, 0.75), (-0.45, 1.15), (0.1, 0.55), (0.85, 1.0))
    ):
        top = -np.sqrt(R**2 - x**2) + 0.25
        tail = [
            (x, 0, top, 0.17),
            (x - 0.04, 0, top - 0.3 * long, 0.13),
            (x + 0.03, 0, top - 0.7 * long, 0.07),
            (x, 0, top - long - 0.2, 0.012),
        ]
        k.add(
            f"f19_root_{i}",
            f.tube(tail, 80, 16, relief=f.folds(9, 0.25, i)),
            bronze,
            root,
        )
    # the visor
    glasses = k.empty("glasses", root, (VISOR_19[0], -1.78, VISOR_19[2]))
    lens("glass_0", pane(0.5, 0.29, 0.05, 6.0), glasses)
    k.add(
        "glasses_wire",
        frame(outline(0.5, 0.29, 6.0), 0.028),
        k.paint(
            "f19_rim", ["#2A2218", "#6A5C44", "#B4A47C"], scale=3, rough=0.35, metal=0.4
        ),
        glasses,
    )
    return root
