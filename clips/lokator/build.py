"""Build the test stills for the clip "Lokator": a paper house is the body, the tenant is "I".

blender -b --factory-startup -P build.py -- [--render] [--only 1,3] [--scale 100] [--out DIR]

One scene, one frame and one camera for each verse. The lyrics are stored in the
.blend file as a text block (Text Editor). They are never rendered.
"""

import argparse
import math
import sys
from itertools import pairwise
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
rad = math.radians

CREAM = "#F0E7D3"
CARD = "#D8C9AC"
INK = "#2F3136"
RED = "#B5452F"  # only the tenant and the heart
BLUE = "#9DB1BA"
SLATE = "#5F7787"
DEEP = "#34444F"
SUN = "#F4C32E"  # only light, which is happiness
SKIN = "#E8C6A6"
NOSE = "#D79C80"
WOOD = "#8A6F56"
BRASS = "#9C7A48"
LEAF = "#6F7F66"

# Inner sizes of the house, in its own coordinates (the underside is y = 0).
ROOM = (-2.7, 2.7, 2.5, 5.0)  # the tenant's room: x0, x1, y0, y1
FLOOR = ROOM[2]

_layer = 0  # drawing order is depth order

# ---------------------------------------------------------------- paper


def next_z():
    global _layer
    _layer += 1
    return _layer * 0.01


def rgba(hexa):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return tuple(lin(int(hexa[i : i + 2], 16)) for i in (1, 3, 5)) + (1.0,)


def mat(hexa, alpha=1.0):
    name = f"paper_{hexa}_{alpha}"
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = rgba(hexa)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    if alpha < 1:
        m.surface_render_method = "BLENDED"
        clear = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        mix.inputs[0].default_value = alpha
        nt.links.new(clear.outputs[0], mix.inputs[1])
        nt.links.new(em.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], out.inputs["Surface"])
        return m
    # Paper grain, fixed to the screen.
    co = nt.nodes.new("ShaderNodeTexCoord")
    aspect = nt.nodes.new("ShaderNodeVectorMath")
    aspect.operation = "MULTIPLY"
    aspect.inputs[1].default_value = (16 / 9, 1, 1)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 150
    noise.inputs["Detail"].default_value = 4
    grain = nt.nodes.new("ShaderNodeMapRange")
    for i, v in enumerate((0.3, 0.7, 0.86, 1.08), 1):
        grain.inputs[i].default_value = v
    nt.links.new(co.outputs["Window"], aspect.inputs[0])
    nt.links.new(aspect.outputs[0], noise.inputs["Vector"])
    nt.links.new(noise.outputs[0], grain.inputs[0])
    nt.links.new(grain.outputs[0], em.inputs["Strength"])
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m


def link(name, data, parent, loc=(0, 0), rot=0.0, scale=1.0, z=0.0):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    o.location = (*loc, z)
    o.rotation_euler.z = rad(rot)
    o.scale = (scale, scale, 1)
    return o


def group(name, parent=None, loc=(0, 0), rot=0.0, scale=1.0):
    return link(name, None, parent, loc, rot, scale)


def paper(name, data, color, parent, loc=(0, 0), rot=0.0, shadow=0.05, alpha=1.0):
    """A cut piece of paper. `shadow` is the distance to the paper below."""
    flat = isinstance(data, bpy.types.Curve) and data.bevel_depth > 0
    if shadow:
        s = link(f"{name}.shadow", data.copy(), parent, z=next_z(), rot=rot)
        s.location.xy = (loc[0] + shadow, loc[1] - shadow * 1.3)
        s.data.materials.append(mat("#1B1D22", 0.28))
        if flat:
            s.scale.z = 0.01
    o = link(name, data, parent, loc, rot, z=next_z())
    data.materials.append(mat(color, alpha))
    if flat:
        o.scale.z = 0.01  # keep the tube inside its own layer
    return o


def poly(name, pts, color, parent, **kw):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x, y, 0) for x, y in pts], [], [range(len(pts))])
    return paper(name, me, color, parent, **kw)


def rect(name, x0, x1, y0, y1, color, parent, **kw):
    return poly(name, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, parent, **kw)


def disc(name, x, y, r, color, parent, a0=0, a1=360, squash=1.0, **kw):
    n = 48
    pts = [
        (
            x + r * math.cos(rad(a0 + (a1 - a0) * i / n)),
            y + r * squash * math.sin(rad(a0 + (a1 - a0) * i / n)),
        )
        for i in range(n + (a1 - a0 != 360))
    ]
    return poly(name, pts, color, parent, **kw)


def spline(cu, pts, closed, handle="AUTO"):
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for bp, (x, y) in zip(sp.bezier_points, pts):
        bp.co = (x, y, 0)
        bp.handle_left_type = bp.handle_right_type = handle
    sp.use_cyclic_u = closed


def blob(name, pts, color, parent, **kw):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    spline(cu, pts, True)
    return paper(name, cu, color, parent, **kw)


def stroke(name, pts, width, color, parent, sharp=False, **kw):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = width / 2
    cu.use_fill_caps = True
    spline(cu, pts, False, "VECTOR" if sharp else "AUTO")
    kw.setdefault("shadow", 0.03)
    return paper(name, cu, color, parent, **kw)


# ---------------------------------------------------------------- tenant


def tenant(
    parent,
    loc,
    arms,
    feet=((-0.16, 0), (0.16, 0)),
    knees=((-0.15, 0.22), (0.15, 0.22)),
    rot=0.0,
    scale=1.3,
    look=(0, 0),
    eyes=("open", "open"),
    brows=0.0,
    mouth=0.0,
    head_tilt=0.0,
):
    """Paper man, 1.5 units high. `arms`: (elbow, hand) for the left and right side of the picture.

    `brows` > 0 is angry, < 0 is worried. `mouth` > 0 is a smile, < 0 is a frown.
    """
    g = group("TENANT", parent, loc, rot, scale)
    for side, foot, knee in zip((-1, 1), feet, knees):
        stroke("leg", [(side * 0.1, 0.48), knee, foot], 0.12, INK, g)
        fx, fy = foot
        blob(
            "slipper",
            [
                (fx - side * 0.09, fy - 0.03),
                (fx + side * 0.05, fy + 0.07),
                (fx + side * 0.2, fy - 0.01),
                (fx + side * 0.05, fy - 0.05),
            ],
            SLATE,
            g,
            shadow=0.02,
        )
    blob(
        "cardigan",
        [
            (-0.23, 0.4),
            (0.23, 0.4),
            (0.25, 0.7),
            (0.16, 0.98),
            (-0.16, 0.98),
            (-0.25, 0.7),
        ],
        RED,
        g,
    )
    poly("shirt", [(-0.08, 1.0), (0.08, 1.0), (0, 0.72)], CREAM, g, shadow=0)
    for y in (0.62, 0.5):
        disc("button", 0, y, 0.022, CREAM, g, shadow=0)

    h = group("head", g, (0, 1.2), head_tilt)
    for side in (-1, 1):
        disc("ear", side * 0.25, 0, 0.06, SKIN, h, shadow=0.02)
    blob(
        "face",
        [
            (-0.25, 0),
            (-0.17, 0.24),
            (0.17, 0.24),
            (0.25, 0),
            (0.15, -0.21),
            (-0.15, -0.21),
        ],
        SKIN,
        h,
    )
    for x, y in ((-0.13, 0.4), (-0.02, 0.45), (0.09, 0.41)):
        stroke(
            "hair", [(x * 0.5, 0.23), (x * 0.8, 0.34), (x, y)], 0.03, INK, h, shadow=0
        )
    for side, state in zip((-1, 1), eyes):
        x = side * 0.105
        if state == "open":
            disc("eye", x, 0.06, 0.062, CREAM, h, shadow=0)
            disc(
                "pupil",
                x + look[0] * 0.03,
                0.06 + look[1] * 0.03,
                0.03,
                INK,
                h,
                shadow=0,
            )
        else:
            stroke(
                "lid",
                [(x - 0.06, 0.06), (x, 0.035), (x + 0.06, 0.06)],
                0.022,
                INK,
                h,
                shadow=0,
            )
        stroke(
            "brow",
            [
                (x - side * 0.06, 0.155 - brows * 0.05),
                (x + side * 0.07, 0.155 + brows * 0.05),
            ],
            0.032,
            INK,
            h,
            shadow=0,
        )
    blob(
        "nose",
        [(-0.045, -0.04), (0, 0.05), (0.045, -0.04), (0, -0.075)],
        NOSE,
        h,
        shadow=0.012,
    )
    stroke(
        "mouth",
        [
            (-0.075, -0.125 + mouth * 0.03),
            (0, -0.125 - mouth * 0.03),
            (0.075, -0.125 + mouth * 0.03),
        ],
        0.024,
        INK,
        h,
        shadow=0,
    )
    for side, (elbow, hand) in zip((-1, 1), arms):
        stroke("sleeve", [(side * 0.19, 0.9), elbow, hand], 0.11, RED, g)
        disc("hand", *hand, 0.065, SKIN, g, shadow=0.02)
    return g


# ---------------------------------------------------------------- house


def house(parent, wall=BLUE, lids=0.4, look=(0, 0), lit=True):
    """Cross-section. The two attic windows are its eyes; `lids` 1 = closed."""
    g = group("HOUSE", parent)
    rect("chimney", 1.55, 2.15, 5.9, 7.2, SLATE, g, shadow=0.1)
    rect("chimney_cap", 1.45, 2.25, 7.1, 7.28, INK, g)
    rect("shell", -3, 3, 0, 5.25, CARD, g, shadow=0.14)
    x0, x1, y0, y1 = ROOM
    rect("room", x0, x1, y0, y1, wall, g, shadow=0)
    rect("cellar", x0, -0.12, 0.25, 2.2, DEEP, g, shadow=0)
    rect("kitchen", 0.12, x1, 0.25, 2.2, CREAM if lit else BLUE, g, shadow=0)
    # Inner shadow below each ceiling: the rooms are deep.
    for a, b, y in ((x0, x1, y1), (x0, -0.12, 2.2), (0.12, x1, 2.2)):
        rect("depth", a, b, y - 0.13, y, "#1B1D22", g, shadow=0, alpha=0.25)
        rect(
            "depth",
            a,
            a + 0.09,
            y - (2.5 if y == y1 else 1.95),
            y - 0.13,
            "#1B1D22",
            g,
            shadow=0,
            alpha=0.25,
        )
    rect("boards", x0, x1, y0, y0 + 0.1, WOOD, g, shadow=0)
    poly("roof", [(-3.6, 5.15), (3.6, 5.15), (0, 7.6)], DEEP, g, shadow=0.12)
    for row, y in enumerate((5.45, 6.0, 6.55, 7.05)):
        half = 3.6 * (7.6 - y) / 2.45 - 0.12
        n = max(2, int(half * 2 / 0.6))
        step = 2 * half / n
        for i in range(n):
            x = -half + step * i
            stroke(
                "tile",
                [(x, y), (x + step / 2, y - 0.1), (x + step, y)],
                0.035,
                SLATE,
                g,
                shadow=0,
            )
    for side in (-1, 1):
        x, y, r = side * 0.85, 6.0, 0.4
        disc("eye_frame", x, y, r + 0.09, CARD, g)
        disc("eye", x, y, r, CREAM, g, shadow=0)
        disc("pupil", x + look[0] * 0.18, y + look[1] * 0.18, 0.15, INK, g, shadow=0)
        # Eyelid: the part of the circle above a horizontal line.
        a = math.degrees(math.asin(max(-1, min(1, 1 - 2 * lids))))
        disc("lid", x, y, r + 0.01, SLATE, g, a0=a, a1=180 - a, shadow=0.03)
    return g


def heart(g, beat=True):
    """The boiler room. The heart is the boiler."""
    for pts in (
        [(-1.45, 1.6), (-1.45, 2.2)],
        [(-1.15, 1.6), (-0.8, 1.85), (-0.12, 1.85)],
        [(-1.9, 1.0), (-2.4, 0.9), (-2.4, 0.25)],
    ):
        stroke("pipe", pts, 0.17, SLATE, g)
    pts = []
    for i in range(72):
        t = rad(i * 5)
        x = 16 * math.sin(t) ** 3
        y = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )
        pts.append((-1.4 + x * 0.042, 1.13 + y * 0.042))
    poly("heart", pts, RED, g, shadow=0.08)
    disc("gauge", -1.4, 1.08, 0.2, CREAM, g)
    stroke("needle", [(-1.4, 1.08), (-1.3, 1.2)], 0.035, INK, g, shadow=0)
    if beat:
        for side in (-1, 1):
            for d in (0.8, 0.98):
                a = [
                    (-1.4 + side * d * math.cos(rad(t)), 1.1 + d * math.sin(rad(t)))
                    for t in (-18, 0, 18)
                ]
                stroke("beat", a, 0.04, CREAM, g, shadow=0)


def kitchen(g, steam=True):
    rect("stove", 1.1, 2.3, 0.25, 1.05, SLATE, g, shadow=0.06)
    rect("oven", 1.3, 2.1, 0.38, 0.8, INK, g, shadow=0)
    rect("top", 1.02, 2.38, 1.02, 1.12, INK, g)
    blob(
        "kettle",
        [(1.42, 1.13), (1.98, 1.13), (2.04, 1.4), (1.7, 1.62), (1.36, 1.4)],
        CARD,
        g,
        shadow=0.05,
    )
    stroke("spout", [(1.42, 1.3), (1.22, 1.38), (1.13, 1.54)], 0.09, CARD, g)
    stroke("handle", [(1.45, 1.52), (1.7, 1.83), (1.95, 1.52)], 0.05, INK, g)
    disc("knob", 1.7, 1.64, 0.05, INK, g, shadow=0)
    rect("shelf", 0.3, 0.95, 1.25, 1.31, WOOD, g)
    for x in (0.42, 0.62, 0.82):
        rect("cup", x - 0.07, x + 0.07, 1.31, 1.46, SLATE, g, shadow=0.02)
    if steam:
        for d, w in ((0, 0.09), (0.17, 0.06)):
            stroke(
                "steam",
                [(1.08 - d, 1.62), (0.93 - d, 1.75), (1.02 - d, 1.9), (0.86 - d, 2.08)],
                w,
                BLUE,
                g,
                shadow=0,
            )


def leg(g, hip, knee, ankle):
    """A long paper leg with a sock and a heavy boot."""
    stroke("thigh", [hip, knee], 0.42, CARD, g, sharp=True, shadow=0.08)
    stroke("shin", [knee, ankle], 0.36, CARD, g, sharp=True, shadow=0.08)
    disc("kneecap", *knee, 0.27, CARD, g, shadow=0)
    stroke(
        "wrinkle",
        [
            (knee[0] - 0.12, knee[1] + 0.08),
            (knee[0], knee[1] + 0.02),
            (knee[0] + 0.12, knee[1] + 0.08),
        ],
        0.035,
        WOOD,
        g,
        shadow=0,
    )
    x, y = ankle
    rect("sock", x - 0.22, x + 0.22, y - 0.15, y + 0.5, CREAM, g, shadow=0.03)
    for dy in (0.1, 0.3):
        rect(
            "sock_stripe", x - 0.22, x + 0.22, y + dy, y + dy + 0.09, SLATE, g, shadow=0
        )
    toe = [
        (x + 0.62 + 0.33 * math.cos(rad(t)), y - 0.55 + 0.33 * math.sin(rad(t)))
        for t in range(0, 91, 10)
    ]
    poly(
        "boot",
        [(x - 0.3, y - 0.55), *toe, (x + 0.3, y - 0.12), (x + 0.3, y), (x - 0.3, y)],
        WOOD,
        g,
        shadow=0.08,
    )
    rect("sole", x - 0.34, x + 0.99, y - 0.68, y - 0.53, INK, g, shadow=0.04)


# ---------------------------------------------------------------- shots


def camera(name, root, x, y, width, frame):
    data = bpy.data.cameras.new(name)
    data.type = "ORTHO"
    data.ortho_scale = width
    data.clip_end = 200
    cam = link(name, data, root, (x, y), z=100)
    bpy.context.scene.timeline_markers.new(name, frame=frame).camera = cam


def sky(root, color, x=0, y=3):
    rect("sky", x - 20, x + 20, y - 14, y + 14, color, root, shadow=0)


def shot_interior(root):
    """The room is perfect and has no way out. The crack has moved on to its golden frame."""
    sky(root, CREAM)
    g = house(root, wall=BLUE)
    for i in range(18):  # wallpaper
        x = -2.55 + 0.3 * i
        rect("stripe", x - 0.05, x + 0.05, 2.6, 4.87, "#8FA5AF", g, shadow=0)

    # The door is bricked up.
    rect("door_frame", -2.45, -1.35, 2.6, 4.45, WOOD, g)
    rect("mortar", -2.33, -1.47, 2.6, 4.33, CARD, g, shadow=0)
    for row in range(9):
        y = 2.63 + 0.19 * row
        cuts = [0, 0.43, 0.86] if row % 2 else [0, 0.215, 0.645, 0.86]
        for a, b in pairwise(cuts):
            rect("brick", -2.32 + a, -2.35 + b, y, y + 0.16, "#A58E78", g, shadow=0.012)
    # On the other side: a window of exactly the same size, closed.
    rect("window_frame", 1.35, 2.45, 2.6, 4.45, WOOD, g)
    for i in range(12):
        y = 2.7 + 0.142 * i
        rect("slat", 1.47, 2.33, y, y + 0.11, CREAM, g, shadow=0.015)

    for side in (-1, 1):
        x = side * 1.02
        for a in (-38, -13, 13, 38):
            tip = (x + 0.62 * math.sin(rad(a)), 2.85 + 0.62 * math.cos(rad(a)))
            mid = (
                x + 0.35 * math.sin(rad(a * 0.6)),
                2.85 + 0.35 * math.cos(rad(a * 0.6)),
            )
            stroke("leaf", [(x, 2.8), mid, tip], 0.075, LEAF, g, shadow=0.02)
        poly(
            "pot",
            [(x - 0.1, 2.6), (x + 0.1, 2.6), (x + 0.14, 2.87), (x - 0.14, 2.87)],
            SLATE,
            g,
        )

    # Golden frame around the crack.
    rect("frame", -0.62, 0.62, 3.72, 4.68, BRASS, g, shadow=0.07)
    rect("frame_in", -0.5, 0.5, 3.84, 4.56, CREAM, g, shadow=0)
    for sx in (-1, 1):
        for sy in (3.72, 4.68):
            disc("corner", sx * 0.62, sy, 0.1, BRASS, g, shadow=0.03)
    crack = [
        (-0.38, 4.12),
        (-0.24, 4.16),
        (-0.2, 4.26),
        (0.04, 4.3),
        (0.02, 4.42),
        (0.3, 4.48),
        (0.48, 4.62),
        (0.72, 4.6),
        (0.86, 4.78),
        (1.12, 4.8),
        (1.22, 4.95),
    ]
    stroke("crack", crack, 0.035, INK, g, sharp=True, shadow=0)
    for pts in (
        [(-0.2, 4.26), (-0.34, 4.38)],
        [(0.3, 4.48), (0.36, 4.32), (0.3, 4.2)],
        [(0.72, 4.6), (0.84, 4.44), (0.8, 4.32)],
    ):
        stroke("crack", pts, 0.02, INK, g, sharp=True, shadow=0)

    stroke("trowel_handle", [(-0.4, 3.08), (-0.47, 3.27)], 0.055, WOOD, g)
    poly("trowel", [(-0.4, 3.29), (-0.54, 3.24), (-0.58, 3.55)], INK, g)
    tenant(
        g,
        (-0.02, 2.63),
        arms=(((-0.36, 0.72), (-0.46, 0.6)), ((0.4, 0.74), (0.2, 0.62))),
        scale=0.85,
        look=(0.6, 1),
        brows=-0.4,
        mouth=1,
        head_tilt=-7,
    )
    camera("wnetrze", root, 0, 3.86, 6.7, 1)


def shot_body(root):
    """The tenant threatens to jump. The house sits down: its legs hurt."""
    sky(root, BLUE)
    disc("moon", -7.4, 5.9, 1.0, CREAM, root, shadow=0.1)
    for color, pts in (
        (
            "#8399A5",
            [
                (-16, -8),
                (-16, 3),
                (-11, 5.4),
                (-7.5, 2.6),
                (-3, 5.0),
                (2, 1.6),
                (6, 4.8),
                (9, 2.4),
                (13, 5.2),
                (16, 3),
                (16, -8),
            ],
        ),
        (
            SLATE,
            [
                (-16, -8),
                (-16, 0.6),
                (-12, 2.4),
                (-8, -0.4),
                (3, -1.2),
                (8, 1.4),
                (11, -0.6),
                (16, 1.8),
                (16, -8),
            ],
        ),
        (
            "#485C69",
            [
                (-16, -8),
                (2, -8),
                (5, -4.6),
                (8, -2.6),
                (10.5, -4.2),
                (13, -2.4),
                (16, -3.6),
                (16, -8),
            ],
        ),
    ):
        poly("mountain", pts, color, root, shadow=0.16)
    poly(
        "abyss",
        [(-1, -9), (-1, -4.2), (4, -3.9), (7, -4.4), (11, -3.7), (16, -4.3), (16, -9)],
        INK,
        root,
        shadow=0.1,
    )
    ridge = [
        (-16, -9),
        (-16, -2.4),
        (-13, -1.3),
        (-10.5, -1.6),
        (-7.5, -0.5),
        (-5.2, -0.35),
        (-4.2, 0),
        (3.1, 0),
        (3.3, -0.5),
        (2.6, -1.7),
        (2.9, -2.8),
        (1.6, -4.4),
        (1.9, -6),
        (0.9, -9),
    ]
    poly("ridge", ridge, DEEP, root, shadow=0.2)
    for pts in (
        [(2.2, -0.9), (1.4, -2.2), (1.6, -3.4)],
        [(-1.5, -0.8), (-2.6, -2.4), (-2.2, -4)],
        [(-7, -1.4), (-8.2, -3), (-7.8, -4.4)],
    ):
        stroke("rock", pts, 0.07, SLATE, root, sharp=True, shadow=0)
    # Footprints: it has walked a long way.
    for i in range(5):
        x = -5.4 - i * 1.05
        y = (-0.35, -0.47, -0.85, -1.2, -1.55)[i]
        disc("step", x, y - 0.13, 0.27, INK, root, squash=0.35, shadow=0)

    leg(root, (2.5, 0.42), (5.0, 0.75), (5.1, -2.2))
    g = house(root, lids=0.55, look=(0.7, -0.9))
    heart(g, beat=False)
    kitchen(g, steam=False)
    leg(g, (2.85, 0.3), (4.2, 0.42), (4.05, -2.9))
    # The knee surrenders.
    stroke("flagpole", [(4.24, 0.62), (4.43, 2.28)], 0.07, WOOD, g)
    poly(
        "flag",
        [
            (4.42, 2.2),
            (4.7, 2.28),
            (5.0, 2.16),
            (5.35, 2.22),
            (5.28, 1.66),
            (4.95, 1.6),
            (4.65, 1.72),
            (4.36, 1.64),
        ],
        CREAM,
        g,
    )
    # The house rubs its knee.
    stroke("arm", [(2.95, 3.0), (4.3, 2.55), (3.75, 0.95)], 0.27, CARD, g, shadow=0.08)
    disc("palm", 3.75, 0.82, 0.24, CARD, g, shadow=0.05)
    for dx in (-0.17, 0, 0.17):
        stroke(
            "finger",
            [(3.75 + dx, 0.75), (3.77 + dx * 1.3, 0.48)],
            0.11,
            CARD,
            g,
            shadow=0.02,
        )

    # Levers. One is broken and stays in the tenant's hand.
    rect("console", -2.1, -0.5, 2.6, 3.15, INK, g, shadow=0.06)
    for x, dx in ((-1.8, -0.2), (-1.3, 0.12)):
        stroke("lever", [(x, 3.1), (x + dx, 3.75)], 0.07, WOOD, g)
        disc("ball", x + dx, 3.78, 0.1, CREAM, g)
    stroke("stump", [(-0.8, 3.1), (-0.76, 3.28)], 0.07, WOOD, g)
    stroke("broken_lever", [(1.42, 4.3), (1.72, 4.78)], 0.07, WOOD, g)
    disc("ball", 1.73, 4.8, 0.1, CREAM, g)
    tenant(
        g,
        (0.75, 2.65),
        arms=(((-0.4, 0.75), (-0.2, 0.6)), ((0.42, 0.95), (0.54, 1.3))),
        look=(1, -0.6),
        brows=1,
        mouth=-1.3,
        head_tilt=-6,
    )
    camera("cialo", root, 1.2, 1.35, 23, 2)


def shot_happiness(root):
    """The tenant tries to nail down a patch of light. It has moved again."""
    sky(root, INK)
    g = house(root, wall="#6F8794", lit=False)
    x0, x1, _, y1 = ROOM

    # Window with blinds: the source of the stripes.
    rect("window_frame", -2.55, -1.45, 3.2, 4.75, WOOD, g)
    rect("glass", -2.45, -1.55, 3.3, 4.65, SUN, g, shadow=0)
    for i in range(7):
        y = 3.34 + 0.19 * i
        rect("slat", -2.47, -1.53, y, y + 0.1, INK, g, shadow=0)

    # The places where the light was. Each nail holds nothing.
    def patch(x, y, s=1.0):
        return [
            (x - 0.36 * s, y - 0.4 * s),
            (x + 0.28 * s, y - 0.32 * s),
            (x + 0.4 * s, y + 0.4 * s),
            (x - 0.24 * s, y + 0.32 * s),
        ]

    def nail(x, y):
        stroke("nail", [(x, y), (x - 0.1, y + 0.13)], 0.035, INK, g, shadow=0.03)
        disc("nail_head", x - 0.1, y + 0.13, 0.05, INK, g, shadow=0)

    old = [(-0.95, 4.35), (-0.15, 4.2), (0.62, 4.02)]
    for x, y in old:
        pts = patch(x, y)
        for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
            for k in range(4):
                a, b = (k + 0.2) / 4, (k + 0.7) / 4
                stroke(
                    "ghost",
                    [
                        (ax + (bx - ax) * a, ay + (by - ay) * a),
                        (ax + (bx - ax) * b, ay + (by - ay) * b),
                    ],
                    0.022,
                    CREAM,
                    g,
                    shadow=0,
                )
        nail(x, y)
    for x, y in ((-1.1, 2.62), (0.95, 2.62), (1.3, 2.62)):
        stroke(
            "spare_nail", [(x, y + 0.02), (x + 0.2, y + 0.05)], 0.035, INK, g, shadow=0
        )

    tenant(
        g,
        (0.72, 2.65),
        arms=(((-0.44, 1.02), (-0.36, 1.36)), ((0.36, 0.84), (0.6, 0.98))),
        feet=((-0.26, 0), (0.2, 0)),
        knees=((-0.24, 0.24), (0.24, 0.24)),
        look=(1, 0.5),
        brows=-1,
        mouth=-0.6,
        head_tilt=-8,
    )
    stroke("hammer", [(0.24, 4.3), (0.08, 4.82)], 0.07, WOOD, g)
    stroke("hammer_head", [(-0.1, 4.75), (0.26, 4.87)], 0.15, INK, g)

    # Zebra: shadows of the blinds lie on everything, also on the tenant.
    for i in range(9):
        y = 2.72 + 0.27 * i
        top = min(y + 0.115, y1)
        poly(
            "zebra",
            [
                (x0, y + 0.0),
                (x1, y - 0.12 if y > 2.8 else 2.6),
                (x1, top - 0.12),
                (x0, top),
            ],
            "#1B1D22",
            g,
            shadow=0,
            alpha=0.42,
        )

    # The light itself is on top of the stripes: a check made by the window bars.
    px, py = 2.0, 3.86
    poly("light", patch(px, py, 1.25), SUN, g, shadow=0)
    c = patch(px, py, 1.25)

    def mid(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    for t in (1 / 3, 2 / 3):
        stroke(
            "bar",
            [mid(c[0], c[1], t), mid(c[3], c[2], t)],
            0.045,
            "#6F8794",
            g,
            shadow=0,
        )
        stroke(
            "bar",
            [mid(c[0], c[3], t), mid(c[1], c[2], t)],
            0.045,
            "#6F8794",
            g,
            shadow=0,
        )
    stroke("nail_in_hand", [(1.5, 3.94), (1.62, 3.96)], 0.035, INK, g, shadow=0)
    camera("szczescie", root, 0, 3.86, 6.7, 3)


def shot_life(root):
    """The tenant is on strike and plays dead. The house goes on without him."""
    sky(root, "#20262D")
    for x, y in (
        (-6.2, 5.9),
        (-4.9, 4.2),
        (-5.7, 2.4),
        (4.6, 5.8),
        (5.8, 4.4),
        (4.9, 2.7),
        (6.1, 1.5),
        (-4.4, 6.3),
        (-6.3, 0.9),
    ):
        disc("star", x, y, 0.045, CREAM, root, shadow=0)
    g = house(root, wall="#B9C4C4", lids=0.62, look=(0, -0.8))
    heart(g)
    kitchen(g)

    # Window and lamp.
    rect("window_frame", 1.4, 2.4, 3.45, 4.7, WOOD, g)
    rect("night", 1.5, 2.3, 3.55, 4.6, DEEP, g, shadow=0)
    stroke("bar", [(1.9, 3.55), (1.9, 4.6)], 0.06, WOOD, g, shadow=0)
    stroke("cord", [(-0.45, 5.0), (-0.45, 4.62)], 0.03, INK, g, shadow=0)
    poly(
        "light",
        [(-0.62, 4.42), (-0.28, 4.42), (0.75, 2.6), (-1.65, 2.6)],
        SUN,
        g,
        shadow=0,
        alpha=0.4,
    )
    poly("shade", [(-0.78, 4.4), (-0.12, 4.4), (-0.3, 4.66), (-0.6, 4.66)], INK, g)

    blob(
        "pillow",
        [
            (-1.95, 2.62),
            (-1.15, 2.62),
            (-1.08, 2.8),
            (-1.25, 2.93),
            (-1.85, 2.93),
            (-2.02, 2.8),
        ],
        CREAM,
        g,
    )
    tenant(
        g,
        (0.4, 2.98),
        rot=90,
        arms=(((-0.24, 0.72), (0.12, 0.68)), ((0.34, 0.72), (0.2, 0.62))),
        feet=((-0.1, -0.02), (0.14, -0.02)),
        knees=((-0.1, 0.24), (0.12, 0.24)),
        eyes=("shut", "open"),
        look=(-0.4, -1),
        mouth=-0.5,
    )
    # A flower for the occasion.
    stroke("stem", [(-0.45, 3.2), (-0.42, 3.5), (-0.5, 3.78)], 0.04, LEAF, g)
    for a in range(0, 360, 60):
        disc(
            "petal",
            -0.5 + 0.1 * math.cos(rad(a)),
            3.84 + 0.1 * math.sin(rad(a)),
            0.075,
            CREAM,
            g,
            shadow=0.015,
        )
    disc("pistil", -0.5, 3.84, 0.05, BRASS, g, shadow=0)
    camera("zycie", root, 0, 3.3, 12.4, 4)


SHOTS = (shot_interior, shot_body, shot_happiness, shot_life)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--render", action="store_true", help="render the stills")
    ap.add_argument(
        "--only", default="1,2,3,4", help="shots to render, for example 1,3"
    )
    ap.add_argument("--scale", type=int, default=100, help="percent of 1920x1080")
    ap.add_argument("--out", type=Path, default=HERE / "out")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, len(SHOTS)
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = a.scale
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = 16

    global _layer
    for i, shot in enumerate(SHOTS):
        _layer = 0
        shot(group(shot.__name__, None, (60 * i, 0)))
    sc.camera = sc.timeline_markers[0].camera

    # internal=True: the text lives in the .blend file, without a link to the disk.
    bpy.data.texts.load(str(HERE / "tekst.txt"), internal=True).name = "tekst.txt"

    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "lokator.blend"))
    if a.render:
        for n in map(int, a.only.split(",")):
            marker = next(m for m in sc.timeline_markers if m.frame == n)
            sc.frame_set(n)
            sc.camera = marker.camera
            sc.render.filepath = str(out / "stills" / f"{n}_{marker.name}.png")
            bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
