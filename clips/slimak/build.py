"""Build the snail clip.

blender -b --factory-startup -P build.py -- [--bpm 96] [--audio song.wav] [--scale 100] [--stills 1,2.5]
Render: blender -b out/slimak.blend -a
"""

import argparse
import math
import random
import sys
from pathlib import Path

import bpy
from bpy_extras import anim_utils

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from timeline import (  # noqa: E402
    ADVENTURES,
    BARS,
    CAMERA,
    HOLDS,
    HOME_DEG,
    LAP,
    SEASONS,
    SHOTS,
    STRIKE,
    TRAIL,
    TRAIL_COLOUR_CYCLES,
    Timeline,
    home_pass,
)

R = 10.0  # planet radius
rad = math.radians
INK = "#24252B"
STORM_TREE_DEG = STRIKE / LAP * 360 % 360 - 15  # just behind the snail at the strike
RAINBOW = ["#D1493A", "#E08A3C", "#E8C25A", "#6FA05A", "#4A93A0", "#4B66A8", "#8A5A9E"]
RED = "#C93A2B"  # only the runner has this colour
CREAM = "#EFE6D2"

# Stored in the .blend as the text block "tekst"
LYRICS = """\
ślimak pędziwiatr mknie przez świat,
nie zatrzymuje się ani na chwilę,
nie zauważa, że mimo tego,
albo nawet przez to,
cały czas jest w tyle
"""

PALETTE = {
    "spring": {
        "sky": "#DDD6C3",
        "sun": "#F1EBDB",
        "ground": "#75866B",
        "soil": "#46554A",
        "hill": "#94A287",
        "leaf": "#8C9F70",
    },
    "summer": {
        "sky": "#E2C48C",
        "sun": "#F4E3B8",
        "ground": "#5C7048",
        "soil": "#3B4A37",
        "hill": "#8E9660",
        "leaf": "#4C6640",
    },
    "autumn": {
        "sky": "#C69B7B",
        "sun": "#E6C39B",
        "ground": "#77583F",
        "soil": "#46342B",
        "hill": "#9C7154",
        "leaf": "#9A4F27",
    },
    "winter": {
        "sky": "#8896A3",
        "sun": "#C3CBD0",
        "ground": "#E6E6E0",
        "soil": "#46505C",
        "hill": "#A9B4BC",
        "leaf": "#A9B4BC",
    },
}

# ---------------------------------------------------------------- helpers


def rgba(hexa):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return tuple(lin(int(hexa[i : i + 2], 16)) for i in (1, 3, 5)) + (1.0,)


def mat(color):
    """`color` is a hex value or the name of a season-driven colour from PALETTE."""
    name, hexa = (
        (color, PALETTE["spring"][color])
        if color in PALETTE["spring"]
        else (f"flat_{color}", color)
    )
    m = bpy.data.materials.get(name)
    if m is None:
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        nt = m.node_tree
        nt.nodes.clear()
        em = nt.nodes.new("ShaderNodeEmission")
        em.name = "Flat"
        em.inputs["Color"].default_value = rgba(hexa)
        # Paper grain: fixed to the screen, so it does not depend on the zoom.
        co = nt.nodes.new("ShaderNodeTexCoord")
        aspect = nt.nodes.new("ShaderNodeVectorMath")
        aspect.operation = "MULTIPLY"
        aspect.inputs[1].default_value = (16 / 9, 1, 1)
        noise = nt.nodes.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value = 170
        noise.inputs["Detail"].default_value = 3
        rng = nt.nodes.new("ShaderNodeMapRange")
        for i, v in enumerate((0.3, 0.7, 0.86, 1.1), 1):
            rng.inputs[i].default_value = v
        nt.links.new(co.outputs["Window"], aspect.inputs[0])
        nt.links.new(aspect.outputs[0], noise.inputs["Vector"])
        nt.links.new(noise.outputs[0], rng.inputs[0])
        nt.links.new(rng.outputs[0], em.inputs["Strength"])
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(em.outputs[0], out.inputs["Surface"])
        m.diffuse_color = rgba(hexa)
    return m


def add(name, data, parent=None, loc=(0, 0, 0), color=None, rot=0.0, scale=1.0):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    o.rotation_euler.z = rot
    o.scale = (scale, scale, scale)
    if color:
        data.materials.append(mat(color))
    return o


def empty(name, parent=None, loc=(0, 0, 0), rot=0.0, scale=1.0):
    o = add(name, None, parent, loc, None, rot, scale)
    o.empty_display_size = 0.3
    return o


def poly(name, pts, color, parent=None, loc=(0, 0, 0), rot=0.0):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x, y, 0) for x, y in pts], [], [range(len(pts))])
    return add(name, me, parent, loc, color, rot)


def disc(name, r, color, parent=None, loc=(0, 0, 0), a0=0, a1=360, n=64, squash=1.0):
    pts = [
        (
            r * math.cos(rad(a0 + (a1 - a0) * i / n)),
            squash * r * math.sin(rad(a0 + (a1 - a0) * i / n)),
        )
        for i in range(n + (a1 - a0 != 360))
    ]
    return poly(name, pts, color, parent, loc)


def rect(name, w, h, color, parent=None, loc=(0, 0, 0), rot=0.0):
    return poly(
        name,
        [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)],
        color,
        parent,
        loc,
        rot,
    )


def spline(cu, pts, closed):
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for bp, (x, y) in zip(sp.bezier_points, pts):
        bp.co = (x, y, 0)
        bp.handle_left_type = bp.handle_right_type = "AUTO"
    sp.use_cyclic_u = closed
    return sp


def blob(name, pts, color, parent=None, loc=(0, 0, 0)):
    """Smooth filled shape."""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    spline(cu, pts, True)
    return add(name, cu, parent, loc, color)


def stroke(name, pts, width, color, parent=None, loc=(0, 0, 0)):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = width / 2
    cu.use_fill_caps = True
    spline(cu, pts, False)
    o = add(name, cu, parent, loc, color)
    o.scale.z = 0.01  # keep the tube inside its own layer
    return o


def fcurves(idb):
    ad = idb.animation_data
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def key(idb, path, keys, index=-1, interp=None, cycle=False):
    """keys: [(frame, value)]"""
    for f, v in keys:
        if index >= 0:
            getattr(idb, path)[index] = v
        else:
            setattr(idb, path, v)
        idb.keyframe_insert(path, index=index, frame=f)
    for fc in fcurves(idb):
        if fc.data_path == path and (index < 0 or fc.array_index == index):
            if interp:
                for k in fc.keyframe_points:
                    k.interpolation = interp
            if cycle:
                fc.modifiers.new("CYCLES")


def story_points(keys):
    """Linear story motion [(bar, value)] with extra points where the story clock changes speed."""
    out = list(keys)
    for (b0, v0), (b1, v1) in zip(keys, keys[1:]):
        for b in {b for hold in HOLDS for b in hold[:2]}:
            if b0 < b < b1:
                out.append((b, v0 + (v1 - v0) * (b - b0) / (b1 - b0)))
    return sorted(out)


def story_key(idb, path, keys, t, index=-1):
    key(
        idb,
        path,
        [(t.frame(b), v) for b, v in story_points(keys)],
        index=index,
        interp="LINEAR",
    )


def show(root, start, end=None):
    """Visible in [start, end). Blender does not pass hide flags to children."""
    for o in [root, *root.children_recursive]:
        for path in ("hide_render", "hide_viewport"):
            ks = ([(0, True)] if start > 1 else []) + [(start, False)]
            if end:
                ks.append((end, True))
            key(o, path, ks, interp="CONSTANT")


def hide_during(root, start, end):
    """Hide an object with its children in [start, end). Other visibility keys stay."""
    for o in [root, *root.children_recursive]:
        for path in ("hide_render", "hide_viewport"):
            if not o.animation_data or path not in [c.data_path for c in fcurves(o)]:
                key(o, path, [(0, False)])
            key(o, path, [(start, True), (end, False)], interp="CONSTANT")


def on_planet(name, deg, parent, z=0.0, r=R):
    """Empty on the surface, `deg` clockwise from the top, up = away from the centre."""
    a = rad(deg)
    return empty(name, parent, (r * math.sin(a), r * math.cos(a), z), -a)


# ---------------------------------------------------------------- characters


def eye(parent, x, y, z, r, heavy_lid=False):
    e = empty("eye", parent, (x, y, z))
    disc("eye_rim", r, INK, e, n=128)
    disc("eye_white", r * 0.8, "#F7F1E1", e, (0, 0, 0.001), n=128)
    disc("pupil", r * 0.4, INK, e, (r * 0.36, -r * 0.08, 0.002), n=96)
    if heavy_lid:
        disc("lid", r * 0.96, INK, e, (0, 0, 0.003), 12, 160, n=96)
    return e


def snail(name, parent, shell_color, beat, amount=0.04, heavy_lid=False):
    """A plain silhouette with eyes only. Returns (root, moving part, head)."""
    root = empty(name, parent)
    g = empty("breath", root)
    for i, sign in enumerate((1, -1)):
        lo, hi = 1 + sign * amount, 1 - sign * amount
        key(
            g,
            "scale",
            [(1, lo), (1 + beat, hi), (1 + 2 * beat, lo)],
            index=i,
            cycle=True,
        )
    blob(
        "body",
        [
            (-1.75, 0.0),
            (-0.9, 0.2),
            (0.1, 0.34),
            (0.66, 0.6),
            (0.86, 1.0),
            (1.14, 1.16),
            (1.38, 1.0),
            (1.36, 0.55),
            (1.3, 0.16),
            (1.1, 0.0),
            (0.0, -0.03),
        ],
        INK,
        g,
    )
    head = empty("head", g, (1.12, 0.95, 0))
    for x, y in ((-0.1, 0.8), (0.4, 0.72)):
        stroke("stalk", [(0, 0), (x * 0.4 + 0.02, y * 0.55), (x, y)], 0.065, INK, head)
        eye(head, x, y, 0.02 + x * 0.01, 0.23, heavy_lid)
    shell_parts(g, shell_color, (-0.2, 0.92, 0.1))
    return root, g, head


def shell_parts(parent, color, loc, rot=0.0):
    s = empty("shell", parent, loc, rot)
    disc("shell_rim", 0.88, INK, s)
    disc("shell_fill", 0.81, color, s, (0, 0, 0.01))
    pts = [
        (
            (0.03 + 0.036 * i) * math.cos(i * 0.6 - 0.9),
            (0.03 + 0.036 * i) * math.sin(i * 0.6 - 0.9),
        )
        for i in range(21)
    ]
    stroke("spiral", pts, 0.05, INK, s, (0, 0, 0.02))
    return s


def stand(o, x):
    """Put a child of a surface point on the curved ground, x units to the side."""
    a = x / R
    o.location.x, o.location.y = R * math.sin(a), R * math.cos(a) - R
    o.rotation_euler.z = -a


def stages(o, t, sizes):
    """Scale of a home object in each stage of life. It changes while the snail is away."""
    keys = [(1, sizes[0])]
    for lap in range(4):
        b = home_pass(lap) + 2.1
        keys += [(t.frame(b), sizes[lap]), (t.frame(b + 1.2), sizes[lap + 1])]
    key(o, "scale", [(f, (max(s, 0.0001),) * 3) for f, s in keys])


# ---------------------------------------------------------------- world


def tree(parent, rng, height=2.4):
    g = empty("tree", parent)
    stroke("trunk", [(0, -0.1), (0.04, height * 0.45), (0, height)], 0.15, INK, g)
    for y, dx, dy in (
        (0.45, -0.62, 0.7),
        (0.55, 0.66, 0.62),
        (0.7, -0.45, 0.62),
        (0.78, 0.42, 0.55),
    ):
        stroke(
            "branch",
            [
                (0.02, height * y),
                (dx * 0.55, height * y + dy * 0.45),
                (dx, height * y + dy),
            ],
            0.075,
            INK,
            g,
        )
    for x, y, r in (
        (-0.5, 0.86, 0.62),
        (0.5, 0.88, 0.66),
        (0, 1.12, 0.78),
        (0.05, 0.75, 0.55),
    ):
        c = disc(
            "leaves", r * rng.uniform(0.9, 1.1), "leaf", g, (x, height * y, 0.02), n=48
        )
        c["leaves"] = True
    return g


def leaves_follow_seasons(t):
    f = t.frame
    for o in bpy.data.objects:
        if o.get("leaves"):
            key(
                o,
                "scale",
                [
                    (f(b), (max(s, 0.0001),) * 3)
                    for b, s in (
                        (0, 0.8),
                        (3.2, 0.8),
                        (5.2, 1),
                        (11, 1),
                        (15, 0),
                        (20.2, 0),
                        (23, 0.8),
                    )
                ],
            )


def scenery(planet, rng):
    for deg in range(12, 360, 33):  # low hills behind everything
        g = on_planet("hill", deg, planet, -1, R - 0.5)
        w = rng.uniform(2.2, 3.4)
        disc("hill", w, "hill", g, (0, 0, 0), 0, 180, squash=rng.uniform(0.35, 0.6))
    deg = 8.0
    while deg < 354:
        if abs(deg - HOME_DEG) > 24 and abs(deg - STORM_TREE_DEG) > 9:
            g = on_planet("spot", deg, planet, 0.5)
            kind = rng.choice(["tree", "tree", "pole", "reeds", "stone"])
            if kind == "tree":
                tree(g, rng, rng.uniform(1.7, 2.7))
            elif kind == "pole":
                rect("pole", 0.09, 3.0, INK, g, (0, 1.4, 0))
                for y in (2.55, 2.25):
                    rect("bar", 0.8, 0.07, INK, g, (0, y, 0))
            elif kind == "reeds":
                for i in range(7):
                    x = (i - 3) * 0.12
                    stroke(
                        "reed",
                        [
                            (x, -0.05),
                            (x * 1.2, 0.35),
                            (x * 1.7, rng.uniform(0.5, 0.95)),
                        ],
                        0.035,
                        INK,
                        g,
                    )
            else:
                disc(
                    "stone",
                    rng.uniform(0.25, 0.5),
                    INK,
                    g,
                    (0, -0.05, 0),
                    0,
                    180,
                    squash=0.75,
                )
        deg += rng.uniform(8, 13)


def home(planet, t, rng):
    """Somebody waits here. The runner passes and does not look."""
    f = t.frame
    g = on_planet("HOME", HOME_DEG, planet, 1.5)

    big = tree(g, rng, 3.3)
    big.name = "home_tree"
    stand(big, -1.5)
    stages(big, t, (0.28, 0.65, 1.0, 1.0, 0.28))

    house = empty("house", g, (0, 0, -0.1))
    stand(house, 2.9)
    poly(
        "walls",
        [(-0.85, -0.1), (0.85, -0.1), (0.85, 1.2), (0, 2.0), (-0.85, 1.2)],
        "#5C5560",
        house,
    )
    rect("chimney", 0.2, 0.7, "#5C5560", house, (0.5, 1.75, 0))
    window = rect("window", 0.46, 0.5, "#F0C265", house, (0, 0.72, 0.01))
    key(
        window,
        "scale",
        [(f(home_pass(2) + 2), (1, 1, 1)), (f(home_pass(2) + 2.2), (0.0001,) * 3)],
    )
    stages(house, t, (0, 1, 1, 1, 0))

    teal, b = "#5E8C93", t.beat
    # (name, x, size in each stage)
    for name, x, sizes in (
        ("WAITING", 0.2, (0.62, 0.8, 0.8, 0, 0.62)),
        ("CHILD", 1.75, (0, 0.36, 0.7, 0, 0)),
    ):
        spot = empty(name + "_stage", g, (0, 0, 0.3))
        stand(spot, x)
        stages(spot, t, sizes)
        s, _, head = snail(name, spot, teal, b, 0.015)
        turn, look = [(1, -1.0)], [(1, 0.0)]
        for lap in range(BARS // LAP):
            # Looks towards the runner, turns after him, then lowers the head.
            p = home_pass(lap) + 0.12 + 0.02 * x
            turn += [
                (f(p), -1.0),
                (f(p) + 9, 1.0),
                (f(p + 2), 1.0),
                (f(p + 2) + 9, -1.0),
            ]
            look += [
                (f(p - 0.7), 0.0),
                (f(p - 0.4), rad(12)),
                (f(p + 0.35), rad(12)),
                (f(p + 0.9), rad(-38)),
                (f(p + 2), rad(-38)),
                (f(p + 2.3), 0.0),
            ]
        key(s, "scale", turn, index=0)
        key(head, "rotation_euler", look, index=2)

    left = empty("EMPTY_SHELL", g, (0.2, 0, 0.3))
    stages(left, t, (0, 0, 0, 0.8, 0))
    shell_parts(left, "#7F9094", (0, 0.72, 0), rad(-65))
    disc("snow_cap", 0.72, "#E6E6E0", left, (0, 1.12, 0.05), 25, 155, squash=0.68)
    disc("snow_drift", 1.25, "#E6E6E0", left, (0, -0.05, 0.06), 0, 180, squash=0.24)


def runner(t):
    b = t.beat
    root = empty("RUNNER", None, (0, R, 5), rad(-3))
    _, g, head = snail("runner", root, RED, b / 2, 0.05, heavy_lid=True)
    key(
        head,
        "rotation_euler",
        [(1, rad(-8)), (1 + b / 2, rad(-12)), (1 + b, rad(-8))],
        index=2,
        cycle=True,
    )
    return root


def trail(t):
    """Rainbow spiral. It sinks into the planet at a constant rate, so its shape on the
    screen does not change: only the colours and the visible length move."""
    pitch, per_lap, laps = 1.2, 180, 6
    verts, faces, us = [], [], []
    for i in range(laps * per_lap + 1):
        u = i / per_lap
        a, r = -u * 2 * math.pi, R - pitch * u
        w = 0.13 * min(1, 0.35 + u * 8)
        for rr in (r - w, r + w):
            verts.append((rr * math.sin(a), rr * math.cos(a), 0))
            us.append(u)
        if i:
            faces.append((2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i))
    me = bpy.data.meshes.new("trail")
    me.from_pydata(verts, [], faces)
    me.attributes.new("laps", "FLOAT", "POINT").data.foreach_set("value", us)
    add("RAINBOW_TRAIL", me, None, (0, 0, 3))
    m = mat("#010203")
    m.name = "rainbow"
    me.materials.append(m)

    nt = m.node_tree
    flat = nt.nodes["Flat"]
    out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")

    def math_node(op, a, b=None):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation = op
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            elif v is not None:
                nt.links.new(v, n.inputs[i])
        return n.outputs[0]

    def value(name, keys):
        n = nt.nodes.new("ShaderNodeValue")
        n.name = name
        for b, v in story_points(keys):
            n.outputs[0].default_value = v
            n.outputs[0].keyframe_insert("default_value", frame=t.frame(b))
        for fc in fcurves(nt):
            if name in fc.data_path:
                for k in fc.keyframe_points:
                    k.interpolation = "LINEAR"
        return n.outputs[0]

    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "laps"
    laps_out = at.outputs["Fac"]
    phase = value("Phase", [(0, 0.0), (BARS, float(TRAIL_COLOUR_CYCLES))])
    hue = math_node(
        "SUBTRACT",
        phase,
        math_node("MULTIPLY", laps_out, TRAIL_COLOUR_CYCLES * LAP / BARS),
    )
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    el = ramp.color_ramp.elements
    colours = RAINBOW + RAINBOW[:1]
    el[0].color, el[1].color = rgba(colours[0]), rgba(colours[-1])
    for i, c in enumerate(colours[1:-1], 1):
        el.new(i / (len(colours) - 1)).color = rgba(c)
    nt.links.new(math_node("FLOORED_MODULO", hue, 1.0), ramp.inputs[0])
    nt.links.new(ramp.outputs[0], flat.inputs["Color"])

    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(
        math_node("LESS_THAN", laps_out, value("Length", TRAIL)), mix.inputs[0]
    )
    nt.links.new(nt.nodes.new("ShaderNodeBsdfTransparent").outputs[0], mix.inputs[1])
    nt.links.new(flat.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])


# ---------------------------------------------------------------- adventures


def orbit(name, z):
    """Pivot in the planet centre. Rotate it by -degrees to move clockwise."""
    return empty(name, None, (0, 0, z))


def frog(t):
    """Jumps over the snail."""
    f, (b0, b1) = t.frame, ADVENTURES["frog"]
    pivot = orbit("FROG", 7)
    key(
        pivot,
        "rotation_euler",
        [(f(b0), rad(62)), (f(b1), rad(-62))],
        index=2,
        interp="LINEAR",
    )
    g = empty("frog", pivot, (0, R, 0), 0, 1.15)
    blob(
        "frog_body",
        [
            (-0.6, 0.1),
            (-0.35, 0.5),
            (0.2, 0.78),
            (0.62, 0.72),
            (0.6, 0.45),
            (0.2, 0.12),
        ],
        "#55733F",
        g,
    )
    stroke(
        "hind_leg",
        [(-0.3, 0.3), (-0.02, 0.42), (-0.5, 0.02), (-0.15, 0.0)],
        0.13,
        "#3F5830",
        g,
        (0, 0, 0.02),
    )
    stroke(
        "fore_leg",
        [(0.3, 0.35), (0.42, 0.15), (0.55, 0.0)],
        0.1,
        "#3F5830",
        g,
        (0, 0, 0.02),
    )
    eye(g, 0.4, 0.82, 0.03, 0.17)
    n, step = 5, (f(b1) - f(b0)) / 5
    y, tilt = [], []
    for i in range(n):
        s = f(b0) + i * step
        top = 3.1 if i == n // 2 else 1.3
        y += [(s, R), (s + step / 2, R + top)]
        tilt += [(s + step * 0.1, rad(28)), (s + step * 0.9, rad(-28))]
    key(g, "location", y + [(f(b1), R)], index=1)
    key(g, "rotation_euler", tilt, index=2)
    show(pivot, f(b0), f(b1))


def crow(t):
    """Dives for the snail and misses."""
    f, (b0, b1) = t.frame, ADVENTURES["crow"]
    g = empty("CROW", None, (0, 0, 7), 0, 1.25)
    path = [
        (0, 12, 17.5, 25),
        (0.48, -2.9, 11.5, 12),
        (0.62, -5.2, 11.9, -20),
        (1, -15, 17.5, -30),
    ]
    at = [(f(b0 + (b1 - b0) * u), x, y, a) for u, x, y, a in path]
    key(g, "location", [(k[0], k[1]) for k in at], index=0)
    key(g, "location", [(k[0], k[2]) for k in at], index=1)
    key(g, "rotation_euler", [(k[0], rad(k[3])) for k in at], index=2)
    blob(
        "crow_body",
        [
            (-0.95, 0.05),
            (-0.7, 0.24),
            (0.0, 0.26),
            (0.9, 0.0),
            (1.25, -0.12),
            (0.9, -0.16),
            (0.0, -0.24),
            (-0.7, -0.12),
        ],
        INK,
        g,
    )
    poly(
        "beak",
        [(-0.88, 0.14), (-1.4, -0.06), (-0.88, -0.04)],
        "#D9A03F",
        g,
        (0, 0, 0.01),
    )
    eye(g, -0.72, 0.1, 0.02, 0.11).scale.x = -1
    for name, z in (("near_wing", 0.02), ("far_wing", -0.02)):
        w = poly(
            name,
            [(-0.45, 0), (0.4, 0), (0.75, 0.75), (1.0, 1.5), (0.5, 1.2), (0.0, 0.8)],
            INK,
            g,
            (0, 0.05, z),
        )
        s = 1 if z > 0 else -1
        key(w, "scale", [(s, 1.0), (s + 6, -0.6), (s + 12, 1.0)], index=1, cycle=True)
    for x in (-0.1, 0.15):
        stroke("claw", [(x, -0.15), (x - 0.1, -0.42), (x - 0.28, -0.46)], 0.05, INK, g)
    show(g, f(b0), f(b1))


def train(t):
    """Overtakes the snail with the lights on."""
    f, (b0, b1) = t.frame, ADVENTURES["train"]
    pivot = orbit("TRAIN", 4)
    story_key(pivot, "rotation_euler", [(b0, rad(130)), (b1, rad(-195))], t, index=2)
    for i in range(6):
        car = on_planet("car", -10.4 * i, pivot, 0.01 * i)
        rect("coupling", 0.6, 0.08, INK, car, (-0.9, 0.42, 0))
        for x in (-0.5, 0.5):
            disc("wheel", 0.2, INK, car, (x, 0.18, 0.02), n=28)
            disc("hub", 0.07, CREAM, car, (x, 0.18, 0.03), n=16)
        if i:
            rect("car_body", 1.55, 1.0, "#3E5F6B", car, (0, 0.85, 0.01))
            rect("roof", 1.65, 0.1, INK, car, (0, 1.38, 0.02))
            for x in (-0.48, 0, 0.48):
                rect("car_window", 0.3, 0.36, "#F0C265", car, (x, 0.98, 0.02))
        else:
            rect("boiler", 1.2, 0.62, INK, car, (0.25, 0.68, 0.01))
            rect("cab", 0.62, 1.15, INK, car, (-0.45, 0.92, 0.01))
            rect("cab_window", 0.28, 0.3, "#F0C265", car, (-0.45, 1.15, 0.02))
            rect("funnel", 0.22, 0.5, INK, car, (0.55, 1.2, 0.01))
            disc("lamp", 0.11, "#F0C265", car, (0.86, 0.8, 0.03), n=20)
            for k in range(8):
                puff = disc(
                    "smoke",
                    0.18 + 0.055 * k,
                    CREAM,
                    car,
                    (0, 0, -0.05 - 0.01 * k),
                    n=32,
                )
                x, y = 0.5 - 0.55 * k, 1.65 + 0.15 * k - 0.012 * k * k
                puff.location.x, puff.location.y = x, y
                key(
                    puff,
                    "location",
                    [(1 - k * 3, y), (7 - k * 3, y + 0.12), (13 - k * 3, y)],
                    index=1,
                    cycle=True,
                )
    show(pivot, f(b0), f(b1))


def storm(planet, t, rng):
    """Lightning strikes a tree one step behind the snail. The tree falls."""
    f, (b0, b1) = t.frame, ADVENTURES["storm"]
    g = on_planet("STORM_TREE", STORM_TREE_DEG, planet, 0.6)
    tr = tree(g, rng, 2.6)
    hit, fall = f(STRIKE), f(SHOTS["eye"][1]) + 3
    key(
        tr,
        "rotation_euler",
        [
            (fall, 0.0),
            (fall + 16, rad(84)),
            (fall + 21, rad(76)),
            (fall + 26, rad(82)),
            (f(19.8), rad(82)),
            (f(19.8) + 1, 0.0),
        ],
        index=2,
    )
    key(
        tr,
        "scale",
        [
            (f(19), (1, 1, 1)),
            (f(19.7), (0.0001,) * 3),
            (f(20.2), (0.0001,) * 3),
            (f(23), (1, 1, 1)),
        ],
    )

    a = rad(-15)
    tip = (R + 2.7) * math.sin(a), (R + 2.7) * math.cos(a)
    cloud = empty("STORM_CLOUD", None, (0, 15.0, 6))
    key(
        cloud,
        "location",
        [(f(b0), 15), (hit - 6, tip[0]), (hit + 14, tip[0] - 0.4), (f(b1), -19)],
        index=0,
    )
    for x, y, r in (
        (-1.9, 0, 0.7),
        (-0.9, 0.35, 1.0),
        (0.4, 0.45, 1.15),
        (1.6, 0.1, 0.85),
        (0.3, -0.15, 0.8),
    ):
        disc("cloud", r, "#4A4A55", cloud, (x, y, 0), n=48)
    show(cloud, f(b0), f(b1))

    x, y = tip
    bolt = poly(
        "LIGHTNING",
        [
            (x + 0.5, 15.2),
            (x - 0.25, 13.6),
            (x + 0.08, 13.65),
            (x, y),
            (x + 0.5, 14.0),
            (x + 0.15, 13.95),
            (x + 0.9, 15.2),
        ],
        "#FFF3C4",
        None,
        (0, 0, 5.5),
    )
    glow = rect("LIGHTNING_SKY", 90, 60, "#5B4440", None, (0, 0, -9))
    for o in (bolt, glow):
        for path in ("hide_render", "hide_viewport"):
            key(
                o,
                path,
                [
                    (0, True),
                    (hit, False),
                    (hit + 3, True),
                    (hit + 6, False),
                    (hit + 10, True),
                ],
                interp="CONSTANT",
            )
    for i in range(3):
        fl = blob(
            "FLAME",
            [(-0.2, 0), (-0.22, 0.3), (0, 0.8), (0.2, 0.32), (0.18, 0)],
            ("#E08A3C", "#E8C25A", "#E08A3C")[i],
            tr,
            ((-0.18, 0.08, 0.3)[i], (1.0, 1.5, 1.95)[i], 0.05),
        )
        key(
            fl,
            "scale",
            [(hit + i, 0.7), (hit + i + 4, 1.25), (hit + i + 8, 0.7)],
            index=1,
            cycle=True,
        )
        show(fl, hit + 2, f(14.6))


def snowball(t, rng):
    """Chases the snail, grows and falls apart just before it hits."""
    f, (b0, b1) = t.frame, ADVENTURES["snowball"]
    pivot = orbit("SNOWBALL", 4.5)
    key(
        pivot,
        "rotation_euler",
        [(f(b0), rad(66)), (f(b1), rad(18.5))],
        index=2,
        interp="LINEAR",
    )
    ball = empty("ball", pivot, (0, R, 0))
    key(
        ball,
        "scale",
        [(f(b0), (0.3, 0.3, 1)), (f(b1), (1.25, 1.25, 1))],
        interp="LINEAR",
    )
    key(
        ball,
        "location",
        [(f(b0), R + 0.25), (f(b1), R + 1.2)],
        index=1,
        interp="LINEAR",
    )
    key(
        ball,
        "rotation_euler",
        [(f(b0), 0), (f(b1), rad(-900))],
        index=2,
        interp="LINEAR",
    )
    disc("ball_rim", 1.0, INK, ball)
    disc("ball_fill", 0.94, "#F2F2EC", ball, (0, 0, 0.01))
    for a in (0, 130, 240):
        stroke(
            "ball_line",
            [
                (0.7 * math.cos(rad(a + d)), 0.7 * math.sin(rad(a + d)))
                for d in (0, 30, 60)
            ],
            0.05,
            "#8896A3",
            ball,
            (0, 0, 0.02),
        )
    show(pivot, f(b0), f(b1))
    a = rad(-18.5)
    cx, cy = (R + 1.2) * math.sin(a), (R + 1.2) * math.cos(a)
    for i in range(22):
        d = rng.uniform(0, 2 * math.pi)
        far = rng.uniform(1.0, 3.2)
        c = disc(
            "SNOW_CHUNK", rng.uniform(0.12, 0.42), "#F2F2EC", None, (cx, cy, 4.6), n=8
        )
        end = f(b1) + rng.randint(14, 24)
        key(
            c,
            "location",
            [(f(b1), cx + 0.7 * math.cos(d)), (end, cx + far * math.cos(d) - 1)],
            index=0,
        )
        key(
            c,
            "location",
            [
                (f(b1), cy + 0.7 * math.sin(d)),
                (f(b1) + 7, cy + far * abs(math.sin(d))),
                (end, cy - 1.6),
            ],
            index=1,
        )
        key(c, "scale", [(f(b1), (1, 1, 1)), (end, (0.0001,) * 3)])
        show(c, f(b1), end)


def rocket(t):
    """Somebody leaves this world. It flies one lap in the time the snail needs for a third."""
    f, (b0, b1) = t.frame, ADVENTURES["rocket"]
    pivot = orbit("ROCKET", 7)
    story_key(pivot, "rotation_euler", [(b0, rad(125)), (b1, rad(-190))], t, index=2)
    g = empty("rocket", pivot, (0, R, 0), 0, 1.1)
    u = b1 - b0
    key(
        g,
        "location",
        [
            (f(b0), R - 0.5),
            (f(b0 + 0.35 * u), R + 3.1),
            (f(b0 + 0.6 * u), R + 3.1),
            (f(b1), R + 22),
        ],
        index=1,
    )
    key(
        g,
        "rotation_euler",
        [
            (f(b0), rad(70)),
            (f(b0 + 0.35 * u), 0),
            (f(b0 + 0.6 * u), 0),
            (f(b1), rad(50)),
        ],
        index=2,
    )
    blob(
        "hull",
        [(-0.8, 0.3), (0.2, 0.38), (1.25, 0.0), (0.2, -0.38), (-0.8, -0.3)],
        CREAM,
        g,
    )
    poly("fin", [(-0.85, 0.2), (-0.2, 0.3), (-1.15, 0.75)], INK, g, (0, 0, 0.01))
    poly("fin", [(-0.85, -0.2), (-1.15, -0.75), (-0.2, -0.3)], INK, g, (0, 0, 0.01))
    disc("porthole", 0.2, INK, g, (0.3, 0, 0.02), n=28)
    disc("porthole_light", 0.13, "#F0C265", g, (0.3, 0, 0.03), n=28)
    fire = blob(
        "fire",
        [(0, 0.24), (-0.8, 0.16), (-1.7, 0), (-0.8, -0.16), (0, -0.24)],
        "#E08A3C",
        g,
        (-0.8, 0, -0.01),
    )
    key(fire, "scale", [(1, 1.0), (3, 0.6), (5, 1.0)], index=0, cycle=True)
    show(pivot, f(b0), f(b1))


def seasons(t):
    for name in PALETTE["spring"]:
        inp = mat(name).node_tree.nodes["Flat"].inputs["Color"]
        for bar, season in SEASONS:
            inp.default_value = rgba(PALETTE[season][name])
            inp.keyframe_insert("default_value", frame=t.frame(bar))


def air(t, rng):
    f = t.frame
    rect("sky", 400, 300, "sky", None, (0, 0, -20))
    pivot = empty("SUN", None, (0, 0, -10))
    disc("sun", 2.3, "sun", pivot, (0, 14.2, 0), n=128)
    # The sun overtakes the runner in each lap.
    story_key(
        pivot,
        "rotation_euler",
        [(0, rad(-25)), (BARS, rad(-25 - 360 * BARS / LAP))],
        t,
        index=2,
    )

    for b0, b1 in ((2.75, 4.75), (13.25, 15.2)):  # birds leave him behind
        flock = empty("BIRDS", None, (0, 0, 2))
        for i in range(7):
            row = (i + 1) // 2
            side = 1 if i % 2 else -1
            bird = empty(
                "bird",
                flock,
                (-0.75 * row, 0.42 * row * side + rng.uniform(-0.1, 0.1), 0),
            )
            for sx in (-1, 1):
                w = stroke(
                    "wing",
                    [(0, 0), (sx * 0.16, 0.13), (sx * 0.36, 0.06)],
                    0.05,
                    INK,
                    bird,
                )
                s = 1 - rng.uniform(0, 12)
                key(
                    w,
                    "scale",
                    [(s, 1.0), (s + 6, -0.5), (s + 12, 1.0)],
                    index=1,
                    cycle=True,
                )
        key(flock, "location", [(f(b0), -17), (f(b1), 21)], index=0, interp="LINEAR")
        key(flock, "location", [(f(b0), 12.4), (f(b1), 14.2)], index=1)
        show(flock, f(b0), f(b1))

    for kind, count, b0, b1 in (("leaf", 120, 10.4, 14.8), ("snow", 190, 14.4, 21.2)):
        for i in range(count):
            r = rng.uniform(0.05, 0.12)
            x = rng.uniform(-26, 26)
            if kind == "leaf":
                o = poly(
                    "falling_leaf",
                    [(-0.2, 0), (0, 0.09), (0.2, 0), (0, -0.09)],
                    "#9A4F27",
                    None,
                    (x, 0, 8),
                )
            else:
                o = disc("snowflake", r, "#F2F2EC", None, (x, 0, 8), n=12)
            p = rng.uniform(170, 300)
            s = 1 - rng.uniform(0, p)
            key(
                o,
                "location",
                [(s, 16.0), (s + p, -16.0)],
                index=1,
                interp="LINEAR",
                cycle=True,
            )
            key(
                o,
                "location",
                [(s, x), (s + p / 4, x + 0.7), (s + p / 2, x)],
                index=0,
                cycle=True,
            )
            if kind == "leaf":
                key(
                    o,
                    "rotation_euler",
                    [(s, 0), (s + p / 3, rad(360))],
                    index=2,
                    interp="LINEAR",
                    cycle=True,
                )
            j = rng.uniform(0, 1.2)
            key(
                o,
                "scale",
                [
                    (f(b0 + j), (0.0001,) * 3),
                    (f(b0 + j) + 12, (1,) * 3),
                    (f(b1 - j) - 12, (1,) * 3),
                    (f(b1 - j), (0.0001,) * 3),
                ],
            )


# ---------------------------------------------------------------- cutaways


def shot_camera(name, t, parent, widths, centre):
    """Orthographic camera for one cutaway. widths: [(fraction of the shot, visible width)].
    centre: camera centre in the space of the parent. Returns (camera, start, end)."""
    f0, f1 = (t.frame(b) for b in SHOTS[name])
    data = bpy.data.cameras.new(f"CAM_{name}")
    data.type = "ORTHO"
    data.clip_end = 200
    cam = add(f"CAM_{name}", data, parent, (*centre, 45))
    key(data, "ortho_scale", [(f0 + u * (f1 - f0), w) for u, w in widths])
    sc = bpy.context.scene
    sc.timeline_markers.new(name, frame=f0).camera = cam
    sc.timeline_markers.new(f"{name}_end", frame=f1).camera = sc.camera
    return cam, f0, f1


def interior(cam, f0, f1, widths):
    """Foreground fixed to the frame. The unit is the picture width."""
    g = empty(cam.name + "_interior", cam, (0, 0, -15))
    for i in (0, 1):
        key(g, "scale", [(f0 + u * (f1 - f0), w) for u, w in widths], index=i)
    return g


def blink(root, frames, start=0):
    """Call it after show(): the lids must stay hidden from the first visible frame."""
    for e in [
        o
        for o in root.children_recursive
        if o.type == "EMPTY" and o.name.startswith("eye")
    ]:
        lid = disc("closed_lid", 0.19, "#5E8C93", e, (0, 0, 0.004), n=96)
        for path in ("hide_render", "hide_viewport"):
            ks = [(start, True)] + [
                k for fr in frames for k in ((fr, False), (fr + 4, True))
            ]
            key(lid, path, ks, interp="CONSTANT")


def shot_waiting(t):
    """The runner leaves the picture. The other snail looks after him."""
    shot_camera(
        "waiting", t, bpy.data.objects["HOME"], ((0, 3.9), (1, 2.9)), (0.45, 0.85)
    )
    f0, f1 = (t.frame(b) for b in SHOTS["waiting"])
    blink(bpy.data.objects["WAITING"], [f0 + 62, f0 + 104, f0 + 111])


def shot_train_window(t):
    pivot = orbit("TRAIN_VIEW", 0)
    widths = ((0, 7.5), (0.28, 12.0), (0.75, 12.0), (1, 9.0))
    cam, f0, f1 = shot_camera("train_window", t, pivot, widths, (0, 11.2))
    # The train goes once around the planet and overtakes the snail for the second time.
    n = f1 - f0
    key(
        pivot,
        "rotation_euler",
        [
            (f0, rad(8)),
            (f0 + 0.24 * n, rad(-30)),
            (f0 + 0.76 * n, rad(-332)),
            (f1, rad(-378)),
        ],
        index=2,
    )
    hide_during(bpy.data.objects["TRAIN"], f0, f1)
    g = interior(cam, f0, f1, widths)
    wall, frame = "#2F4650", "#1E2A31"
    w, h, cy = 0.74, 0.37, 0.035  # window
    for side in (-1, 1):
        rect("wall", 1.2, 0.5, wall, g, (0, cy + side * (h / 2 + 0.25), 0))
    for side in (-1, 1):
        rect("wall", 0.5, 1.0, wall, g, (side * (w / 2 + 0.25), 0, 0))
        rect("window_frame", 0.018, h + 0.018, frame, g, (side * w / 2, cy, 0.01))
        top, bottom = cy + h / 2, cy - h / 2
        out, edge = side * (w / 2 + 0.012), side * (w / 2 - 0.1)
        poly(
            "curtain",
            [
                (out, top),
                (edge, top),
                (edge + side * 0.022, cy + 0.02),
                (edge + side * 0.062, cy - 0.06),
                (edge + side * 0.05, bottom),
                (out, bottom),
            ],
            "#A65E3A",
            g,
            (0, 0, 0.02),
        )
        for k in (0.35, 0.68):
            stroke(
                "fold",
                [
                    (edge + side * 0.11 * k, top),
                    (edge + side * (0.05 + 0.06 * k), cy - 0.06),
                ],
                0.003,
                "#7E4429",
                g,
                (0, 0, 0.021),
            )
    for y in (cy - h / 2, cy + h / 2):
        rect("window_frame", w + 0.018, 0.018, frame, g, (0, y, 0.03))
    rect("sill", w + 0.07, 0.022, "#8A6A4C", g, (0, cy - h / 2 - 0.014, 0.04))
    # The frog from the first lap is a passenger now.
    p = empty("passenger", g, (0.2, -0.3, 0.1))
    blob(
        "frog_back",
        [
            (-0.13, -0.05),
            (-0.12, 0.08),
            (-0.07, 0.15),
            (0.0, 0.17),
            (0.07, 0.15),
            (0.12, 0.08),
            (0.13, -0.05),
        ],
        "#55733F",
        p,
    )
    for x in (-0.05, 0.05):
        disc("frog_eye_bump", 0.036, "#55733F", p, (x, 0.165, 0.001), n=48)
        eye(p, x, 0.17, 0.002, 0.028).scale.x = -1
    b = t.beat / 4
    key(
        p,
        "location",
        [(1, -0.3), (1 + b, -0.295), (1 + 2 * b, -0.3)],
        index=1,
        cycle=True,
    )
    show(g, f0, f1)


def shot_eye(t):
    """The lightning is only a reflection. The lid does not move."""
    _, f0, f1 = shot_camera("eye", t, None, ((0, 1.35), (1, 0.92)), (1.66, 11.5))
    hit = t.frame(STRIKE)
    front = [
        o
        for o in bpy.data.objects["RUNNER"].children_recursive
        if o.name.startswith("eye") and o.type == "EMPTY" and o.location.x > 0
    ][0]
    bolt = poly(
        "REFLECTED_BOLT",
        [
            (0.014, 0.036),
            (-0.022, -0.012),
            (-0.002, -0.009),
            (-0.016, -0.058),
            (0.026, 0.004),
            (0.006, 0.003),
            (0.034, 0.036),
        ],
        "#FFF3C4",
        front,
        (0.075, -0.02, 0.0025),
    )
    for path in ("hide_render", "hide_viewport"):
        key(
            bolt,
            path,
            [
                (0, True),
                (hit, False),
                (hit + 3, True),
                (hit + 6, False),
                (hit + 10, True),
            ],
            interp="CONSTANT",
        )
    fire = blob(
        "REFLECTED_FIRE",
        [(-0.013, 0), (-0.014, 0.02), (0, 0.055), (0.013, 0.02), (0.011, 0)],
        "#E08A3C",
        front,
        (0.06, -0.075, 0.0025),
    )
    key(fire, "scale", [(1, 0.7), (4, 1.2), (7, 0.7)], index=1, cycle=True)
    key(fire, "scale", [(hit + 10, 0.4), (f1, 1.7)], index=0)
    show(fire, hit + 10, f1)


def shot_empty_shell(t, rng):
    """The camera stops for the first time. The runner does not."""
    home_obj = bpy.data.objects["HOME"]
    _, f0, f1 = shot_camera(
        "empty_shell", t, home_obj, ((0, 9.6), (1, 6.6)), (0.5, 1.75)
    )
    # This camera turns with the planet, so it needs its own snow that falls straight down.
    for o in list(bpy.data.objects):
        if o.name.startswith("snowflake"):
            hide_during(o, f0, f1)
    for _ in range(60):
        o = disc(
            "still_snow", rng.uniform(0.03, 0.085), "#F2F2EC", home_obj, (0, 0, 6), n=16
        )
        x, p = rng.uniform(-5, 6), rng.uniform(110, 190)
        s = 1 - rng.uniform(0, p)
        key(
            o,
            "location",
            [(s, 5.2), (s + p, -1.6)],
            index=1,
            interp="LINEAR",
            cycle=True,
        )
        key(
            o,
            "location",
            [(s, x), (s + p / 2, x + 0.4), (s + p, x)],
            index=0,
            cycle=True,
        )
        show(o, f0, f1)


def shot_porthole(t, rng):
    """The grown child leaves and looks back at the small world."""
    widths = ((0, 62.0), (1, 160.0))
    pivot = orbit("ROCKET_VIEW", 0)
    cam, f0, f1 = shot_camera("porthole", t, pivot, widths, (0, 0))
    key(
        pivot,
        "rotation_euler",
        [(f0, rad(-14)), (f1, rad(8))],
        index=2,
        interp="LINEAR",
    )
    hide_during(bpy.data.objects["ROCKET"], f0, f1)
    for o in list(bpy.data.objects):
        if o.name.startswith("snowflake"):
            hide_during(o, f0, f1)
    space = rect("SPACE", 400, 300, "#252B3A", None, (0, 0, -15))
    show(space, f0, f1)
    for _ in range(220):
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(13, 75)
        star = disc(
            "space_star",
            rng.uniform(0.12, 0.42),
            CREAM,
            None,
            (d * math.cos(a), d * math.sin(a), -14),
            n=12,
        )
        show(star, f0, f1)

    g = interior(cam, f0, f1, widths)

    def ring(name, r0, r1, color, z, n=160):
        c = [
            (math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n))
            for i in range(n)
        ]
        me = bpy.data.meshes.new(name)
        me.from_pydata(
            [(r * x, r * y, 0) for r in (r0, r1) for x, y in c],
            [],
            [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)],
        )
        return add(name, me, g, (0, 0.01, z), color)

    ring("cabin", 0.235, 0.9, "#4B4652", 0)
    ring("rim", 0.23, 0.262, "#8C8791", 0.01)
    ring("rim_shadow", 0.225, 0.231, INK, 0.02)
    for i in range(12):
        a = rad(30 * i + 15)
        disc(
            "rivet",
            0.0055,
            INK,
            g,
            (0.246 * math.cos(a), 0.01 + 0.246 * math.sin(a), 0.02),
            n=20,
        )
    seat = empty("child_passenger", g, (0.2, -0.285, 0.1))
    seat.scale = (-0.082, 0.082, 1)
    child, _, _ = snail("grown_child", seat, "#5E8C93", t.beat, 0.015)
    show(g, f0, f1)
    blink(child, [f0 + 40, f0 + 95, f0 + 102], f0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=96)
    ap.add_argument("--audio")
    ap.add_argument("--scale", type=int, default=100, help="percent of 1920x1080")
    ap.add_argument("--stills", help="render these bars, for example 1,5.5")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    bpy.ops.wm.read_factory_settings(use_empty=True)
    t = Timeline(bpm=a.bpm)
    f = t.frame
    rng = random.Random(11)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, t.end
    sc.render.fps = t.fps
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = a.scale
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = 8

    air(t, rng)
    planet = empty("PLANET")
    disc("ground", R, "ground", planet, n=256)
    disc("soil", R - 0.4, "soil", planet, (0, 0, 0.02), n=256)
    scenery(planet, rng)
    home(planet, t, rng)
    storm(planet, t, rng)
    leaves_follow_seasons(t)
    trail(t)
    frog(t)
    crow(t)
    train(t)
    snowball(t, rng)
    rocket(t)
    story_key(
        planet, "rotation_euler", [(0, 0), (BARS, rad(360 * BARS / LAP))], t, index=2
    )
    runner(t)
    seasons(t)

    cam_data = bpy.data.cameras.new("Camera")
    cam_data.type = "ORTHO"
    cam_data.clip_end = 200
    cam = add("Camera", cam_data, None, (0, 0, 50))
    sc.camera = cam
    key(cam_data, "ortho_scale", [(f(b), w) for b, w in CAMERA])
    key(
        cam,
        "location",
        [(f(b), 11.4 - (w - 14) * 11.4 / 36) for b, w in CAMERA],
        index=1,
    )

    sc.timeline_markers.new("main", frame=1).camera = cam
    shot_waiting(t)
    shot_train_window(t)
    shot_eye(t)
    shot_empty_shell(t, rng)
    shot_porthole(t, rng)

    if a.audio:
        ed = sc.sequence_editor_create()
        ed.strips.new_sound("song", str(Path(a.audio).resolve()), 1, 1)
        sc.render.use_sequencer = False

    lyrics = bpy.data.texts.new("tekst")
    lyrics.write(LYRICS)
    lyrics.cursor_set(0)

    out = HERE / "out"
    out.mkdir(exist_ok=True)
    sc.render.filepath = str(out / "frames" / "f_####")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "slimak.blend"))
    for b in a.stills.split(",") if a.stills else []:
        sc.frame_set(f(float(b)))
        sc.render.filepath = str(out / "stills" / f"bar_{float(b):05.2f}.png")
        bpy.ops.render.render(write_still=True)


main()
