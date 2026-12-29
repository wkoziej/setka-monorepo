# ABOUTME: The buildings of the pictures 14 and 20-22: rust tower, flying castle, ramp, pyramid of sun and moon.
# ABOUTME: Each function returns the empty that carries the building; the viewer is at -y.
from itertools import pairwise

import numpy as np

import czesci as p
import rzezba as z
import forma as f
import glowy
import kit as k

SAND = ["#4E3A20", "#8A6C3C", "#B8965A", "#D8BC80"]


def tower(parent=None):
    """The rusty tower of picture 14: 10 high with its masts, 2.4 wide, its foot at z = 0."""
    root = k.empty("tower", parent)
    rust = k.paint(
        "tower",
        ["#2E120A", "#74301A", "#B0542C", "#D07C48"],
        scale=0.7,
        wrinkles=1.0,
        patches=("#4A5048", 0.2),
        rough=0.8,
    )
    trunk = f.upright(f.lathe([(-0.2, 0), (-0.2, 1.25), (3, 1.2), (5.6, 1.18), (6.2, 1.25), (6.3, 0.95), (7.1, 0.85), (7.15, 0.5), (7.2, 0)], 160, 72,
                              relief=lambda s, t: 0.05 * np.sign(np.sin(11 * t)) + 0.03 * np.sin(s * 9)))  # fmt: skip
    k.add("tower_trunk", trunk, rust, root)
    spots, ways = p.sow(
        trunk, 1500, lambda v, n: np.where((v[:, 2] > 0) & (v[:, 1] < 0.4), 1.0, 0.0), 2
    )
    rng = np.random.default_rng(2)
    k.add(
        "tower_crust",
        p.crust(spots, ways, 0.07 + 0.16 * rng.random(len(spots)) ** 2, 3, (0, 0, 1)),
        rust,
        root,
    )
    masts = []
    for i in range(17):
        a, q = rng.uniform(0, p.TAU), rng.uniform(0.2, 1.1)
        x, y, low, high = q * np.cos(a), 0.6 * q * np.sin(a), 6.0, rng.uniform(7.2, 8.6)
        masts.append(p.wire([(x, y, low), (x, y, high)], 0.03, 10, 6))
        for _ in range(3):
            h, w = rng.uniform(6.8, high), rng.uniform(0.1, 0.45)
            masts.append(p.wire([(x - w, y, h), (x + w, y, h)], 0.018, 6, 5))
    masts.append(
        f.upright(
            f.lathe(
                [
                    (6.9, 0.5),
                    (7.4, 0.42),
                    (7.5, 0.3),
                    (8.6, 0.24),
                    (8.7, 0.32),
                    (8.9, 0.12),
                    (10, 0.02),
                ],
                60,
                12,
            )
        )
    )
    k.add("tower_masts", f.gather(masts), rust, root)
    return root


# --- picture 20 ---
def castle(parent=None):
    """The castle of sand on half a ball: 6 wide, from z = -2.6 to 5.4. "castle_lights" are its windows."""
    root = k.empty("castle", parent)
    c = z.Clay((-3.3, -2.7, -2.9), (3.3, 2.7, 5.2), 0.045)
    bowl = z.Clay((-3.3, -2.7, -2.9), (3.3, 2.7, 5.2), 0.045)
    bowl.add(z.ball((0, 0, 0), (3.05, 2.35, 2.15))).add(
        z.limb([(0.2, 0, -1.7, 0.95), (0.2, 0, -2.7, 0.55)]), 0.6
    )
    bowl.cut(z.slab((0, 0, 1.6), (8, 8, 3.2), 0), 0.03)
    blocks = [(0.2, 0.2, 0.95, 0.95, 4.2), (0.22, 0.2, 0.62, 0.62, 4.75), (-0.75, 0.2, 1.2, 1.2, 3.35), (-1.45, 0.15, 0.9, 1.2, 2.5),
              (-2.05, 0.1, 0.8, 1.0, 1.75), (-2.55, 0, 0.6, 0.8, 1.0), (1.0, 0.0, 1.1, 1.5, 3.0), (1.05, 0.3, 0.8, 0.8, 3.35), (1.65, 0.1, 0.8, 1.3, 2.35),
              (2.1, 0.1, 0.7, 1.1, 1.7), (2.5, 0.1, 0.6, 0.9, 1.05), (0.75, -0.75, 0.6, 0.6, 2.55), (-0.2, -0.45, 0.8, 0.7, 2.3)]  # fmt: skip
    for x, y, w, d, h in blocks:
        c.add(z.slab((x, y, h / 2 - 0.1), (w, d, h + 0.2), 0.03), 0.02)
    c.add(z.limb([(0.22, 0.2, 4.7, 0.3), (0.22, 0.2, 5.1, 0.03)]), 0.05)
    c.add(
        z.limb(
            [
                (1.35, 0.2, 3.2, 0.13),
                (1.35, 0.2, 3.5, 0.22),
                (1.35, 0.2, 3.75, 0.2),
                (1.35, 0.2, 3.95, 0.05),
            ]
        ),
        0.03,
    )
    for x, y, size, h in (
        (-0.85, -1.15, 0.5, 1.15),
        (1.15, -1.45, 0.42, 0.4),
        (1.95, -1.15, 0.42, 0.42),
        (-2.3, -0.75, 0.4, 0.6),
        (-1.5, -0.95, 0.42, 0.75),
        (0.2, -1.3, 0.5, 0.7),
    ):
        c.add(z.ball((x, y, 0), (size, size, h)), 0.18)
    c.d = np.minimum(c.d, bowl.d)
    c.cut(z.limb([(-0.1, -1.0, 2.6, 0.24), (-0.1, -0.95, 1.7, 0.26)]), 0.04)
    spots, ways = p.sow(
        c.shape(),
        230,
        lambda v, n: np.where((v[:, 1] < 0.2) & (np.abs(n[:, 2]) < 0.6), 1.0, 0.0),
        11,
    )
    rng = np.random.default_rng(11)
    size = 0.035 + 0.085 * rng.random(230) ** 1.8
    for q, way, r in zip(spots, ways, size, strict=True):
        c.cut(z.limb([(*(q + way * 0.05), r), (*(q - way * 2.2 * r), r)]), 0.012)
    form = glowy.rough(c.shape(), 0.05, 2.4, 5)
    form.verts[:, :2] *= 1 + 0.006 * np.sign(np.sin(form.verts[:, 2:3] * 34))
    sand = k.paint(
        "castle",
        SAND,
        scale=1.2,
        ribs=0.35,
        rib_rate=16,
        cracks=0.0,
        wrinkles=1.0,
        patches=("#6A4E28", 0.15),
        dark="#2A1C10",
        rough=0.95,
    )
    k.add("castle_body", form, sand, root)
    big = np.argsort(-size)[:100]
    big = big[np.argsort(spots[big, 2])]
    lights = []
    for i, j in enumerate(big):
        lamp = f.ball(size[j] * 0.95, spots[j] - ways[j] * 1.25 * size[j], 10, 12)
        lamp.s[:] = spots[j, 2]
        lights.append(lamp)
    k.add(
        "castle_lights",
        f.gather(lights),
        k.paint("castle_glass", ["#0E0A08", "#1E1A18", "#4A4A46"], scale=6, rough=0.2),
        root,
    )
    ribs = lambda s, t: 0.18 * np.sin(s * 60)
    trunks = [[(-0.05, -0.85, 1.75, 0.07), (-0.35, -1.3, 0.9, 0.08), (-0.75, -1.55, 0.05, 0.13)], [(1.0, -1.0, 1.7, 0.09), (0.75, -1.4, 0.9, 0.1), (0.3, -1.75, 0.02, 0.15)],
              [(0.05, -1.1, 1.0, 0.07), (-0.15, -1.5, 0.45, 0.08), (-0.35, -1.75, 0.02, 0.12)], [(-1.75, -0.6, 1.5, 0.05), (-1.75, -0.95, 0.8, 0.07), (-1.8, -1.2, 0.02, 0.14)]]  # fmt: skip
    k.add(
        "castle_trunks",
        f.gather([f.tube(t, 200, 16, relief=ribs) for t in trunks]),
        k.paint(
            "castle_trunk", ["#5A4A34", "#A08C68", "#D0BE98"], scale=1.5, rough=0.8
        ),
        root,
    )
    masts = []
    for x, y, low, high in ((0.95, 0.3, 3.3, 4.9), (1.1, 0.2, 3.3, 5.35), (1.2, 0.3, 3.2, 4.4), (1.35, 0.2, 3.9, 4.6), (1.8, 0.1, 2.3, 3.5), (2.2, 0.1, 1.6, 3.2),
                            (2.55, 0.1, 1.0, 2.7), (-2.1, 0.1, 1.7, 3.0), (-2.0, 0, 1.7, 2.2), (-1.0, 0.2, 3.3, 3.8), (2.35, -0.1, 1.0, 1.9)):  # fmt: skip
        masts.append(
            f.tube(
                [
                    (x, y, low - 0.1, 0.07),
                    (x, y, low + 0.3, 0.035),
                    (x + 0.02, y, high, 0.012),
                ],
                120,
                8,
                relief=lambda s, t: 0.35 * np.sin(s * 50),
            )
        )
    k.add(
        "castle_masts",
        f.gather(masts),
        k.paint("castle_mast", ["#4A2A1C", "#9A6A4A", "#C8A888"], scale=3, rough=0.7),
        root,
    )
    return root


# --- picture 21 ---
TOP, FOOT, DEEP = (
    5.2,
    4.6,
    1.7,
)  # height, length of the slope, depth of the block behind it
ROWS = 11


def slope(x):
    return TOP * np.clip(1 - x / FOOT, 0, 1) ** 1.55


def half_width(h):
    return 1.0 + 0.95 * (1 - np.clip(h, 0, TOP) / TOP)


def ramp(parent=None):
    """The ramp with sunk tools. It falls to +x. "lever" is the empty of the handle, "tools" have s = row."""
    root = k.empty("ramp", parent)
    c = z.Clay((-DEEP - 1.1, -2.3, -0.4), (FOOT + 0.8, 2.3, TOP + 0.75), 0.04)

    def body(q):
        x, y, h = q[..., 0], q[..., 1], q[..., 2]
        steep = TOP * 1.55 / FOOT * np.clip(1 - x / FOOT, 0, 1) ** 0.55
        over = (h - np.where(x < 0, TOP, slope(x))) / np.sqrt(
            1 + np.where(x < 0, 0, steep) ** 2
        )
        behind = (-x - DEEP - 0.55 * (1 - h / TOP)) * 0.98
        return (
            np.maximum(
                np.maximum(over, np.abs(y) - half_width(h)),
                np.maximum(behind, -h - 0.35),
            )
            - 0.02
        )

    c.add(
        (body, np.array((-DEEP - 0.9, -2.2, -0.35)), np.array((FOOT + 0.7, 2.2, TOP)))
    )
    c.add(z.slab((-0.75, 0, TOP + 0.22), (1.15, 1.25, 0.6), 0.05), 0.03)

    def joints(q):
        x, y, h = q.T
        side = np.abs(y) > half_width(h) - 0.12
        row = np.floor(h / 0.86)
        line = np.minimum(
            np.abs(h - 0.86 * np.rint(h / 0.86)),
            np.abs((x + 0.45 * row) % 0.95 - 0.475),
        )
        return np.where(side, -0.05 * np.exp(-((line / 0.035) ** 2)), 0.0)

    c.carve(joints)
    form = glowy.rough(c.shape(), 0.06, 1.8, 5)
    sand = k.paint(
        "ramp",
        ["#4A2E18", "#8E6230", "#C08E48", "#DCB46C"],
        scale=1.0,
        wrinkles=1.0,
        dark="#24140C",
        rough=0.95,
    )
    k.add("ramp_body", form, sand, root)
    clay = k.paint(
        "ramp_tools",
        ["#3E281E", "#84604A", "#B08E74", "#CDB49C"],
        scale=2.5,
        wrinkles=0.7,
        patches=("#7A8A86", 0.3),
        rough=0.6,
    )
    rng = np.random.default_rng(6)
    ribs = lambda s, t: 0.09 * np.sign(np.sin(s * 40)) * (np.sin(5 * t) > -0.3)
    tools = []
    for i in range(ROWS):
        x = 0.35 + (FOOT - 1.0) * (i / (ROWS - 1)) ** 1.15
        h = float(slope(x))
        w = float(half_width(h)) - 0.3
        r = rng.uniform(0.1, 0.17)
        a, b = -w * rng.uniform(0.6, 0.95), w * rng.uniform(0.5, 0.95)
        m = a + (b - a) * rng.uniform(0.35, 0.65)
        parts = [f.tube([(x, a, h, r), (x, m, h, r * 1.05)], 90, 18, relief=ribs), f.tube([(x, m, h, r * 0.45), (x, b, h, r * 0.4)], 20, 12),
                 f.ball((r * 1.1, r * 1.5, r * 1.1), (x, b, h), 14, 14)]  # fmt: skip
        if i % 3 == 1:
            parts.append(f.box((0.2, 0.5, 0.2), (x, m * 0.4, h + 0.03)))
        if i == ROWS - 3:
            parts.append(
                f.tube(
                    [
                        (
                            x + 0.95 * 0.45 * np.cos(t),
                            1.25 * np.sin(t),
                            float(slope(x + 0.43 * np.cos(t))) + 0.03,
                            0.05,
                        )
                        for t in np.linspace(0, p.TAU, 30)
                    ],
                    120,
                    10,
                    closed=True,
                )
            )
        for q in parts:
            q.s[:] = i
        tools += parts
    for _ in range(260):  # small things between the rows
        x = FOOT * rng.uniform(0.04, 0.97)
        h = float(slope(x))
        q = f.ball(
            rng.uniform(0.02, 0.075, 3),
            (x, rng.uniform(-1, 1) * (half_width(h) - 0.15), h + 0.01),
            7,
            8,
        )
        q.s[:] = (max(x - 0.35, 0) / (FOOT - 1.0)) ** (1 / 1.15) * (ROWS - 1)
        tools.append(q)
    k.add("tools", f.gather(tools), clay, root)
    wood = k.paint(
        "lever",
        ["#4A2C18", "#A0703E", "#D8AC6C"],
        scale=2.5,
        ribs=0.6,
        rib_rate=20,
        rough=0.6,
    )
    lever = k.empty("lever", root, (-0.75, 0, TOP + 0.5))
    arms = [
        p.wire(
            [(0, s * 0.42, -0.2), (0.02, s * 0.42, 0.35), (0, s * 0.42, 0.72)], 0.045
        )
        for s in (-1, 1)
    ]
    k.add(
        "lever_arms",
        f.gather(arms),
        k.paint("lever_iron", ["#3A3028", "#8A7A64", "#C8B898"], scale=3, rough=0.4),
        lever,
    )
    k.add(
        "lever_grip",
        f.tube(
            [(0, -0.62, 0.74, 0.1), (0, 0.55, 0.74, 0.1)],
            60,
            20,
            relief=f.folds(6, 0.08, 1),
        ),
        wood,
        lever,
    )
    plug = k.empty("plug", root, (0.35, -1.62, 0.95), rot=(0, 0, -90))
    k.add("plug_body", f.turned(f.lathe([(-0.2, 0), (-0.2, 0.26), (0.3, 0.27), (0.36, 0.15), (0.8, 0.09), (0.8, 0)], 60, 30, relief=lambda s, t: 0.05 * np.sign(np.sin(14 * t))), 25, 1),
          k.paint("plug", ["#1E2A2A", "#4A6462", "#8EA8A0"], scale=3, rough=0.4, metal=0.3), plug)  # fmt: skip
    return root


PLUG = (0.35, -2.38, 0.6)  # where the cable starts, in the axes of the ramp


def cable(name, points, r=0.09, parent=None, steps=None):
    """Cable; s is its length in metres from the first point."""
    long = sum(np.linalg.norm(np.subtract(b, a)) for a, b in pairwise(points))
    rubber = k.paint(
        name,
        ["#17120F", "#3E342C", "#6E6050"],
        scale=3,
        ribs=0.5,
        rib_rate=12,
        rough=0.6,
    )
    return k.add(
        name,
        f.tube([(*q, r) for q in points], steps or int(long * 5), 14),
        rubber,
        parent,
    )


# --- picture 22 ---
MOON_AT, PILLAR = 9.6, 16.5


def fire(name, colors, scale=1.0, strength=1.0, round_=0.0):
    """Painted light without shadow. round_: how much the edge of a ball gets darker."""
    n = k.shader(name)
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    spots = n("ShaderNodeTexNoise", {0: place, 2: scale, 3: 8.0, 4: 0.68, 8: 0.5})
    color = n.ramp(
        spots, [(0.32 + 0.36 * i / (len(colors) - 1), c) for i, c in enumerate(colors)]
    )
    if round_:
        rim = n("ShaderNodeLayerWeight", {0: 0.35}, out=1)
        color = n.mix(n.math("MULTIPLY", rim, round_), color, k.rgba("#3A1606"))
    n("ShaderNodeOutputMaterial", {0: n("ShaderNodeEmission", {0: color, 1: strength})})
    return n.material


def pyramid(parent=None):
    """The pyramid of sun and moon. "moon_black", "moon_gold" and "sun_ring" can move."""
    root = k.empty("pyramid", parent)
    brick = k.paint(
        "pyramid",
        ["#2A130C", "#6A341C", "#A85E32", "#D0905A"],
        scale=0.8,
        wrinkles=1.0,
        ribs=0.4,
        rib_rate=7,
        dark="#160A10",
        rough=0.85,
    )
    wide = lambda h: 6.4 - 3.4 * (h / 6.0) ** 0.92
    layers = []
    n = 40
    for i in range(n):
        h = 6.0 * i / n
        w = wide(h)
        layers.append(f.box((2 * w, 1.5 * w, 6.0 / n * 0.72), (0, 0, h + 3.0 / n)))
        layers.append(
            f.box((2 * w - 0.16, 1.5 * w - 0.16, 6.0 / n), (0, 0, h + 3.0 / n))
        )
    rng = np.random.default_rng(3)
    for _ in range(900):  # broken bricks
        h = rng.uniform(0, 5.8)
        w = wide(h)
        x = rng.uniform(-w, w)
        layers.append(
            f.box(
                rng.uniform((0.08, 0.08, 0.06), (0.4, 0.2, 0.16)),
                (x, -0.75 * w - 0.01, h + 0.06),
            )
        )
    k.add("pyramid_steps", f.gather(layers), brick, root)
    front = lambda h: -0.75 * wide(h)
    stairs = [
        f.box(
            (2.1 - 0.9 * i / 70, 0.5, 0.1),
            (0, front(6 * i / 70) - 0.28, 6 * i / 70 + 0.03),
        )
        for i in range(70)
    ]
    k.add("pyramid_stairs", f.gather(stairs), brick, root)
    rails = []
    for s in (-1, 1):
        for low, high, r in ((1.15, 0.7, 0.16), (2.6, 1.15, 0.13), (6.4, 3.0, 0.1)):
            line = [
                (s * (low + (high - low) * t), front(6 * t) - 0.2, 6 * t + 0.1, r)
                for t in np.linspace(0, 1, 7)
            ]
            rails.append(f.tube(line, 60, 8))
    gold = k.paint(
        "pyramid_gold",
        ["#3A1C0C", "#8E501E", "#D8903C"],
        scale=1.5,
        wrinkles=0.8,
        rough=0.6,
    )
    k.add("pyramid_rails", f.gather(rails), gold, root)
    black = fire("pyramid_dark", ["#040205", "#0C0608"], 1.0)
    k.add("pyramid_doors", f.gather([f.box((1.5, 1.6, 1.75), (s * 1.0, -1.2, 6.95)) for s in (-1, 1)]
                                    + [f.turned(f.lathe([(-0.8, 0), (-0.8, 0.74), (0.8, 0.74), (0.8, 0)], 20, 30), 90, 2, (s * 1.0, -1.2, 7.8)) for s in (-1, 1)]), black, root)  # fmt: skip
    frame = [
        f.box((6.6, 4.6, 0.34), (0, 0, 8.75)),
        f.box((6.2, 4.2, 0.2), (0, 0, 9.05)),
        f.box((5.8, 4.2, 0.2), (0, 0, 6.1)),
    ]
    for x in (-3.0, -2.45, -1.9, 1.9, 2.45, 3.0):
        frame.append(f.box((0.16, 0.16, 2.7), (x, -2.1, 7.4)))
    for s in (-1, 1):
        frame += [
            p.wire([(s * 3.0, -2.1, 6.2), (s * 1.95, -2.1, 8.6)], 0.06, 12, 6),
            p.wire([(s * 1.95, -2.1, 6.2), (s * 3.0, -2.1, 8.6)], 0.06, 12, 6),
        ]
        for i in range(4):
            frame.append(
                p.wire(
                    [
                        (s * 0.35, -2.05, 7.0 + 0.4 * i),
                        (s * (1.0 + 0.2 * i), -2.05, 8.6),
                    ],
                    0.035,
                    12,
                    6,
                )
            )
    for x in np.linspace(-3.2, 3.2, 34):
        frame.append(
            p.wire([(x, -2.2, 8.9), (x, -2.2, 9.35 + 0.35 * rng.random())], 0.025, 4, 5)
        )
    k.add("pyramid_frame", f.gather(frame), gold, root)
    pillar = [f.box((0.5, 0.34, PILLAR - 1.9), (0, -3.75, (PILLAR + 1.9) / 2)), f.box((0.12, 0.12, PILLAR - 2.2), (0, -3.97, (PILLAR + 1.7) / 2)),
              f.box((0.16, 0.1, PILLAR - 2.2), (0.27, -3.9, (PILLAR + 1.7) / 2)), p.wire([(0, -3.75, PILLAR), (0, -3.75, PILLAR + 1.6)], 0.025, 6, 6)]  # fmt: skip
    k.add("pyramid_pillar", f.gather(pillar), gold, root)
    k.add(
        "pyramid_boat", f.ball((0.42, 0.2, 0.12), (0, -4.2, 1.95), 20, 24), gold, root
    )
    night = k.paint(
        "moon_black",
        ["#050409", "#0E0A12", "#1E141C"],
        scale=1.0,
        wrinkles=1.0,
        rough=0.9,
    )
    dark = k.empty("moon_black", root, (-1.15, 0.2, 11.6))
    ball = f.ball(2.5, (0, 0, 0), 90, 90)
    k.add("moon_black_ball", ball, night, dark)
    spots, ways = p.sow(
        ball, 420, lambda v, n: np.where((v[:, 2] > 0.6) & (v[:, 1] < 1), 1.0, 0.0), 5
    )
    k.add(
        "moon_black_thorns",
        p.hairs(spots, ways + (0, 0, 1.2), rng.uniform(0.15, 0.8, 420), 0.016),
        night,
        dark,
    )
    bright = k.empty("moon_gold", root, (1.15, 0.9, 11.6))
    k.add(
        "moon_gold_ball",
        f.ball(2.75, (0, 0, 0), 90, 90),
        fire(
            "moon_gold", ["#D89A10", "#F6C81E", "#FFE048", "#FFEC84"], 0.55, 1.0, 0.45
        ),
        bright,
    )
    ring = k.empty("sun_ring", root, (0, 2.2, MOON_AT + 1.4))
    band = f.plate(5.05, 6.15, 0, 360, 0.3, 240)
    band.verts += 0.05 * np.sin(band.verts[:, [2, 1, 0]] * 5)
    parts = [band]
    a = np.concatenate([np.arange(0, 360, 90.0), rng.uniform(0, 360, 30)])
    for i, t in enumerate(a):
        long = rng.uniform(2.6, 3.6) if i < 4 else 0.5 + 2.6 * rng.random() ** 2.2
        way, side = (
            np.array((np.cos(np.radians(t)), 0, np.sin(np.radians(t)))),
            np.array((-np.sin(np.radians(t)), 0, np.cos(np.radians(t)))),
        )
        w = 0.3 + 0.12 * long
        line = [
            (
                *(way * (6.0 + long * q) + side * 0.12 * long * q * q * np.sin(i)),
                w * (1 - q) ** 1.7 + 0.008,
            )
            for q in np.linspace(0, 1, 8)
        ]
        parts.append(f.tube(line, 40, 12))
        if i < 4:
            parts.append(
                f.tube(
                    [
                        (*(way * (5.2 - 0.9 * q)), 0.3 * (1 - q) ** 1.5 + 0.008)
                        for q in np.linspace(0, 1, 6)
                    ],
                    24,
                    12,
                )
            )
    form = f.gather(parts)
    form.s = np.abs(
        np.degrees(np.arctan2(form.verts[:, 0], -form.verts[:, 2]))
    )  # from the foot of the ring to its top
    k.add(
        "sun_ring_body",
        form,
        fire("sun_ring", ["#A83210", "#DE5216", "#F07428", "#F89A48"], 0.9, 1.0),
        ring,
    )
    return root
