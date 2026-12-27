"""Character and style board: the tenant in four poses and the old house.

blender -b --factory-startup -P plansza.py -- [--scale 100]

Style: Polish poster school. Crooked scissor cuts, dry brush, worn ink and a colour
plate that does not meet the black plate. No drop shadows.
"""

import argparse
import math
import random
import sys
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build import group, link, next_z, rgba  # noqa: E402

PAPER = "#DDD0B6"
WHITE = "#F3EAD7"
BLACK = "#22201F"
RED = "#B23A26"  # only the tenant and the heart
DARK_RED = "#7E2619"
BLUE = "#7C8F92"
SUN = "#EDB51F"  # only light

rng = random.Random(4)
rad = math.radians

# ---------------------------------------------------------------- print


def ink(hexa):
    """Printed colour. The paper shows through in worn places."""
    m = bpy.data.materials.get(f"ink_{hexa}")
    if m:
        return m
    m = bpy.data.materials.new(f"ink_{hexa}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    new, wire = nt.nodes.new, nt.links.new
    co = new("ShaderNodeTexCoord")
    aspect = new("ShaderNodeVectorMath")
    aspect.operation = "MULTIPLY"
    aspect.inputs[1].default_value = (16 / 9, 1, 1)
    wire(co.outputs["Window"], aspect.inputs[0])

    def noise(scale, detail, lo, hi, out_lo, out_hi):
        n = new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = scale
        n.inputs["Detail"].default_value = detail
        r = new("ShaderNodeMapRange")
        for i, v in enumerate((lo, hi, out_lo, out_hi), 1):
            r.inputs[i].default_value = v
        wire(aspect.outputs[0], n.inputs["Vector"])
        wire(n.outputs[0], r.inputs[0])
        return r.outputs[0]

    worn = noise(120, 9, 0.63, 0.7, 0, 0.6)
    grain = noise(230, 3, 0.3, 0.7, 0.9, 1.06)
    mix = new("ShaderNodeMix")
    mix.data_type = "RGBA"
    colours = [s for s in mix.inputs if s.type == "RGBA"]
    colours[0].default_value = rgba(hexa)
    colours[1].default_value = rgba(PAPER)
    wire(worn, mix.inputs[0])
    em = new("ShaderNodeEmission")
    wire(next(s for s in mix.outputs if s.type == "RGBA"), em.inputs["Color"])
    wire(grain, em.inputs["Strength"])
    wire(em.outputs[0], new("ShaderNodeOutputMaterial").inputs["Surface"])
    return m


def mesh(name, verts, faces, color, parent, loc=(0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x, y, 0) for x, y in verts], [], faces)
    me.materials.append(ink(color))
    return link(name, me, parent, loc, z=next_z())


def curve(pts, k, closed=False):
    """Catmull-Rom points, `k` for each segment."""
    n = len(pts)
    out = []
    for i in range(n if closed else n - 1):
        a, b, c, d = (
            pts[(i + j) % n] if closed else pts[max(0, min(n - 1, i + j))]
            for j in (-1, 0, 1, 2)
        )
        for s in range(k):
            t = s / k
            out.append(
                tuple(
                    0.5
                    * (
                        2 * b[m]
                        + (c[m] - a[m]) * t
                        + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t * t
                        + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t**3
                    )
                    for m in (0, 1)
                )
            )
    return out if closed else [*out, pts[-1]]


def cut(name, pts, color, parent, k=2, rough=0.012, shift=(0, 0)):
    """Scissor cut: flat facets with small errors. k=1 keeps the corners sharp."""
    if k > 1:
        pts = curve(pts, k, True)
    pts = [
        (x + rng.uniform(-rough, rough), y + rng.uniform(-rough, rough)) for x, y in pts
    ]
    return mesh(name, pts, [range(len(pts))], color, parent, shift)


def brush(name, pts, width, color, parent, dry=0.2, k=10):
    """Dry brush: separate bristles that run out of paint at different points."""
    line = (
        curve(pts, k)
        if len(pts) > 2
        else [
            (
                pts[0][0] + (pts[1][0] - pts[0][0]) * i / k,
                pts[0][1] + (pts[1][1] - pts[0][1]) * i / k,
            )
            for i in range(k + 1)
        ]
    )
    n = len(line) - 1
    bristles = max(2, min(9, round(width / 0.022)))
    verts, faces = [], []
    for b in range(bristles):
        u = (b + 0.5) / bristles * 2 - 1
        first = int(rng.uniform(0, 0.05) * n)
        last = max(first + 1, n - int(rng.uniform(0, dry) * n))
        w = width / bristles * rng.uniform(0.55, 0.72)
        start = len(verts)
        for i in range(first, last + 1):
            (ax, ay), (bx, by) = line[max(0, i - 1)], line[min(n, i + 1)]
            d = math.hypot(bx - ax, by - ay) or 1
            nx, ny = -(by - ay) / d, (bx - ax) / d
            press = 0.6 + 0.4 * math.sin(math.pi * min(1, i / n * 1.25 + 0.1))
            c = u * width / 2 * press + rng.uniform(-0.002, 0.002)
            for e in (-w, w):
                verts.append((line[i][0] + nx * (c + e), line[i][1] + ny * (c + e)))
        faces += [
            (start + 2 * i, start + 2 * i + 1, start + 2 * i + 3, start + 2 * i + 2)
            for i in range(last - first)
        ]
    return mesh(name, verts, faces, color, parent)


def spot(name, x, y, r, color, parent, squash=1.0, n=11):
    pts = [
        (
            x + r * math.cos(2 * math.pi * i / n),
            y + r * squash * math.sin(2 * math.pi * i / n),
        )
        for i in range(n)
    ]
    return cut(name, pts, color, parent, k=1, rough=r * 0.07)


# ---------------------------------------------------------------- tenant


def rag(parent, pts):
    """The checked cloth. It never leaves the tenant."""
    cut("rag", pts, WHITE, parent, k=1)
    a, b, c, d = pts

    def at(u, v):
        return tuple(
            (a[m] * (1 - u) + b[m] * u) * (1 - v) + (d[m] * (1 - u) + c[m] * u) * v
            for m in (0, 1)
        )

    for t in (0.22, 0.5, 0.78):
        brush("check", [at(t, 0.02), at(t, 0.98)], 0.035, BLUE, parent, dry=0.1)
        brush("check", [at(0.02, t), at(0.98, t)], 0.035, BLUE, parent, dry=0.1)


def hand(parent, x, y, angle, fist=False):
    h = group("hand", parent, (x, y), angle)
    if fist:
        cut(
            "fist",
            [(-0.03, -0.08), (0.12, -0.1), (0.17, 0), (0.12, 0.1), (-0.03, 0.08)],
            WHITE,
            h,
        )
        for dy in (-0.045, 0.005, 0.05):
            brush("knuckle", [(0.07, dy), (0.16, dy)], 0.018, BLACK, h)
    else:
        cut(
            "palm", [(-0.03, -0.05), (0.1, -0.06), (0.1, 0.06), (-0.03, 0.05)], WHITE, h
        )
        for dy, a in ((-0.045, -16), (0, 0), (0.045, 14)):
            end = (0.09 + 0.17 * math.cos(rad(a)), dy + 0.17 * math.sin(rad(a)))
            cut(
                "finger",
                [
                    (0.07, dy - 0.022),
                    (end[0], end[1] - 0.014),
                    (end[0], end[1] + 0.014),
                    (0.07, dy + 0.022),
                ],
                WHITE,
                h,
                k=1,
                rough=0.004,
            )


def head(parent, loc, rot, brow, mouth, look=(1, 0), sly=False):
    """Profile with a round nose. Both small eyes are on the visible side."""
    h = group("HEAD", parent, loc, rot)
    skull = [
        (-0.2, -0.06),
        (-0.27, 0.2),
        (-0.2, 0.47),
        (0.0, 0.56),
        (0.17, 0.44),
        (0.22, 0.22),
        (0.24, 0.06),
        (0.24, -0.12),
        (0.26, -0.2),
        (0.2, -0.32),
        (0.06, -0.4),
        (-0.08, -0.3),
    ]
    cut("face", skull, WHITE, h, k=2, rough=0.008)
    spot("nose", 0.33, 0.02, 0.135, RED, h, squash=0.9, n=12)
    # The black plate does not follow the cut exactly.
    brush(
        "nose_line",
        [(0.25, 0.15), (0.4, 0.14), (0.49, 0.02), (0.4, -0.11), (0.27, -0.1)],
        0.032,
        BLACK,
        h,
        dry=0.15,
    )
    brush(
        "jaw",
        [(0.21, -0.33), (0.06, -0.42), (-0.1, -0.3), (-0.2, -0.05)],
        0.03,
        BLACK,
        h,
        dry=0.4,
    )
    cut(
        "ear",
        [(-0.17, 0.0), (-0.06, 0.02), (-0.05, 0.17), (-0.15, 0.2), (-0.21, 0.1)],
        WHITE,
        h,
    )
    brush(
        "ear_line",
        [(-0.08, 0.02), (-0.17, 0.01), (-0.2, 0.12), (-0.13, 0.19), (-0.07, 0.14)],
        0.022,
        BLACK,
        h,
    )
    for i, x in enumerate((0.02, 0.145)):
        if sly and i == 0:
            brush(
                "lid",
                [(x - 0.05, 0.22), (x, 0.2), (x + 0.045, 0.22)],
                0.025,
                BLACK,
                h,
                dry=0,
            )
            continue
        spot("eye", x, 0.225, 0.055, PAPER, h)
        spot(
            "pupil", x + look[0] * 0.018, 0.225 + look[1] * 0.018, 0.027, BLACK, h, n=8
        )
        brush(
            "bag",
            [(x - 0.05, 0.165), (x, 0.145), (x + 0.045, 0.165)],
            0.014,
            BLACK,
            h,
            dry=0.1,
        )
    # One eyebrow for both eyes. brow > 0 is angry.
    brush(
        "brow",
        [(-0.07, 0.33 + brow * 0.07), (0.05, 0.325), (0.22, 0.31 - brow * 0.07)],
        0.065,
        BLACK,
        h,
        dry=0.25,
    )
    brush(
        "mouth",
        [(0.21, -0.18), (0.1, -0.19 + mouth * 0.02), (0.02, -0.19 + mouth * 0.07)],
        0.028,
        BLACK,
        h,
        dry=0.1,
    )
    for _ in range(16):
        x, y = rng.uniform(-0.08, 0.14), rng.uniform(-0.34, -0.23)
        brush("stubble", [(x, y), (x + 0.012, y - 0.025)], 0.01, BLACK, h, dry=0)
    # Three hairs, carefully combed over.
    for d in (0, 0.045, 0.09):
        brush(
            "hair",
            [
                (-0.25 + d * 0.3, 0.26 + d),
                (-0.2 + d, 0.52 + d * 0.5),
                (0.02 + d, 0.6),
                (0.17 + d, 0.5),
            ],
            0.018,
            BLACK,
            h,
            dry=0.2,
        )


def tenant(
    parent,
    loc,
    hem,
    neck,
    head_at,
    legs,
    arms,
    rot=0.0,
    scale=1.0,
    head_rot=0.0,
    brow=0.0,
    mouth=0.0,
    look=(1, 0),
    sly=False,
    thread=None,
    cloth=None,
    flower=False,
):
    """Faces right. `hem`: centre of the sweater hem, `neck`: top of the sweater.

    `legs`: [(knee, foot, foot angle)], back leg first. The front foot has the only slipper.
    `arms`: [(elbow, wrist, hand angle, fist)], back arm first.
    """
    g = group("TENANT", parent, loc, rot, scale)
    dx, dy = neck[0] - hem[0], neck[1] - hem[1]
    length = math.hypot(dx, dy)
    ux, uy = dx / length, dy / length

    def at(t, w):  # t along the spine, w towards the front
        return (hem[0] + dx * t + uy * w, hem[1] + dy * t - ux * w)

    def arm(elbow, wrist, angle, fist, color):
        s = at(0.86, 0.0)
        hand(g, *wrist, angle, fist)
        # The sleeve is too wide and covers half of the hand.
        for p, q, w0, w1 in ((s, elbow, 0.12, 0.12), (elbow, wrist, 0.11, 0.15)):
            d = math.hypot(q[0] - p[0], q[1] - p[1])
            nx, ny = -(q[1] - p[1]) / d, (q[0] - p[0]) / d
            cut(
                "sleeve",
                [
                    (p[0] + nx * w0, p[1] + ny * w0),
                    (q[0] + nx * w1, q[1] + ny * w1),
                    (q[0] - nx * w1, q[1] - ny * w1),
                    (p[0] - nx * w0, p[1] - ny * w0),
                ],
                color,
                g,
                k=1,
            )
        spot("elbow", *elbow, 0.12, color, g)
        brush(
            "fold",
            [
                (elbow[0] - 0.07, elbow[1] + 0.05),
                (elbow[0] + 0.02, elbow[1]),
                (elbow[0] + 0.05, elbow[1] - 0.08),
            ],
            0.025,
            BLACK,
            g,
        )

    arm(*arms[0], DARK_RED)
    for i, (knee, foot, angle) in enumerate(legs):
        hip = at(0.12, -0.08 + 0.16 * i)
        for p, q in ((hip, knee), (knee, foot)):
            brush("leg", [p, q], 0.075, BLACK, g, dry=0)
        spot("knee", *knee, 0.055, BLACK, g)
        f = group("foot", g, foot, angle)
        if i:
            cut(
                "slipper",
                [
                    (-0.12, -0.06),
                    (0.32, -0.07),
                    (0.36, 0.03),
                    (0.2, 0.11),
                    (0.02, 0.07),
                    (-0.13, 0.03),
                ],
                BLUE,
                f,
            )
            brush("sole", [(-0.13, -0.07), (0.35, -0.08)], 0.03, BLACK, f)
        else:
            cut(
                "sock",
                [
                    (-0.09, -0.06),
                    (0.2, -0.07),
                    (0.24, 0.0),
                    (0.06, 0.06),
                    (0.05, 0.16),
                    (-0.06, 0.16),
                ],
                WHITE,
                f,
            )
            spot("toe", 0.25, -0.03, 0.045, PAPER, f, n=8)
            brush(
                "toe_line",
                [(0.2, 0.0), (0.27, 0.02), (0.29, -0.05)],
                0.016,
                BLACK,
                f,
                dry=0,
            )

    # Long neck.
    n0, n1 = at(0.93, 0.02), head_at
    brush(
        "neck",
        [n0, ((n0[0] + n1[0]) / 2 + 0.05, (n0[1] + n1[1]) / 2 - 0.05), n1],
        0.15,
        WHITE,
        g,
        dry=0,
    )
    brush(
        "neck_line",
        [
            (n0[0] + 0.08, n0[1]),
            ((n0[0] + n1[0]) / 2 + 0.13, (n0[1] + n1[1]) / 2 - 0.05),
            (n1[0] + 0.07, n1[1] - 0.12),
        ],
        0.018,
        BLACK,
        g,
    )

    # The sweater: a bent back, a wide hem.
    body = [
        at(1.0, -0.1),
        at(1.0, 0.1),
        at(0.72, 0.2),
        at(0.35, 0.27),
        at(0.02, 0.38),
        at(-0.05, 0.0),
        at(0.03, -0.36),
        at(0.4, -0.31),
        at(0.75, -0.32),
        at(0.94, -0.24),
    ]
    cut("sweater", body, RED, g, k=2, rough=0.018)
    brush(
        "back",
        [at(0.97, -0.17), at(0.76, -0.35), at(0.4, -0.35), at(0.03, -0.4)],
        0.045,
        BLACK,
        g,
        dry=0.35,
    )
    for t in (0.22, 0.4, 0.58):  # knitting
        for w in range(-2, 3):
            a = at(t, w * 0.1 + 0.02)
            for side in (-1, 1):
                brush(
                    "knit",
                    [(a[0] + side * 0.032, a[1] + 0.035), (a[0], a[1] - 0.02)],
                    0.017,
                    DARK_RED,
                    g,
                    dry=0,
                )
    for w in range(-3, 4):  # ribbed hem
        brush(
            "rib", [at(0.1, w * 0.1), at(-0.02, w * 0.108)], 0.022, DARK_RED, g, dry=0
        )
    cut(
        "patch",
        [at(0.12, 0.05), at(0.14, 0.24), at(0.32, 0.22), at(0.3, 0.03)],
        BLUE,
        g,
        k=1,
    )
    for t, w in (
        (0.12, 0.1),
        (0.13, 0.18),
        (0.32, 0.09),
        (0.31, 0.17),
        (0.2, 0.03),
        (0.22, 0.24),
    ):
        brush("stitch", [at(t - 0.025, w), at(t + 0.025, w)], 0.016, BLACK, g, dry=0)
    brush(
        "collar",
        [at(1.0, -0.13), at(0.95, 0), at(1.0, 0.13)],
        0.075,
        DARK_RED,
        g,
        dry=0,
    )
    if thread:  # the sweater slowly comes undone
        brush("thread", [at(0.0, -0.33), *thread], 0.018, RED, g, dry=0, k=16)

    head(g, head_at, head_rot, brow, mouth, look, sly)
    if cloth:
        rag(g, cloth)
    if flower:
        x, y = arms[1][1]
        brush(
            "stem",
            [(x + 0.05, y), (x + 0.35, y + 0.03), (x + 0.62, y - 0.04)],
            0.03,
            BLACK,
            g,
            dry=0,
        )
        for a in range(0, 360, 60):
            spot(
                "petal",
                x + 0.7 + 0.09 * math.cos(rad(a)),
                y - 0.05 + 0.09 * math.sin(rad(a)),
                0.065,
                WHITE,
                g,
                n=7,
            )
        spot("pistil", x + 0.7, y - 0.05, 0.045, BLACK, g, n=7)
    arm(*arms[1], RED)
    return g


def begs(root, loc, s):
    tenant(
        root,
        loc,
        hem=(0, 0.75),
        neck=(0.32, 1.72),
        head_at=(0.66, 2.12),
        scale=s,
        head_rot=16,
        legs=[((0.02, 0.38), (-0.35, 0.07), -8), ((0.42, 0.46), (0.28, 0.07), 0)],
        arms=[
            ((0.55, 1.2), (0.95, 1.5), 60, False),
            ((0.45, 1.05), (0.88, 1.42), 62, False),
        ],
        brow=-1,
        mouth=-0.6,
        look=(0.6, 1),
        cloth=[(0.82, 1.42), (1.06, 1.36), (1.2, 0.86), (0.88, 0.8)],
        thread=[(-0.5, 0.5), (-0.42, 0.2), (-0.75, 0.08), (-1.0, 0.05)],
    )


def threatens(root, loc, s):
    # The wall of the house that he loves.
    w = group("wall", root, loc, 0, s)
    cut("wall", [(1.2, -0.06), (1.75, -0.06), (1.82, 2.95), (1.28, 2.9)], WHITE, w, k=1)
    brush(
        "wall_edge", [(1.22, 2.95), (1.2, 1.5), (1.17, -0.05)], 0.05, BLACK, w, dry=0.15
    )
    for y in (0.4, 0.95, 2.2):
        brush("plaster", [(1.35, y), (1.6, y + 0.05)], 0.05, BLUE, w, dry=0.7)
    tenant(
        root,
        loc,
        hem=(0.0, 0.78),
        neck=(0.16, 1.8),
        head_at=(0.46, 2.22),
        scale=s,
        head_rot=6,
        legs=[((-0.22, 0.42), (-0.4, 0.07), 0), ((0.22, 0.42), (0.28, 0.07), 0)],
        arms=[
            ((-0.5, 1.75), (-0.42, 2.35), 95, True),
            ((0.55, 1.22), (0.98, 1.4), 10, False),
        ],
        brow=1.2,
        mouth=-1.6,
        look=(1, 0.2),
        cloth=[(0.98, 1.62), (1.3, 1.6), (1.32, 1.14), (1.02, 1.2)],
        thread=[(-0.62, 0.6), (-0.7, 0.25), (-0.95, 0.05)],
    )
    for a in (62, 90, 118):
        p = [
            (-0.4 + d * math.cos(rad(a)), 2.42 + d * math.sin(rad(a)))
            for d in (0.24, 0.42)
        ]
        brush("anger", p, 0.045, BLACK, w, dry=0.3)


def chases(root, loc, s):
    w = group("light", root, loc, 0, s)
    cut(
        "light",
        [(1.72, 1.72), (2.22, 1.86), (2.36, 1.3), (1.84, 1.18)],
        SUN,
        w,
        k=1,
        rough=0.03,
    )
    for y, x in ((1.95, -1.3), (1.55, -1.45), (1.1, -1.35)):
        brush("speed", [(x + 0.55, y), (x, y - 0.03)], 0.06, BLUE, w, dry=0.8)
    tenant(
        root,
        loc,
        hem=(-0.12, 0.85),
        neck=(0.5, 1.66),
        head_at=(0.95, 1.92),
        scale=s,
        head_rot=-4,
        legs=[((-0.5, 0.62), (-0.98, 0.72), -75), ((0.4, 0.62), (0.52, 0.12), 12)],
        arms=[
            ((0.05, 1.5), (-0.35, 1.32), 200, False),
            ((0.95, 1.36), (1.4, 1.48), 12, False),
        ],
        brow=-0.5,
        mouth=0.9,
        look=(1, -0.1),
        cloth=[(-0.42, 1.44), (-0.4, 1.2), (-0.98, 1.0), (-0.92, 1.42)],
        thread=[(-0.75, 0.95), (-1.1, 0.7), (-1.4, 0.8), (-1.75, 0.55)],
    )


def plays_dead(root, loc, s):
    # rot=90: the head is on the left, the nose points up.
    tenant(
        root,
        loc,
        hem=(0.0, 0.75),
        neck=(-0.06, 1.75),
        head_at=(-0.08, 2.25),
        scale=s,
        rot=90,
        head_rot=2,
        legs=[((0.0, 0.4), (0.0, -0.12), 4), ((0.14, 0.42), (0.12, -0.12), -10)],
        arms=[
            ((0.2, 1.15), (0.36, 1.32), 60, False),
            ((-0.02, 1.12), (0.32, 1.22), 30, False),
        ],
        brow=-0.3,
        mouth=-0.4,
        look=(-0.2, -1),
        sly=True,
        flower=True,
        thread=[(-0.4, 0.45), (-0.36, 0.0), (-0.42, -0.5)],
    )
    # Even now he put the cloth under his head.
    w = group("pillow", root, loc, 0, s)
    rag(w, [(-2.95, -0.42), (-1.98, -0.42), (-2.02, -0.29), (-2.9, -0.27)])


# ---------------------------------------------------------------- house


def house(root, loc, s):
    """Old, heavy and patient. Nothing is straight, nothing is in a hurry."""
    g = group("HOUSE", root, loc, 2.5, s)
    # Legs in worn-out boots.
    for x, bend in ((-1.15, -0.1), (1.0, 0.12)):
        cut(
            "leg",
            [
                (x - 0.33, 0.15),
                (x + 0.33, 0.15),
                (x + 0.27 + bend, -0.75),
                (x + 0.3, -1.5),
                (x - 0.28, -1.5),
                (x - 0.3 + bend, -0.75),
            ],
            WHITE,
            g,
        )
        brush(
            "shin",
            [(x + 0.36, 0.0), (x + 0.33 + bend, -0.75), (x + 0.33, -1.35)],
            0.05,
            BLACK,
            g,
            dry=0.4,
        )
        brush(
            "knee",
            [
                (x - 0.14 + bend, -0.66),
                (x + 0.02 + bend, -0.74),
                (x + 0.17 + bend, -0.66),
            ],
            0.035,
            BLACK,
            g,
        )
        cut(
            "boot",
            [
                (x - 0.4, -1.32),
                (x + 0.36, -1.3),
                (x + 0.42, -1.62),
                (x + 1.0, -1.75),
                (x + 1.02, -2.05),
                (x - 0.42, -2.05),
            ],
            BLACK,
            g,
        )
        brush("lace", [(x + 0.02, -1.45), (x + 0.35, -1.52)], 0.04, WHITE, g, dry=0.1)
        brush("lace", [(x + 0.08, -1.6), (x + 0.42, -1.65)], 0.04, WHITE, g, dry=0.1)
    # Colour plate first, moved to the side; then the wall.
    walls = [
        (-2.35, 0.05),
        (0, -0.12),
        (2.4, 0.1),
        (2.62, 1.8),
        (2.4, 3.9),
        (0, 4.05),
        (-2.3, 3.85),
        (-2.6, 1.9),
    ]
    cut("plate", walls, BLUE, g, k=3, shift=(-0.14, -0.1))
    cut("wall", walls, WHITE, g, k=3, rough=0.02)

    cut(
        "chimney",
        [(1.15, 4.6), (1.75, 4.5), (1.95, 6.15), (1.3, 6.2)],
        BLUE,
        g,
        k=1,
        rough=0.03,
    )
    brush("chimney_top", [(1.2, 6.2), (2.05, 6.12)], 0.16, BLACK, g, dry=0.15)
    roof = [
        (-3.05, 3.65),
        (-1.6, 3.82),
        (0, 3.72),
        (1.6, 3.85),
        (3.1, 3.6),
        (2.1, 4.75),
        (0.9, 5.85),
        (0.15, 6.0),
        (-0.5, 5.55),
        (-1.9, 4.85),
    ]
    cut("roof", roof, BLACK, g, k=2, rough=0.03)
    for row in (
        [(-2.5, 4.0), (-1, 4.12), (0.6, 4.02), (2.5, 3.98)],
        [(-0.7, 5.32), (0.2, 5.42), (1.15, 5.3)],
    ):
        brush("tiles", row, 0.06, BLUE, g, dry=0.5)
    # Tired eyes.
    for x, y, r in ((-0.82, 4.68, 0.46), (0.72, 4.72, 0.5)):
        spot("eye", x, y, r, WHITE, g, n=15)
        spot("pupil", x + 0.05, y - 0.16, 0.15, BLACK, g)
        lid = [
            (x + r * 1.1 * math.cos(rad(a)), y + 0.0 + r * 1.1 * math.sin(rad(a)))
            for a in range(-4, 185, 21)
        ]
        cut("lid", lid, BLUE, g, k=1, rough=0.02)
        brush(
            "lid_edge",
            [(x - r * 1.12, y + 0.02), (x, y - 0.06), (x + r * 1.12, y + 0.02)],
            0.055,
            BLACK,
            g,
            dry=0.1,
        )
        for d in (0.1, 0.22):
            brush(
                "bag",
                [
                    (x - r * 0.7, y - r - d * 0.6),
                    (x, y - r - d - 0.06),
                    (x + r * 0.7, y - r - d * 0.6),
                ],
                0.04,
                WHITE,
                g,
                dry=0.3,
            )

    # Rooms: holes cut by hand.
    cut(
        "room",
        [(-1.98, 1.98), (2.02, 2.06), (2.0, 3.5), (-1.92, 3.42)],
        PAPER,
        g,
        k=1,
        rough=0.03,
    )
    cut(
        "cellar",
        [(-2.0, 0.35), (-0.18, 0.28), (-0.14, 1.72), (-2.08, 1.68)],
        BLACK,
        g,
        k=1,
        rough=0.03,
    )
    cut(
        "kitchen",
        [(0.16, 0.3), (2.02, 0.4), (2.1, 1.72), (0.2, 1.74)],
        PAPER,
        g,
        k=1,
        rough=0.03,
    )
    brush("floor", [(-2.0, 1.98), (0, 2.0), (2.06, 2.04)], 0.08, BLACK, g, dry=0.1)
    # The heart is a boiler with patches.
    pts = []
    for i in range(20):
        t = rad(i * 18 + 9)
        pts.append(
            (
                -1.1 + 0.04 * 16 * math.sin(t) ** 3,
                1.02
                + 0.037
                * (
                    13 * math.cos(t)
                    - 5 * math.cos(2 * t)
                    - 2 * math.cos(3 * t)
                    - math.cos(4 * t)
                ),
            )
        )
    cut("heart", pts, RED, g, k=1, rough=0.02)
    brush("pipe", [(-1.25, 1.4), (-1.35, 1.72)], 0.14, BLUE, g, dry=0)
    brush("pipe", [(-0.85, 1.38), (-0.62, 1.58), (-0.16, 1.55)], 0.12, BLUE, g, dry=0)
    for i in range(4):
        brush(
            "seam",
            [(-1.3 + i * 0.09, 0.98 - i * 0.05), (-1.24 + i * 0.09, 1.1 - i * 0.05)],
            0.025,
            WHITE,
            g,
            dry=0,
        )
    # Stove and kettle.
    cut(
        "stove",
        [(1.0, 0.36), (1.85, 0.4), (1.86, 0.95), (0.98, 0.92)],
        BLACK,
        g,
        k=1,
        rough=0.02,
    )
    cut(
        "kettle",
        [(1.16, 0.95), (1.66, 0.96), (1.68, 1.18), (1.42, 1.34), (1.14, 1.18)],
        BLUE,
        g,
    )
    brush("spout", [(1.18, 1.06), (1.02, 1.13), (0.95, 1.28)], 0.07, BLUE, g, dry=0)
    brush("handle", [(1.2, 1.26), (1.42, 1.5), (1.64, 1.26)], 0.035, BLACK, g, dry=0)
    brush(
        "steam",
        [(0.9, 1.34), (0.76, 1.44), (0.84, 1.54), (0.68, 1.66)],
        0.07,
        WHITE,
        g,
        dry=0.4,
    )

    # Repairs: patches and cracks.
    for x, y, a in ((-2.3, 2.45, 8), (2.28, 1.1, -10), (-0.02, 0.92, 5)):
        p = group("patch", g, (x, y), a)
        cut(
            "patch",
            [(-0.17, -0.2), (0.16, -0.18), (0.18, 0.2), (-0.15, 0.18)],
            BLUE,
            p,
            k=1,
            rough=0.02,
        )
        for sy in (-0.12, 0.02, 0.14):
            brush("stitch", [(-0.23, sy), (-0.1, sy)], 0.022, BLACK, p, dry=0)
            brush("stitch", [(0.1, sy), (0.23, sy)], 0.022, BLACK, p, dry=0)
    brush("outline", [(2.44, 0.12), (2.68, 1.8), (2.46, 3.7)], 0.08, BLACK, g, dry=0.3)
    brush("outline", [(-2.3, 0.0), (0, -0.17), (2.3, 0.05)], 0.07, BLACK, g, dry=0.3)
    threaten = group("inside", g, (-0.35, 2.06), 0, 0.42)
    begs(threaten, (0, 0), 1.0)


# ---------------------------------------------------------------- board


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=int, default=100, help="percent of 1920x1080")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = a.scale
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = 16

    root = group("BOARD")
    cut("paper", [(-13, -8), (13, -8), (13, 8), (-13, 8)], PAPER, root, k=1)
    s = 1.55
    for x, y, w in (
        (-8.6, 1.35, 4.2),
        (-3.0, 1.35, 4.4),
        (-8.4, -3.9, 5.0),
        (-3.1, -3.95, 6.0),
    ):
        brush(
            "ground",
            [(x - w / 2, y - 0.05), (x, y - 0.1), (x + w / 2, y - 0.03)],
            0.09,
            BLACK,
            root,
            dry=0.4,
        )
    begs(root, (-9.0, 1.35), s)
    threatens(root, (-3.6, 1.35), s)
    chases(root, (-8.9, -3.9), s)
    plays_dead(root, (-1.3, -3.25), s)
    house(root, (6.6, -2.95), 1.35)
    brush(
        "ground", [(2.4, -5.8), (6.6, -5.9), (11.2, -5.75)], 0.14, BLACK, root, dry=0.4
    )
    for i, c in enumerate((WHITE, BLUE, BLACK, RED, SUN)):
        x = -10.6 + i * 1.25
        cut(
            "swatch",
            [(x, -6.2), (x + 1.0, -6.15), (x + 1.02, -5.45), (x + 0.03, -5.5)],
            c,
            root,
            k=1,
            rough=0.05,
        )
    brush(
        "swatch_brush",
        [(-4.0, -5.85), (-2.2, -5.65), (0.6, -5.9)],
        0.38,
        BLACK,
        root,
        dry=0.7,
        k=20,
    )

    data = bpy.data.cameras.new("Camera")
    data.type = "ORTHO"
    data.ortho_scale = 24
    data.clip_end = 200
    sc.camera = link("Camera", data, None, (0, 0), z=100)

    out = HERE / "out"
    out.mkdir(exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "plansza.blend"))
    sc.render.filepath = str(out / "plansza.png")
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
