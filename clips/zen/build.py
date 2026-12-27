"""Build the zen clip: ink on paper, one red accent. In the last verse the room gets colours.

blender -b --factory-startup -P build.py -- [--bpm 70] [--audio song.wav] [--scale 100] [--stills 1,2.5]
Render: blender -b out/zen.blend -a
"""

import argparse
import math
import random
import sys
from pathlib import Path

import bpy
from bpy_extras import anim_utils
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from timeline import (  # noqa: E402
    BARS,
    BURST,
    CAMERA,
    CHORUS,
    CHORUSES,
    CUTS,
    DUCK_LANDS,
    EVENTS,
    EXHALES,
    FINALE,
    HOLD,
    THOUGHTS,
    Timeline,
    breath_keys,
    song_text,
)

INK = "#23242A"
PAPER = "#EFE7D6"
GREY = "#8D8B86"
NIGHT = "#7E8C96"
WALL = "#F0D6A4"
ASK_FOLD = -0.75
RED = "#C4362A"  # only the cushion and the stamps
SEA = "#6F8F99"
DEEP = "#34505F"
SEAT_X = -2.6
SURFACE = 12.5  # water level in the wide shot
PUDDLE = (2.6, -0.1)
FONTS = [
    "/System/Library/Fonts/Noteworthy.ttc",
    "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf",
]
rng = random.Random(7)
# Verse 3: (bar, size of the head from 0 to 1).
GROWTH = [(36.2, 0.22), (37.35, 0.42), (38.4, 0.6), (38.7, 0.7), (38.95, 0.78)]
GROWTH += [(39.2, 0.86), (39.45, 0.93), (39.7, 1.0)]

# ---------------------------------------------------------------- materials


def rgba(hexa):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return tuple(lin(int(hexa[i : i + 2], 16)) for i in (1, 3, 5)) + (1.0,)


class Nodes:
    """Small helper for node trees: values and sockets are both valid inputs."""

    def __init__(self, tree):
        self.t = tree

    def new(self, kind, *inputs, **props):
        n = self.t.nodes.new(kind)
        for k, v in props.items():
            setattr(n, k, v)
        for i, v in enumerate(inputs):
            if isinstance(v, bpy.types.NodeSocket):
                self.t.links.new(v, n.inputs[i])
            elif v is not None:
                n.inputs[i].default_value = v
        return n

    def math(self, op, *inputs):
        return self.new("ShaderNodeMath", *inputs, operation=op).outputs[0]

    def ramp(self, x, a, b, lo=0.0, hi=1.0):
        return self.new("ShaderNodeMapRange", x, a, b, lo, hi).outputs[0]

    def noise(self, vector, scale, w=None, detail=2.0):
        n = self.new("ShaderNodeTexNoise", noise_dimensions="4D" if w else "3D")
        self.t.links.new(vector, n.inputs["Vector"])
        n.inputs["Scale"].default_value = scale
        n.inputs["Detail"].default_value = detail
        if w:
            self.t.links.new(w, n.inputs["W"])
        return n.outputs[0]

    def prop(self, name):
        return self.new(
            "ShaderNodeAttribute", attribute_type="OBJECT", attribute_name=name
        ).outputs["Fac"]


def material(color, kind):
    """kind: "ink" for brush strokes (needs UV), "wash" for filled shapes,
    "wind" for strokes that travel along their path, "mist" for soft clouds."""
    name = f"{kind}_{color}"
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    m.node_tree.nodes.clear()
    n = Nodes(m.node_tree)
    alpha = n.prop("alpha")

    # The hand-drawn line changes a little every 8 frames.
    boil = n.new("ShaderNodeValue")
    d = boil.outputs[0].driver_add("default_value").driver
    d.expression = "floor(frame / 8) * 1.7"

    # Below the "clip" height the object is hidden (the fish in the puddle).
    pos = n.new("ShaderNodeSeparateXYZ", n.new("ShaderNodeNewGeometry").outputs[0])
    alpha = n.math(
        "MULTIPLY", alpha, n.math("GREATER_THAN", pos.outputs[1], n.prop("clip"))
    )

    obj = n.new("ShaderNodeTexCoord").outputs["Object"]
    if kind in ("ink", "wind"):
        uv = n.new("ShaderNodeUVMap", uv_map="stroke").outputs[0]  # (length, side)
        part = n.new("ShaderNodeUVMap", uv_map="part").outputs[0]  # (0..1 along, -)
        s = n.new("ShaderNodeSeparateXYZ", uv)
        u = n.new("ShaderNodeSeparateXYZ", part).outputs[0]
        side = n.math("ABSOLUTE", s.outputs[1])
        rough = n.noise(obj, 5.0, boil.outputs[0], 3.0)
        side = n.math("ADD", side, n.ramp(rough, 0.3, 0.7, -0.22, 0.12))
        edge = n.ramp(side, 0.98, 0.84)
        # Dry brush: long streaks that open toward the end of the stroke.
        streak_at = n.new(
            "ShaderNodeCombineXYZ",
            n.math("MULTIPLY", s.outputs[0], 0.5),
            n.math("MULTIPLY", s.outputs[1], 6.0),
        ).outputs[0]
        streak = n.ramp(n.noise(streak_at, 1.5), 0.25, 0.75)
        dryness = n.math("MULTIPLY", n.prop("dry"), n.math("POWER", u, 1.5))
        gap = n.math("SUBTRACT", streak, dryness)
        ink = n.ramp(gap, -0.02, 0.1)
        reveal = n.ramp(n.math("SUBTRACT", n.prop("reveal"), u), 0.0, 0.012)
        if kind == "wind":
            # Only the part between "tail" and "reveal" is visible, thin at both ends.
            near = n.math(
                "MINIMUM",
                n.math("SUBTRACT", u, n.prop("tail")),
                n.math("SUBTRACT", n.prop("reveal"), u),
            )
            body = n.math("POWER", n.ramp(near, 0.0, 0.26), 0.7)
            edge = n.ramp(side, body, n.math("MULTIPLY", body, 0.75))
            reveal = n.math("GREATER_THAN", body, 0.03)
        for x in (edge, ink, reveal):
            alpha = n.math("MULTIPLY", alpha, x)
        shade = n.ramp(streak, 0, 1, 1.35, 0.9)
    elif kind == "mist":
        radius = n.new("ShaderNodeVectorMath", obj, operation="LENGTH").outputs[1]
        cloud = n.ramp(n.noise(obj, 1.6, boil.outputs[0], 4.0), 0.3, 0.75)
        soft = n.math("POWER", n.ramp(radius, 1.0, 0.0), 1.4)
        alpha = n.math("MULTIPLY", alpha, n.math("MULTIPLY", soft, cloud))
        shade = 1.0
    else:
        lo, hi = (0.96, 1.03) if color in (PAPER, NIGHT, WALL) else (0.85, 1.18)
        shade = n.ramp(n.noise(obj, 0.9, None, 5.0), 0.3, 0.7, lo, hi)

    base = rgba(color)
    if color == SEA:
        y = n.new("ShaderNodeSeparateXYZ", obj).outputs[1]
        mix = n.new("ShaderNodeMix", data_type="RGBA")
        m.node_tree.links.new(n.ramp(y, 0, -14), mix.inputs["Factor"])
        mix.inputs[6].default_value = rgba("#9DB4B4")
        mix.inputs[7].default_value = rgba(DEEP)
        base = mix.outputs[2]

    # Paper grain, fixed to the screen.
    win = n.new("ShaderNodeTexCoord").outputs["Window"]
    win = n.new(
        "ShaderNodeVectorMath", win, (16 / 9, 1, 1), operation="MULTIPLY"
    ).outputs[0]
    grain = n.ramp(n.noise(win, 190.0, None, 3.0), 0.3, 0.7, 0.9, 1.07)
    em = n.new("ShaderNodeEmission", base, n.math("MULTIPLY", shade, grain))
    clear = n.new("ShaderNodeBsdfTransparent")
    out = n.new("ShaderNodeMixShader", alpha, clear.outputs[0], em.outputs[0])
    n.new("ShaderNodeOutputMaterial", out.outputs[0])
    return m


# ---------------------------------------------------------------- objects


def add(name, data, parent=None, loc=(0, 0, 0), color=None, kind="wash", alpha=1.0):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    o["tail"] = -1.0
    o["alpha"], o["reveal"], o["dry"], o["clip"] = float(alpha), 1.01, 0.0, -999.0
    if color:
        data.materials.append(material(color, kind))
    return o


def empty(name, parent=None, loc=(0, 0, 0)):
    return add(name, None, parent, loc)


def smooth(pts, closed=False, step=8):
    """Catmull-Rom through the points."""
    n, out = len(pts), []
    for i in range(n if closed else n - 1):
        p = [
            pts[(i + j) % n] if closed else pts[min(max(i + j, 0), n - 1)]
            for j in (-1, 0, 1, 2)
        ]
        for k in range(step):
            t = k / step
            out.append(
                tuple(
                    0.5
                    * (
                        2 * b
                        + (c - a) * t
                        + (2 * a - 5 * b + 4 * c - d) * t * t
                        + (3 * b - a - 3 * c + d) * t**3
                    )
                    for a, b, c, d in zip(*p)
                )
            )
    return out if closed else out + [tuple(pts[-1])]


def shape(name, pts, color, parent=None, loc=(0, 0, 0), alpha=1.0, soft=True):
    if soft:
        pts = smooth(pts, True)
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x, y, 0) for x, y in pts], [], [range(len(pts))])
    return add(name, me, parent, loc, color, "wash", alpha)


def oval(rx, ry, n=48, a0=0.0, a1=360.0, wobble=0.0):
    full = abs(a1 - a0) == 360
    return [
        (
            rx * math.cos(a) * (1 + wobble * math.sin(3 * a + 1)),
            ry * math.sin(a) * (1 + wobble * math.sin(2 * a)),
        )
        for a in (
            math.radians(a0 + (a1 - a0) * i / (n if full else n - 1)) for i in range(n)
        )
    ]


def brush(
    name,
    pts,
    width,
    color=INK,
    parent=None,
    loc=(0, 0, 0),
    dry=0.0,
    soft=True,
    tip=0.2,
    kind="ink",
):
    """A stroke with pressure: a round start and a thin end."""
    if soft:
        pts = smooth(pts)
    length = [0.0]
    for a, b in zip(pts, pts[1:]):
        length.append(length[-1] + math.dist(a, b))
    verts, uv, part = [], [], []
    last = len(pts) - 1
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, last)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        u = length[i] / length[-1]
        press = min(1, 0.45 + u * 8) * (tip + (1 - tip) * min(1, (1 - u) * 2.5) ** 0.7)
        w = width / 2 * press
        for s in (1, -1):
            verts.append((x - s * dy / d * w, y + s * dx / d * w, 0))
            uv.append((length[i], s))
            part.append((u, 0))
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(last)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    for layer, values in (("stroke", uv), ("part", part)):
        lay = me.uv_layers.new(name=layer)
        for loop in me.loops:
            lay.data[loop.index].uv = values[loop.vertex_index]
    o = add(name, me, parent, loc, color, kind)
    o["dry"] = float(dry)
    return o


def text(name, body, size, color, parent=None, loc=(0, 0, 0)):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body, cu.size = body, size
    cu.offset = size * 0.012  # a heavier pen
    cu.align_x, cu.align_y = "CENTER", "CENTER"
    font = next((p for p in FONTS if Path(p).exists()), None)
    if font:
        cu.font = bpy.data.fonts.load(font, check_existing=True)
    return add(name, cu, parent, loc, color)


# ---------------------------------------------------------------- animation


def fcurves(idb):
    ad = idb.animation_data
    return anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves


def key(idb, path, keys, index=-1, interp=None):
    """keys: [(frame, value)]. A path such as '["alpha"]' is a custom property."""
    for f, v in keys:
        if path.startswith("["):
            idb[path[2:-2]] = float(v)
        elif index >= 0:
            getattr(idb, path)[index] = v
        else:
            setattr(idb, path, v)
        idb.keyframe_insert(path, index=index, frame=f)
    if interp:
        for fc in fcurves(idb):
            if fc.data_path == path and (index < 0 or fc.array_index == index):
                for k in fc.keyframe_points:
                    k.interpolation = interp


def show(root, start, end=None):
    """Visible in [start, end). Blender does not pass hide flags to children."""
    for o in [root, *root.children_recursive]:
        ks = ([(0, True)] if start > 1 else []) + [(start, False)]
        if end:
            ks.append((end, True))
        for path in ("hide_render", "hide_viewport"):
            key(o, path, ks, interp="CONSTANT")


def draw(o, start, end):
    key(o, '["reveal"]', [(start, 0.0), (end, 1.02)])


def pop(o, start, size=1.0, end=None):
    """Appear with a small overshoot. Burst at the end."""
    ks = [(start, 0.01), (start + 5, 1.15 * size), (start + 9, size)]
    if end:
        ks += [(end - 3, size), (end, size * 1.35)]
    key(o, "scale", [(f, (s, s, 1)) for f, s in ks])
    show(o, start, end)


def morph(o, name, target):
    """Shape key that moves `o` to the vertices of `target`. Removes `target`."""
    if not o.data.shape_keys:
        o.shape_key_add(name="rest")
    sk = o.shape_key_add(name=name, from_mix=False)
    for i, v in enumerate(target.data.vertices):
        sk.data[i].co = v.co
    bpy.data.objects.remove(target)
    return sk


def swap(o, times, visible=True):
    """Change the visibility of `o` at each frame in `times`."""
    ks = [(0, visible)]
    for f in times:
        ks.append((f, not visible))
        visible = not visible
    for path in ("hide_render", "hide_viewport"):
        key(o, path, ks, interp="CONSTANT")


def cycles(idb, path):
    for fc in fcurves(idb):
        if fc.data_path == path:
            fc.modifiers.new("CYCLES")


def jump_at_cuts(t, *idbs):
    """No interpolation between the last frame before a cut and the cut."""
    last = {t.frame(c - d) for c in CUTS for d in (0.01, 0.02)}
    last |= {t.frame(c) - 1 for c in CUTS}
    last -= {t.frame(c) for c in CUTS}
    for idb in idbs:
        for fc in fcurves(idb):
            for k in fc.keyframe_points:
                if k.co.x in last:
                    k.interpolation = "CONSTANT"


def link(src, parent=None, loc=None, color=None):
    """A copy that shares the mesh with `src`. `color` changes only this copy."""
    o = src.copy()
    o.animation_data_clear()
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    if loc:
        o.location = loc
    if color:
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = material(color, "wash")
    return o


def tint(o, color):
    """Another ink for this object only. The mesh stays shared."""
    slot = o.material_slots[0]
    kind = slot.material.name.split("_")[0]
    slot.link = "OBJECT"
    slot.material = material(color, kind)


def shoulder(name, parent, at, z):
    """(pivot, arm). Draw the arm in the coordinates of `parent`, turn it with `pivot`."""
    pivot = empty(f"{name}_pivot", parent, (*at, z))
    return pivot, empty(name, pivot, (-at[0], -at[1], 0))


def raise_arm(pivot, fold, keys):
    """keys: [(frame, amount)]: 0 = folded, 1 = raised."""
    key(pivot, "rotation_euler", [(q, fold * (1 - v)) for q, v in keys], index=2)
    key(pivot, "scale", [(q, (0.65 + 0.35 * v,) * 2 + (1,)) for q, v in keys])


def skull_size(bar):
    return max([0, *(v for b, v in GROWTH if b <= bar)])


def to_collection(name, roots):
    """A collection that is not in the scene. It is visible only through its instances."""
    c = bpy.data.collections.new(name)
    for root in roots:
        for o in [root, *root.children_recursive]:
            bpy.context.scene.collection.objects.unlink(o)
            c.objects.link(o)
    return c


def instance(name, collection, loc, size=1.0, flip=False, parent=None):
    g = empty(name, parent, loc)
    g.instance_type, g.instance_collection = "COLLECTION", collection
    g.scale = (-size if flip else size, size, 1)
    return g


def travelling_wave(o, amount, wavelength, speed):
    """y = amount(x) * sin(kx - phase), made from two shape keys, so it needs no handler."""
    k = 2 * math.pi / wavelength
    o.shape_key_add(name="rest")
    keys = []
    for name, fn in (("sin", math.sin), ("cos", math.cos)):
        sk = o.shape_key_add(name=name, from_mix=False)
        sk.slider_min = -1
        for i, v in enumerate(o.data.vertices):
            sk.data[i].co.y += amount(v.co.x, v.co.y) * fn(k * v.co.x)
        keys.append(sk)
    period = round(2 * math.pi / abs(speed))
    for i in range(17):
        p = math.copysign(2 * math.pi * i / 16, speed)
        for sk, value in zip(keys, (math.cos(p), -math.sin(p))):
            sk.value = value
            sk.keyframe_insert("value", frame=1 + period * i / 16)
    for fc in fcurves(o.data.shape_keys):
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
        fc.modifiers.new("CYCLES")


# ---------------------------------------------------------------- scene


def paper(t):
    shape(
        "paper", [(-60, -40), (60, -40), (60, 60), (-60, 60)], PAPER, None, (0, 0, -20)
    )
    night = shape(
        "night",
        [(-60, -40), (60, -40), (60, 60), (-60, 60)],
        NIGHT,
        None,
        (0, 0, -19),
        0.0,
        soft=False,
    )
    f = t.frame
    key(night, '["alpha"]', [(f(4.4), 0), (f(6), 0.75), (f(8.5), 0.95)])
    show(night, 1, f(CHORUS))


def enso(t):
    """Drawn in one breath. In the dream it is the moon."""
    f = t.frame
    g = empty("ENSO", None, (SEAT_X + 0.3, 3.5, -18))
    moon = shape("moon", oval(3.0, 3.0), "#F6EFDC", g, (0, 0, 0), 0.0)
    ring = brush(
        "enso", oval(3.15, 3.1, 90, 250, -95, 0.01), 0.62, INK, g, (0, 0, 0.3), 0.85
    )
    a, b = EVENTS["enso"]
    draw(ring, f(a), f(b))
    key(moon, '["alpha"]', [(f(4.6), 0), (f(6), 0.9)])
    show(moon, 1, f(CHORUS))
    # Turn the blunt start of the stroke away from the chin when the moon rises.
    turn = [(1, 0), (f(4.8), 0), (f(5.8), -0.9), (f(CHORUS), 0)]
    key(ring, "rotation_euler", turn, index=2)
    fcurves(ring).find("rotation_euler", index=2).keyframe_points[
        2
    ].interpolation = "CONSTANT"
    key(
        g,
        "location",
        [
            (f(4.8), (SEAT_X + 0.3, 3.5, -18)),
            (f(8.6), (8.0, 14.2, -18)),
            (f(CHORUS) - 1, (8.2, 14.4, -18)),
        ],
    )
    key(g, "location", [(f(CHORUS), (SEAT_X + 0.3, 3.5, -18))])
    for fc in fcurves(g):
        for k in fc.keyframe_points:
            if k.co.x == f(CHORUS) - 1:
                k.interpolation = "CONSTANT"


def sitter(t):
    f, e = t.frame, EVENTS
    root = empty("SITTER", None, (SEAT_X, 0, 0))
    mat = brush(
        "mat",
        [(-3.0, 0.02), (-1.5, -0.03), (0, 0), (1.6, 0.03), (3.2, 0)],
        0.3,
        INK,
        root,
        (0, 0, -0.3),
        0.55,
        tip=0.6,
    )
    mat.shape_key_add(name="rest")
    boat = mat.shape_key_add(name="boat")
    for i, v in enumerate(mat.data.vertices):
        boat.data[i].co.y += 1.25 * abs(v.co.x / 3) ** 3 - 0.1
    key(boat, "value", [(f(4.7), 0), (f(5.6), 1), (f(CHORUS) - 1, 1)])
    key(boat, "value", [(f(CHORUS), 0)])
    shape(
        "cushion",
        [
            (-1.5, 0.3),
            (-1.2, 0.62),
            (0, 0.7),
            (1.3, 0.62),
            (1.65, 0.32),
            (1.2, 0.08),
            (0, 0.04),
            (-1.2, 0.08),
        ],
        RED,
        root,
        (0, 0, -0.2),
    )

    g = empty("breathing", root, (0, 0.6, 0))
    shape(
        "robe",
        [
            (-1.05, 0.0),
            (-1.18, 0.7),
            (-0.95, 1.6),
            (-0.5, 2.3),
            (0.05, 2.5),
            (0.4, 2.2),
            (0.55, 1.5),
            (0.95, 0.95),
            (1.7, 0.7),
            (2.1, 0.35),
            (1.9, 0.02),
            (0.5, -0.05),
        ],
        INK,
        g,
    )
    for name, pts, w in (
        ("sleeve", [(-0.35, 1.75), (-0.3, 1.1), (0.1, 0.75), (0.75, 0.75)], 0.09),
        ("fold", [(-0.6, 0.25), (0.3, 0.3), (1.3, 0.25)], 0.07),
    ):
        o = brush(name, pts, w, GREY, g, (0, 0, 0.05), 0.4)
        if name == "sleeve":
            resting = [o]
    resting.append(shape("hand", oval(0.27, 0.16, 16), PAPER, g, (1.0, 0.8, 0.1)))

    head = empty("HEAD", g, (0.05, 2.3, 0.3))
    face = [
        (0.0, 0.05),
        (-0.55, 0.35),
        (-0.72, 0.95),
        (-0.45, 1.55),
        (0.2, 1.8),
        (0.8, 1.55),
        (1.02, 1.1),
        (1.06, 0.92),
        (1.34, 0.72),
        (1.1, 0.58),
        (1.02, 0.3),
        (0.65, 0.02),
    ]
    screaming = [
        (-0.05, -0.08),
        (-0.6, 0.3),
        (-0.74, 0.95),
        (-0.45, 1.58),
        (0.2, 1.84),
        (0.8, 1.62),
        (1.02, 1.28),
        (1.08, 1.12),
        (1.38, 1.0),
        (1.16, 0.76),
        (1.14, -0.5),
        (0.6, -0.72),
    ]
    swollen = [(0.0, 0.05), (-1.5, 0.6), (-3.1, 2.3), (-2.8, 4.7), (-0.5, 5.8)]
    swollen += [(2.0, 5.0), (2.2, 2.6), (1.1, 1.0), *face[8:]]
    jaw, skull = [], []
    for name, build in (
        ("face", lambda pts: shape("face", pts, PAPER, head)),
        (
            "face_line",
            lambda pts: brush(
                "face_line",
                smooth(pts + pts[:1]),
                0.11,
                INK,
                head,
                (0, 0, 0.05),
                tip=0.8,
            ),
        ),
    ):
        o = build(face)
        jaw.append(morph(o, "scream", build(screaming)))
        skull.append(morph(o, "balloon", build(swollen)))
    top = empty("TOP", head)
    shape("topknot", oval(0.27, 0.24, 14, wobble=0.06), INK, top, (0.02, 1.98, 0.1))
    brush("hair", [(0.02, 2.1), (-0.25, 2.4), (-0.5, 2.38)], 0.08, INK, top)
    brush(
        "ear",
        [(0.02, 1.02), (-0.2, 1.05), (-0.22, 0.8), (-0.02, 0.72)],
        0.08,
        INK,
        head,
        (0, 0, 0.1),
    )
    brow = brush(
        "brow", [(0.5, 1.32), (0.7, 1.4), (0.92, 1.33)], 0.09, INK, head, (0, 0, 0.1)
    )
    closed = brush(
        "eye_closed",
        [(0.5, 1.02), (0.68, 0.92), (0.88, 1.0)],
        0.09,
        INK,
        head,
        (0, 0, 0.1),
        tip=0.6,
    )
    opened = empty("eye_open", head, (0.7, 1.02, 0.15))
    shape("eye_rim", oval(0.24, 0.24), INK, opened)
    shape("eye_white", oval(0.18, 0.18), "#FAF5E8", opened, (0, 0, 0.02))
    pupil = shape("pupil", oval(0.09, 0.09, 20), INK, opened, (0.05, 0, 0.04))
    ahead, high, at_duck = (0.05, 0.0), (0.0, 0.09), (0.08, -0.06)
    looks = [(0, ahead), (e["eye_opens"] + 0.1, (0.02, 0.02))]
    looks += [(e["eye_opens"] + 0.17, (0.09, -0.07)), (17.6, (0.09, -0.07))]
    looks += [
        (18, (0.09, 0)),
        (32.5, (0.09, 0)),
        (35, ahead),
        (36.2, high),
        (41.4, high),
    ]
    looks += [(41.6, (0.03, 0.09)), (41.9, (0.09, 0.03)), (42.1, at_duck)]
    looks += [(48.4, at_duck), (50, ahead), (52.4, ahead)]
    looks += [(FINALE["eyes_meet"], at_duck), (55.4, at_duck), (55.7, (0.09, 0.05))]
    looks += [(56.9, (0.09, 0.05)), (57.2, at_duck)]
    for i in (0, 1):
        key(pupil, "location", [(f(b), at[i]) for b, at in looks], index=i)
    hand0, hand1 = FINALE["hand"]
    awake = [(f(e["jerk"]), f(e["jerk"]) + 16)]
    awake += [(f(c) + 3, f(c) + 22) for c in CUTS]
    awake += [(f(c + 6.6), f(c + 7.4)) for c in CHORUSES[:3]]
    awake += [(f(19.6), f(20.4)), (f(21.7), f(22.3)), (f(23), f(25.95))]
    awake += [(f(36.3), f(37.05)), (f(37.45), f(38.15)), (f(38.5), f(39.9))]
    awake += [(f(39.9) + 4, f(41)), (f(41) + 4, f(42.75))]
    awake += [(f(FINALE["sitter_wakes"]), f(53.2)), (f(53.2) + 4, f(55.5))]
    awake += [(f(55.5) + 4, f(60)), (f(hand0 + 0.15), f(hand1 + 0.35))]
    awake.sort()
    for o in [opened, *opened.children_recursive, closed]:
        visible_when_awake = o is not closed
        ks = [(0, visible_when_awake)]
        for a, b in awake:
            ks += [(a, not visible_when_awake), (b, visible_when_awake)]
        for path in ("hide_render", "hide_viewport"):
            key(o, path, ks, interp="CONSTANT")

    lips = brush(
        "lips", [(0.72, 0.36), (0.88, 0.33), (1.0, 0.38)], 0.08, INK, head, (0, 0, 0.1)
    )
    s0, s1 = (f(b) for b in e["scream"])
    wind = f(e["scream_windup"])
    leaves = f(e["no_leaves"])

    # The mouth opens to the edge of the face, so it reads as a jaw and not as a spot.
    mouth = empty("MOUTH", head, (0.6, 0.3, 0.2))
    shape(
        "mouth_hole",
        [(0.6, 0.42), (0.1, 0.36), (-0.2, 0.02), (-0.12, -0.42), (0.2, -0.66)]
        + [(0.55, -0.62), (0.62, -0.1)],
        INK,
        mouth,
    )
    shape(
        "teeth",
        [(0.08, 0.32), (0.58, 0.38), (0.56, 0.2), (0.12, 0.17)],
        PAPER,
        mouth,
        (0, 0, 0.05),
        soft=False,
    )
    shape(
        "tongue",
        [(-0.02, -0.42), (0.1, -0.22), (0.34, -0.2), (0.5, -0.4), (0.3, -0.56)],
        GREY,
        mouth,
        (0, 0, 0.05),
    )
    eye = brush(
        "eye_squeezed",
        [(0.42, 1.28), (0.66, 1.18), (0.9, 1.1), (0.66, 1.04), (0.44, 0.92)],
        0.1,
        INK,
        head,
        (0, 0, 0.1),
        soft=False,
        tip=0.6,
    )
    angry = brush(
        "brow_scream",
        [(0.36, 1.58), (0.66, 1.52), (0.98, 1.34)],
        0.13,
        INK,
        head,
        (0, 0, 0.1),
    )
    arms = []
    for side, pts, hand in (
        ("back", [(-0.55, 1.75), (-1.25, 1.85), (-1.85, 2.75)], (-1.95, 2.95)),
        ("front", [(0.05, 1.6), (0.95, 1.05), (1.75, 1.55)], (1.92, 1.72)),
    ):
        back = side == "back"
        pivot, g_arm = shoulder(f"ARM_{side}", g, pts[0], -0.05 if back else 0.1)
        late = 0 if back else 2
        ks = [(s0 - 3 + late, 0.0), (s0 + 2 + late, 1.12), (s0 + 6 + late, 0.96)]
        ks += [
            (q, 1 + 0.05 * (-1) ** i)
            for i, q in enumerate(range(s0 + 14, leaves - 4, 7))
        ]
        # When the balloon is gone, there is no strength left.
        ks += [(leaves + 3, 1.0), (leaves + 18 + 3 * late, 0.12), (s1, 0.0)]
        raise_arm(pivot, 1.5 if back else -0.75, ks)
        brush(f"arm_{side}", pts, 0.62, INK, g_arm, tip=0.75)
        shape(f"hand_{side}", oval(0.2, 0.24, 16), PAPER, g_arm, (*hand, 0.05))
        for i in range(3):
            c = math.radians(60 * i + (60 if side == "back" else 0))
            x, y = hand
            tip = (x + 0.42 * math.cos(c), y + 0.42 * math.sin(c))
            brush("finger", [hand, tip], 0.13, PAPER, g_arm, (0, 0, 0.06), tip=0.7)
        arms.append(g_arm)
    for o in [*mouth.children, eye, angry]:
        swap(o, [s0, s1])
    for o in (c for a in arms for c in a.children):
        swap(o, [s0 - 3, s1])
    swap(brow, [0, s0, s1])
    chat = shape("chat", oval(0.15, 0.17, 20), INK, head, (0.88, 0.33, 0.12))
    ks = [(1 + 5 * i, v) for i, v in enumerate((0.25, 1.1, 0.5, 1.2, 0.3, 0.8, 0.25))]
    key(chat, "scale", [(q, (1, v, 1)) for q, v in ks])
    cycles(chat, "scale")
    swap(chat, [f(20), f(22.8)])
    smile = brush(
        "smile",
        [(0.58, 0.46), (0.78, 0.27), (1.03, 0.42)],
        0.09,
        INK,
        head,
        (0, 0, 0.1),
        tip=0.6,
    )
    happy = [f(FINALE["smile"]), f(66.8)]
    swap(smile, happy)
    swap(lips, [0, s0, s1, f(20), f(22.8), *happy])

    # "Think, please": an open hand waits for the answer.
    pivot, asking = shoulder("ARM_ask", g, (0.05, 1.6), 0.1)
    reach = [(0.05, 1.6), (0.9, 1.15), (1.6, 1.4), (2.2, 1.75)]
    brush("arm_ask", reach, 0.5, INK, asking, tip=0.8)
    palm = [
        (2.1, 1.72),
        (2.35, 1.66),
        (2.75, 1.86),
        (2.95, 2.1),
        (2.6, 2.0),
        (2.3, 1.98),
    ]
    shape("palm", palm, PAPER, asking, (0, 0, 0.05))
    outline = smooth(palm + palm[:1])
    brush("palm_line", outline, 0.07, INK, asking, (0, 0, 0.06), tip=0.8)
    brush("thumb", [(2.4, 1.92), (2.42, 2.2)], 0.09, INK, asking, (0, 0, 0.07))
    ask, ks = [], []
    for c in CHORUSES[:3]:
        a, b = f(c + 4.1), f(c + 6.5)
        ask += [a, b]
        ks += [(a, 0), (a + 11, 1.05), (a + 16, 1), (b - 14, 1), (b - 3, -0.03), (b, 0)]
    # The last time he stops in the middle, looks at the duck and lets it be.
    a, b = f(hand0), f(hand1)
    ask += [a, b]
    ks += [
        (a, 0),
        (a + 11, 0.62),
        (a + 17, 0.56),
        (b - 24, 0.56),
        (b - 3, -0.03),
        (b, 0),
    ]
    raise_arm(pivot, ASK_FOLD, ks)
    for o in asking.children:
        swap(o, ask)
    for o in resting:
        swap(o, [0, s0 - 3, s1, *ask])
    for path in ("hide_render", "hide_viewport"):
        key(closed, path, [(s0, True), (s1, False)], interp="CONSTANT")

    opening = [(s0, 0.15), (s0 + 4, 1.12), (s0 + 8, 0.95)]
    opening += [
        (q, 1.0 + 0.07 * (-1) ** i) for i, q in enumerate(range(s0 + 11, leaves, 3))
    ]
    opening += [(leaves, 1.08), (leaves + 6, 0.5), (s1 - 5, 0.3), (s1, 0.1)]
    key(mouth, "scale", [(q, (min(1, 0.7 + v / 3), v, 1)) for q, v in opening])
    for sk in jaw:
        key(
            sk,
            "value",
            [(s0 - 1, 0.0), *((q, min(1, v)) for q, v in opening), (s1 + 3, 0)],
        )

    # Verse 3: each thought makes the head bigger.
    grow, before = [(f(CHORUS), 0.0)], 0.0
    for b, v in GROWTH:
        grow += [(f(b), before), (f(b) + 8, v * 1.05), (f(b) + 16, v)]
        before = v
    bang = f(BURST)
    for i, q in enumerate(range(f(40.85), bang - 4, 3)):
        near = (q - f(40.85)) / (bang - f(40.85))
        grow.append((q, 1 + 0.07 * near + (0.01 + 0.03 * near) * (-1) ** i))
    grow += [(bang - 1, 1.2), (bang, 0.0)]
    for sk in skull:
        sk.slider_max = 2  # without this the skull stops at 1 and the topknot flies off
        key(sk, "value", grow)
    # The topknot stays in the air for a moment and then falls on the head.
    ks = [(q, (-0.7 * v, 3.95 * v, 0)) for q, v in grow[:-1]]
    ks += [
        (bang + 6, (-0.6, 5.4, 0)),
        (bang + 24, (0, -0.12, 0)),
        (bang + 29, (0, 0, 0)),
    ]
    key(top, "location", ks)

    # Lines of force around the head.
    for burst in (s0 + 1, s0 + 22, s0 + 43):
        for i in range(5):
            c = math.radians(48 + 23 * i)
            far = 2.15 if i % 2 else 1.95
            line = brush(
                "shout",
                [
                    (0.15 + 1.5 * math.cos(c), 0.8 + 1.5 * math.sin(c)),
                    (0.15 + far * math.cos(c), 0.8 + far * math.sin(c)),
                ],
                0.13,
                INK,
                head,
                (0, 0, -0.1),
            )
            draw(line, burst, burst + 5)
            key(line, '["alpha"]', [(burst + 8, 1), (burst + 15, 0)])
            show(line, burst, burst + 16)

    # The fight against sleep: every nod is deeper.
    nod = [
        (f(2.6), 0.0),
        (f(e["first_nod"]), -0.32),
        (f(e["jerk"]) - 4, -0.4),
        (f(e["jerk"]) + 2, 0.12),
        (f(e["jerk"]) + 14, 0.02),
        (f(e["asleep"]), -0.42),
        (f(5.5), -0.36),
        (f(6), -0.55),
        (wind, -0.62),
        (s0 - 1, -0.78),
        (s0 + 4, 0.42),
        *(
            (q, 0.32 + 0.035 * (-1) ** i)
            for i, q in enumerate(range(s0 + 8, leaves, 2))
        ),
        (leaves + 12, -0.05),
        (s1 - 6, -0.22),
        (f(8.6), -0.5),
        (f(9.4), -0.42),
        (f(CHORUS), -0.55),
        (f(CHORUS) + 4, 0.14),
        (f(CHORUS) + 14, 0.0),
        (f(17.5), 0.0),
        (f(18), -0.18),
        (f(18.7), 0.0),
        (f(24), 0.0),
        (f(24.7), 0.2),
        (f(25.9), -0.1),
        (f(26), -0.4),
        (f(26) + 4, 0.14),
        (f(26) + 14, 0.0),
        # "Go away!"
        *((f(b) + 4 * i, 0.16 * (-1) ** i) for b in (36.65, 37.75) for i in range(6)),
        (f(36.5), 0.0),
        (f(37.2), 0.0),
        (f(37.6), 0.0),
        (f(38.3), 0.0),
        (f(39.5), 0.07),
        (f(40.5), -0.05),
        (f(BURST) - 1, 0.08),
        (f(BURST) + 3, -0.3),
        (f(BURST) + 14, 0.14),
        (f(BURST) + 33, -0.16),
        (f(DUCK_LANDS) + 14, -0.05),
        (f(43), 0.0),
        (f(FINALE["eyes_meet"]) - 6, 0.0),
        (f(FINALE["eyes_meet"]) + 10, -0.1),
        (f(55.4), -0.1),
        (f(55.9), 0.1),
        (f(56.9), 0.1),
        (f(57.4), -0.08),
        (f(59), 0.0),
        (f(hand0 + 0.2), 0.0),
        (f(hand0 + 0.4), -0.09),
        (f(hand1), -0.09),
        (f(hand1 + 0.4), 0.0),
        (f(66.3), 0.0),
        (f(67.3), -0.45),
        (f(BARS), -0.5),
    ]
    key(head, "rotation_euler", nod, index=2)

    # Breath of the body: up on the inhale, down on the exhale.
    for i, (inhale, exhale) in enumerate(((0.985, 1.01), (1.03, 0.99))):
        ks = [
            (f(b), v)
            for b, v in breath_keys(0, BARS, inhale, exhale)
            if not HOLD[0] < b < HOLD[1]
        ]
        ks.append((f(HOLD[0]), inhale))
        # Crouch, then stretch: the whole body screams.
        ks = [k for k in ks if not wind <= k[0] < s1]
        ks += [(wind, 1.0), (s0 - 1, (1.1, 0.86)[i]), (s0 + 4, (0.93, 1.13)[i])]
        ks += [(s0 + 9, (0.97, 1.06)[i]), (leaves, (0.95, 1.09)[i])]
        ks += [(leaves + 14, (1.05, 0.93)[i])]
        # Back on the floor.
        ks = [k for k in ks if not f(41) < k[0] <= f(42)]
        ks += [(f(BURST + 0.4), 1.0), (f(BURST + 0.4) + 3, (1.1, 0.85)[i])]
        ks += [(f(42), (0.985, 1.03)[i])]
        key(g, "scale", ks, index=i)

    # The boat rocks, sinks and drifts.
    rock = [(f(4.9), 0.0)]
    rock += [
        (f(5.2 + 0.4 * i), (0.07 if i % 2 else -0.07) * min(1, 0.5 + i / 4))
        for i in range(12)
    ]
    rock += [(f(10) - 1, -0.12), (f(10), 0.0), (f(24.1), 0.0), (f(24.5), 0.12)]
    rock += [(f(24.9), -0.14), (f(25.3), 0.16), (f(25.7), -0.12), (f(26) - 1, 0.1)]
    rock += [
        (f(26), 0.0),
        (f(39), 0.0),
        (f(40), 0.05),
        (f(41), -0.05),
        (f(BURST), 0.04),
        (f(BURST) + 10, -0.08),
    ]
    rock += [(f(BURST) + 33, 0.0)]
    key(root, "rotation_euler", rock, index=2)
    drift = [
        (4.7, SEAT_X, 0),
        (5.6, SEAT_X, 0.5),
        (6.3, SEAT_X, 0.2),
        (7.5, SEAT_X + 0.4, 0.8),
        (10, SEAT_X - 1.4, 2.0),
        # the river of thoughts
        (24.1, SEAT_X, 0),
        (24.6, SEAT_X + 0.4, 0.55),
        (25.2, SEAT_X + 3, 0.8),
        (26, SEAT_X + 8.5, 1.2),
        # the balloon
        (39, SEAT_X, 0),
        (BURST, SEAT_X, 1.35),
        (BURST + 0.12, SEAT_X, 1.45),
        (BURST + 0.4, SEAT_X, 0),
    ]
    rows = [(f(b) - (b in CUTS), (x, y, 0)) for b, x, y in drift]
    key(root, "location", rows + [(f(c), (SEAT_X, 0, 0)) for c in CUTS])
    key(boat, "value", [(f(24.1), 0), (f(24.6), 1), (f(26) - 1, 1), (f(26), 0)])
    jump_at_cuts(t, root, mat.data.shape_keys)


def breath(t):
    """Loose brush strokes and mist. They leave the nose and dissolve in the air."""
    f = t.frame
    bar = 4 * t.beat
    out = [
        # points, width, start (part of a bar), alpha
        (
            [
                (0.12, -0.05),
                (0.9, -0.3),
                (2.1, -0.22),
                (3.3, 0.2),
                (4.6, 0.12),
                (5.7, -0.12),
            ]
            + [(6.5, 0.12), (6.7, 0.62), (6.3, 0.86), (6.0, 0.6), (6.2, 0.36)],
            0.26,
            0.0,
            0.95,
        ),
        (
            [
                (0.15, 0.0),
                (1.0, -0.1),
                (2.2, 0.25),
                (3.3, 0.62),
                (4.1, 0.55),
                (4.6, 0.9),
            ]
            + [(4.25, 1.2), (3.95, 0.98), (4.15, 0.8)],
            0.15,
            0.1,
            0.7,
        ),
        (
            [(0.15, -0.12), (0.9, -0.5), (2.0, -0.62), (3.1, -0.4), (4.2, -0.5)]
            + [(4.75, -0.85), (4.4, -1.12), (4.1, -0.9), (4.3, -0.72)],
            0.17,
            0.16,
            0.75,
        ),
        ([(0.6, -0.2), (1.8, 0.05), (3.0, -0.12), (4.4, -0.2)], 0.09, 0.24, 0.5),
    ]
    back = [
        ([(3.4, 0.75), (2.3, 0.62), (1.1, 0.2), (0.12, -0.02)], 0.1, 0.12, 0.45),
        ([(3.9, -0.1), (2.6, -0.02), (1.2, -0.12), (0.12, -0.05)], 0.13, 0.05, 0.55),
        ([(3.2, -0.9), (2.1, -0.75), (1.0, -0.38), (0.12, -0.1)], 0.1, 0.2, 0.45),
    ]
    # The nose, but not a child of the head: air does not turn with the face.
    g = empty("BREATH", None, (SEAT_X + 1.5, 3.54, 1.5))
    key(g, "scale", [(f(b), (z, z, 1)) for b, z in EXHALES], interp="CONSTANT")
    stop, release = (f(b) for b in HOLD)
    key(g, "scale", [(f(50), (1, 1, 1))], interp="CONSTANT")
    for strokes, bar0, room in ((out, 0.0, 0.8), (back, 1.0, 0.72)):
        for i, (pts, width, delay, alpha) in enumerate(strokes):
            o = brush(
                "breath_stroke",
                smooth(pts, step=16),
                width,
                INK,
                g,
                (0, 0, 0.1 * i),
                0.35,
                soft=False,
                tip=0.55,
                kind="wind",
            )
            o["alpha"] = alpha
            head, tail = [], []
            for start, _ in EXHALES:
                if f(start) == release and strokes is out:
                    continue  # the breath that waited in the air leaves first
                a = f(start) + round((bar0 + delay) * bar)
                b = a + round(room * bar)
                head += [(a, 0.0), (b, 1.75)]
                tail += [(a, -0.75), (b, 1.0)]
                show(o, max(a, 2), min(b, t.end + 1))
            if strokes is out:
                a, b = f(50) + round(delay * bar), release + round(0.9 * bar)
                part = (stop - a) / (room * bar)
                head += [
                    (a, 0.0),
                    (stop, 1.75 * part),
                    (release, 1.75 * part),
                    (b, 1.75),
                ]
                now = -0.75 + 1.75 * part
                tail += [(a, -0.75), (stop, now), (release, now), (b, 1.0)]
                show(o, a, b)
            key(o, '["reveal"]', head, interp="LINEAR")
            key(o, '["tail"]', tail, interp="LINEAR")
    for i in range(6):
        puff = shape("mist", oval(1, 1, 24), GREY, g, (0, 0, -0.3 - 0.05 * i))
        puff.data.materials[0] = material(GREY, "mist")
        x, y, big = 1.6 + 0.85 * i, 0.55 * math.sin(2.1 * i), 1.0 + 0.16 * i
        for start, _ in EXHALES:
            a = max(2, f(start) + round((0.03 + 0.09 * i) * bar))
            b = a + round(bar * 1.15)
            key(puff, "location", [(a, 0.3), (b, x)], index=0, interp="SINE")
            key(puff, "location", [(a, -0.05), (b, y)], index=1, interp="SINE")
            key(puff, "scale", [(a, (0.12, 0.1, 1)), (b, (big * 1.25, big * 0.8, 1))])
            key(puff, '["alpha"]', [(a, 0), (a + 14, 0.6), (b, 0)])
            show(puff, a, min(b, t.end + 1))
        for fc in fcurves(puff):
            for k in fc.keyframe_points:
                k.easing = "EASE_OUT"


def sea(t):
    f, e = t.frame, EVENTS
    end = f(CHORUS)
    level = [
        (f(e["water"]), -3.5),
        (f(e["afloat"]), 0.25),
        (f(5.9), 0.35),
        (f(e["under_water"]), 6.0),
        (f(7.2), SURFACE - 2),
        (f(8.6), SURFACE),
    ]
    n = 240
    xs = [-36 + 72 * i / n for i in range(n + 1)]
    for name, z, alpha, amp, wl, speed, dy in (
        ("sea_back", -16, 0.93, 0.3, 6.0, 0.05, 0.35),
        ("sea_front", 3, 0.2, 0.24, 4.5, -0.065, 0.0),
    ):
        body = shape(
            name,
            [(x, 0) for x in xs] + [(36, -40), (-36, -40)],
            SEA,
            None,
            (0, 0, z),
            alpha,
            soft=False,
        )
        crest = brush(
            f"{name}_crest",
            [(x, 0) for x in xs],
            0.2,
            INK if z > 0 else DEEP,
            None,
            (0, 0, z + 0.2),
            0.5,
            soft=False,
            tip=0.9,
        )
        for o in (body, crest):
            travelling_wave(o, lambda _, y, a=amp: a if y > -10 else 0, wl, speed)
            key(o, "location", [(q, y + dy) for q, y in level], index=1)
            river = [(22.6, -3.5), (24.2, 0.2), (25, 0.9), (26, 1.3)]
            key(o, "location", [(f(b), y + dy) for b, y in river], index=1)
            show(o, f(e["water"]) - 1, end)
            show(o, f(22.6), f(26))
            # First only a line of ink runs along the floor. The water comes later.
            if o is crest:
                key(o, '["reveal"]', [(f(21), 1.01), (f(22.6), 0.2), (f(24), 1.02)])
            else:
                ks = [(f(21), alpha), (f(22.6), 0), (f(23.8), 0), (f(24.5), alpha)]
                key(o, '["alpha"]', ks)


def bubble(name, r, loc, parent=None, label=None):
    g = empty(name, parent, loc)
    shape(f"{name}_fill", oval(r, r, 40), "#DDE6E2", g, (0, 0, 0), 0.55)
    brush(
        f"{name}_line",
        oval(r, r, 40, 80, 432),
        0.07 + r * 0.05,
        INK,
        g,
        (0, 0, 0.05),
        0.3,
        tip=0.5,
    )
    brush(
        f"{name}_shine",
        oval(r * 0.68, r * 0.68, 10, 155, 110),
        0.06 + r * 0.03,
        "#FAF5E8",
        g,
        (0, 0, 0.06),
    )
    if label:
        text(f"{name}_text", label, r * 0.95, INK, g, (0, 0, 0.1))
    return g


def scream(t):
    """One big NO. The mouth blows it up like a balloon, and it floats away in silence."""
    f, e = t.frame, EVENTS
    s0, s1 = (f(b) for b in e["scream"])
    leaves, pops = f(e["no_leaves"]), f(e["no_pops"])
    scene, head = bpy.context.scene, bpy.data.objects["HEAD"]

    def lips(frame):
        """Where the open mouth is. The balloon follows it."""
        scene.frame_set(frame)
        x, y, _ = head.matrix_world @ Vector((1.1, 0.12, 0))
        return x, y

    r = 1.7
    no = bubble("NO", r, (0, 0, 9), None, "NIE!")
    # Each push of air makes it bigger. Between the pushes it shrinks a little.
    pushes = 5
    for q in range(s0 + 2, leaves + 1, 2):
        u = (q - s0 - 2) / (leaves - s0 - 2)
        step = u * pushes
        push = min(1, (step % 1) * 2.2) - 0.18 * max(0, (step % 1) - 0.45)
        v = 0.05 + 0.95 * min(1, (int(step) + push) / pushes)
        shake = 0.03 * math.sin(q * 1.3)
        x, y = lips(q)
        key(no, "scale", [(q, (v * (1 + shake), v * (1 - shake), 1))])
        x, y = x + r * v * 0.97, y + 0.22 * r * v
        key(no, "location", [(q, x)], index=0)
        key(no, "location", [(q, y)], index=1)
    key(no, "scale", [(leaves + 3, (1.16, 0.88, 1))])  # it tears off
    life = pops - leaves
    for i in range(1, 7):
        q = leaves + life * i // 6
        wobble = 0.09 * (-1) ** i * (1 - i / 8)
        key(no, "scale", [(q, (1 + wobble, 1 - wobble, 1))])
        key(no, "location", [(q, x + 0.5 * i + 0.2 * (-1) ** i)], index=0)
        key(no, "location", [(q, y + (SURFACE - 1.2 - y) * (i / 6) ** 1.2)], index=1)
    show(no, s0 + 2, pops)
    splash(t, pops, x + 3.0, SURFACE, 14, 1.4)

    # The last word, after the mouth is closed.
    a = f(e["last_no"])
    end = f(CHORUS)
    lips_at = lips(a)
    late = bubble("LAST_NO", 0.75, (0, 0, 8), None, "nie")
    key(late, "location", [(a, lips_at[0]), (end, lips_at[0] + 1.4)], index=0)
    key(late, "location", [(a, lips_at[1]), (end, 10.5)], index=1)
    pop(late, a, 1.0, end)

    # Small bubbles: a jet first, then they slow down and rise.
    for i in range(46):
        r = rng.uniform(0.05, 0.24)
        start = round(s0 + 2 + (s1 - s0 - 8) * rng.random())
        g = bubble(f"bubble_{i}", r, (0, 0, 4 + i * 0.1))
        lips_at = lips(start)
        jet = rng.uniform(0.8, 4.2)
        aim = rng.uniform(-0.55, 0.75)
        slow = start + rng.randint(9, 15)
        stop = min(slow + round(t.beat * rng.uniform(3, 6)), end)
        jet_y = lips_at[1] + aim * jet * 0.6
        key(g, "location", [(start, lips_at[0]), (slow, lips_at[0] + jet)], index=0)
        key(g, "location", [(stop, lips_at[0] + jet + rng.uniform(-0.5, 0.8))], index=0)
        key(g, "location", [(start, lips_at[1]), (slow, jet_y)], index=1)
        key(g, "location", [(stop, jet_y + rng.uniform(4, 7.5))], index=1)
        pop(g, start, 1.0, stop)


def fish(name, parent=None, loc=(0, 0, 0)):
    """Faces left. Returns the root."""
    g = empty(name, parent, loc)
    shape(
        f"{name}_body",
        [(-1.0, 0), (-0.6, 0.38), (0.1, 0.45), (0.9, 0.12), (0.9, -0.1), (0, -0.42)]
        + [(-0.65, -0.34)],
        INK,
        g,
    )
    shape(
        f"{name}_tail",
        [(0.8, 0), (1.45, 0.45), (1.3, 0), (1.45, -0.42)],
        INK,
        g,
        (0, 0, -0.02),
    )
    shape(f"{name}_white", oval(0.19, 0.19, 24), "#FAF5E8", g, (-0.5, 0.1, 0.05))
    shape(f"{name}_pupil", oval(0.09, 0.09, 16), INK, g, (-0.56, 0.12, 0.08))
    brush(
        f"{name}_gill",
        [(-0.12, 0.28), (0, 0), (-0.12, -0.26)],
        0.06,
        GREY,
        g,
        (0, 0, 0.05),
    )
    return g


def whale(t):
    """It is asleep too."""
    f = t.frame
    a, b = (f(x) for x in EVENTS["whale"])
    g = empty("WHALE", None, (0, 0, -12))
    shape(
        "whale_body",
        [
            (-6.2, 0.2),
            (-5.6, 1.7),
            (-3.2, 2.6),
            (0, 2.5),
            (3.2, 1.5),
            (6.0, 0.6),
            (7.6, 0.9),
            (7.4, 0.2),
            (5.4, -0.4),
            (2.4, -1.4),
            (-1.6, -2.1),
            (-4.8, -1.7),
        ],
        "#2C3E4A",
        g,
    )
    tail = shape(
        "whale_tail",
        [(0, -0.3), (0.9, 0.5), (2.4, 1.7), (2.0, 0.4), (2.7, -0.9), (1.0, -0.5)],
        "#2C3E4A",
        g,
        (7.0, 0.55, -0.1),
    )
    key(
        tail,
        "rotation_euler",
        [(a + i * 30, 0.22 * (-1) ** i) for i in range((b - a) // 30 + 2)],
        index=2,
    )
    shape(
        "whale_belly",
        [(-6.0, -0.2), (-3.4, -0.5), (-0.4, -1.1), (1.6, -1.35), (-1.6, -2.0)]
        + [(-4.7, -1.65)],
        "#A9BABA",
        g,
        (0, 0, 0.1),
    )
    for i in range(4):
        brush(
            "whale_groove",
            [(-5.3 + i * 0.4, -0.65 - i * 0.24), (-3, -0.95 - i * 0.22)]
            + [(-0.8 - i * 0.3, -1.4 - i * 0.1)],
            0.08,
            DEEP,
            g,
            (0, 0, 0.2),
            0.4,
        )
    brush(
        "whale_eye",
        [(-4.3, 0.5), (-3.9, 0.28), (-3.45, 0.45)],
        0.14,
        PAPER,
        g,
        (0, 0, 0.2),
        tip=0.6,
    )
    shape(
        "whale_fin",
        [(-2.2, -0.9), (-1.2, -0.7), (0.2, -2.6), (-0.5, -2.7), (-1.6, -1.9)],
        "#22323D",
        g,
        (0, 0, 0.3),
    )
    key(g, "location", [(a, 25), (b, 6.5)], index=0, interp="LINEAR")
    key(g, "location", [(a, 5.0), ((a + b) // 2, 6.2), (b, 5.6)], index=1)
    show(g, a, b)
    small = fish("DREAM_FISH", None, (0, 0, -8))
    small.scale = (0.8, 0.8, 1)
    key(small, "location", [(f(8.2), -19), (b, -7.5)], index=0, interp="LINEAR")
    key(small, "location", [(f(8.2), 6), (f(9), 5.2), (b, 5.9)], index=1)
    small.scale.x = -0.8
    show(small, f(8.2), b)


def splash(t, frame, x, y, count, power):
    for i in range(count):
        o = shape(
            "drop",
            oval(rng.uniform(0.04, 0.1), rng.uniform(0.07, 0.15), 10),
            DEEP,
            None,
            (0, 0, 5),
        )
        life = rng.randint(12, 20)
        dx = rng.uniform(-1.6, 1.6) * power
        top = y + rng.uniform(0.6, 1.8) * power
        key(o, "location", [(frame, x), (frame + life, x + dx)], 0, "LINEAR")
        key(
            o,
            "location",
            [(frame, y), (frame + life * 2 // 5, top), (frame + life, y - 0.2)],
            index=1,
        )
        show(o, frame, frame + life)


def puddle(t):
    """The trace of the dream, and who lives in it."""
    f, e = t.frame, EVENTS
    g = empty("PUDDLE", None, (*PUDDLE, -3))
    shape("water", oval(1.7, 0.27, 40, wobble=0.05), "#8FA9AD", g, (0, 0, 0), 0.95)
    brush(
        "water_line",
        oval(1.72, 0.28, 48, 200, 540, 0.05),
        0.08,
        INK,
        g,
        (0, 0, 0.1),
        0.6,
    )
    for hit in (f(e["splash"]), f(e["fish_up"])):
        ring = brush("ripple", oval(1.1, 0.16, 40, 0, 359), 0.06, INK, g, (0, 0, 0.2))
        key(ring, "scale", [(hit, (0.2, 0.2, 1)), (hit + 26, (1.35, 1.35, 1))])
        key(ring, '["alpha"]', [(hit, 1), (hit + 26, 0)])
        show(ring, hit, hit + 27)
    show_from = f(CHORUS)
    for o in [g, *g.children_recursive]:
        if not o.name.startswith("ripple"):
            show(o, show_from, f(18.8))
    key(g, "scale", [(f(17.8), (1, 1, 1)), (f(18.8), (0.02, 0.02, 1))])

    # Water that came back with the dreamer.
    splash(t, show_from, SEAT_X + 0.5, 3.5, 22, 1.3)
    splash(t, show_from, *PUDDLE, 10, 0.7)

    x, y = PUDDLE
    who = fish("FISH", None, (x, -1.6, 1))
    who.rotation_euler.z = math.radians(-58)
    for o in who.children_recursive:
        o["clip"] = y
    up = f(e["fish_up"])
    collar = brush(
        "collar", oval(0.72, 0.13, 24, 170, 370), 0.09, INK, None, (x, y + 0.02, 2)
    )
    show(collar, up + 4, f(17.7))
    key(
        who,
        "location",
        [(up, -1.6), (up + 9, 0.52), (up + 15, 0.36), (f(17.0), 0.44)]
        + [(f(17.5), 0.36), (f(17.75), -1.6)],
        index=1,
    )
    show(who, up)


def figure():
    """The simple sitter for the crowd. Returns (root, head)."""
    root = empty("double")
    cushion = link(bpy.data.objects["cushion"], root, (0, 0, -0.1), GREY)
    cushion.name = "double_cushion"
    link(bpy.data.objects["robe"], root, (0, 0.6, 0))
    for name in ("sleeve", "fold", "hand"):
        o = link(bpy.data.objects[name], root)
        o.location.y += 0.6
        o.hide_render = o.hide_viewport = False
    head = empty("double_head", root, (0.05, 2.9, 0.3))
    pts = [(0.0, 0.05), (-0.55, 0.35), (-0.72, 0.95), (-0.45, 1.55), (0.2, 1.8)]
    pts += [(0.8, 1.55), (1.02, 1.1), (1.06, 0.92), (1.34, 0.72), (1.1, 0.58)]
    pts += [(1.02, 0.3), (0.65, 0.02)]
    shape("double_face", pts, PAPER, head)
    brush("double_line", smooth(pts + pts[:1]), 0.11, INK, head, (0, 0, 0.05), tip=0.8)
    for name in ("topknot", "hair", "ear", "brow", "eye_closed", "lips"):
        o = link(bpy.data.objects[name], head)
        o.hide_render = o.hide_viewport = False
    return root, head


def talking(name, model, nod, mouth):
    """A linked copy of the model that never stops talking."""
    copies = {model: link(model)}
    for o in model.children_recursive:
        copies[o] = link(o, copies.get(o.parent))
    head = next(c for o, c in copies.items() if o.name.startswith("double_head"))
    lips = next(c for o, c in copies.items() if o.name.startswith("lips"))
    chat = link(bpy.data.objects["chat"], head)
    chat.hide_render = chat.hide_viewport = False
    bpy.data.objects.remove(lips)
    key(head, "rotation_euler", nod, index=2)
    cycles(head, "rotation_euler")
    key(chat, "scale", [(1 + 4 * i, (1, v, 1)) for i, v in enumerate(mouth)])
    cycles(chat, "scale")
    return to_collection(name, [copies[model]])


def side_of(flip):
    return -1 if flip else 1


def crowd(t):
    """Verse 2: he talks to himself. All of them are instances of three collections."""
    f = t.frame
    model, _ = figure()
    a = talking(
        "TALK_A",
        model,
        [(1, 0.05), (9, -0.1), (17, 0.08), (31, -0.04), (41, 0.05)],
        (0.2, 1.1, 0.5, 1.3, 0.2, 0.9, 0.4, 1.2, 0.2),
    )
    b = talking(
        "TALK_B",
        model,
        [(1, -0.06), (13, 0.1), (21, -0.02), (35, 0.12), (49, -0.06)],
        (1.0, 0.3, 1.2, 0.2, 0.2, 1.3, 0.6, 1.0),
    )
    far = talking(
        "TALK_FAR",
        model,
        [(1, 0.08), (15, -0.08), (27, 0.03), (39, -0.1), (53, 0.08)],
        (0.3, 1.2, 0.3, 0.9, 0.2, 0.2, 1.1, 0.7),
    )
    for o in far.objects:
        if o.type == "MESH" and not o.name.startswith(("double_face", "hand")):
            light = o.name.startswith(("double_cushion", "sleeve", "fold"))
            tint(o, "#C9C3B5" if light else "#9B978D")
    calm = to_collection("CALM", [model])
    # In the crowd the circle steps back.
    ks = [(f(20.4), 1), (f(21.6), 0.3), (f(26) - 1, 0.3), (f(26), 1)]
    key(bpy.data.objects["enso"], '["alpha"]', ks)
    # (x, y, size, looks left, bar)
    places = [
        (2.7, 0.0, 1.0, True, 19.3),
        (5.6, 0.2, 0.92, True, 20.6),
        (-6.0, 0.3, 0.92, False, 21.0),
        (0.3, 1.2, 0.78, False, 21.4),
        (4.2, 1.4, 0.74, True, 21.7),
        (8.2, 1.2, 0.8, True, 21.9),
        (-4.6, 1.9, 0.66, False, 22.1),
        (2.2, 2.7, 0.56, True, 22.3),
        (6.4, 2.6, 0.58, True, 22.5),
        (-7.6, 2.4, 0.6, False, 22.6),
    ]
    out = []
    for i, (x, y, size, flip, bar) in enumerate(places):
        g = instance(
            f"DOUBLE_{i}",
            far if i > 2 else (b if i % 2 else a),
            (x, y, -1 - i),
            size,
            flip,
        )
        sx = -size if flip else size
        q = f(bar)
        key(g, "scale", [(q, (sx, 0.02, 1)), (q + 6, (sx * 0.92, size * 1.12, 1))])
        key(g, "scale", [(q + 11, (sx, size, 1))])
        if i < 3:
            # In front: one resists, one tips over slowly, one falls after a hit.
            go, lean, spin = (
                (24.75, 0.3, -1.0),
                (24.15, -0.12, 1.5),
                (24.5, 0.2, -0.7),
            )[i]
            go = f(go)
        else:
            go, lean = f(24.1 + 0.05 * i), 0
            spin = rng.choice((-1, 1)) * rng.uniform(0.4, 1.0)
        early = min(go - 4, f(24.1))
        ks = [(early, x), (go, x - 4 * lean * side_of(flip)), (f(26), x + 13)]
        key(g, "location", ks, index=0, interp="SINE")
        key(g, "location", [(early, y), (go, y + 0.15)], index=1)
        key(g, "location", [(f(25.2), y + 0.9), (f(26), y - 0.4)], index=1)
        for fc in fcurves(g):
            for k in fc.keyframe_points:
                k.easing = "EASE_IN"
        ks = [(early, 0), (go, lean), (go + 14, lean * 0.4), (f(26), spin)]
        key(g, "rotation_euler", ks, index=2)
        show(g, q, f(26))
        out.append((x, y, size, flip, bar))

    # One of them is still here in the chorus.
    left = instance("LEFT_OVER", calm, (2.7, 0, -1), 0.75, True)
    hit = f(26 + 5.65)
    ks = [
        (f(26), (-0.75, 0.75, 1)),
        (hit, (-0.75, 0.75, 1)),
        (hit + 3, (-0.86, 0.6, 1)),
    ]
    ks += [(hit + 8, (-0.72, 0.79, 1)), (hit + 13, (-0.75, 0.75, 1))]
    ks += [(f(33.55), (-0.75, 0.75, 1)), (f(33.8), (-0.9, 0.02, 1))]
    key(left, "scale", ks)
    sway = [(f(26 + i), -0.06 if i % 2 else 0.0) for i in range(9)]
    key(left, "rotation_euler", sway, index=2)
    show(left, f(26), f(33.8))
    # This one waits for the answer too.
    pivot, arm = shoulder("LEFT_ARM", left, (0.05, 2.2), 0.45)
    for name in ("arm_ask", "palm", "palm_line", "thumb"):
        o = link(bpy.data.objects[name], arm)
        o.location.y += 0.6
    on = f(30.6)
    ks = [
        (on, 0),
        (on + 12, 1.08),
        (on + 17, 1),
        (hit, 1),
        (hit + 6, 0.7),
        (hit + 20, 0),
    ]
    raise_arm(pivot, ASK_FOLD, ks)
    show(arm, on, hit + 20)
    return out


def river(t, doubles):
    """The words have no meaning, so they are only scribbles."""
    f = t.frame
    models = []
    for i in range(5):
        a, b = 1.1 + 0.23 * i, 0.4 * i
        n = 16 + 3 * i
        pts = [
            (
                0.085 * k + 0.09 * math.sin(a * k * 1.7 + b),
                (0.2 if k % (4 + i % 3) else 0.34) * math.sin(a * k + b),
            )
            for k in range(n)
        ]
        middle = pts[-1][0] / 2
        pts = [(x - middle, y) for x, y in pts]
        o = brush(f"scribble_{i}", pts, 0.085, INK, None, (0, 0, 3.6), 0.3, tip=0.6)
        o.hide_render = o.hide_viewport = True
        models.append(o)

    def scribble(i):
        o = link(models[i % 5], None, (0, 0, 3.6 + 0.02 * i))
        o.hide_render = o.hide_viewport = False
        return o

    count = 0
    speakers = [(SEAT_X, 0, 1, False, 20.0), *doubles]
    for x, y, size, flip, bar in speakers[:4]:
        side = side_of(flip)
        mx, my = x + side * 1.5 * size, y + 3.3 * size
        first = f(bar) + 12
        for a in range(first, f(23.7), round(t.beat * 1.8)):
            o = scribble(count)
            o.location.z = -0.7  # behind his face
            count += 1
            far = mx + side * rng.uniform(0.3, 1.3)
            fall = a + round(t.beat * rng.uniform(2.6, 3.6))
            sea_x = far + side * rng.uniform(0, 0.8)
            end = f(rng.uniform(25.3, 26))
            path = [(a, mx), (a + 14, far), (fall, sea_x)]
            key(
                o,
                "location",
                path + [(max(fall + 1, f(24.2)), sea_x), (end, 15)],
                index=0,
            )
            wet = -0.25 + rng.uniform(-0.3, 0.3)
            path = [(a, my), (a + 14, my + rng.uniform(0.2, 0.9)), (fall, wet)]
            path += [(max(fall + 1, f(24.2)), wet + 0.3), (end, wet + 1.4)]
            key(o, "location", path, index=1)
            key(
                o, "rotation_euler", [(a, 0.3), (fall, rng.uniform(-0.4, 0.4))], index=2
            )
            z = 0.75 * size + 0.2
            key(o, "scale", [(a, (0.05, 0.05, 1)), (a + 8, (z, z, 1))])
            show(o, a, end)
    for _ in range(30):
        o = scribble(count)
        count += 1
        a = f(rng.uniform(23.8, 25.5))
        b = a + round(t.beat * rng.uniform(2.6, 4))
        y = rng.uniform(-3.5, 0.7)
        z = rng.uniform(0.9, 1.9)
        o.scale = (z, z, 1)
        key(o, "location", [(a, -11.5), (b, 17)], index=0, interp="LINEAR")
        ks = [(a + (b - a) * k // 6, y + 0.25 * (-1) ** k + 0.1 * k) for k in range(7)]
        key(o, "location", ks, index=1)
        key(
            o,
            "rotation_euler",
            [(q, 0.2 * (-1) ** k) for k, (q, _) in enumerate(ks)],
            2,
        )
        show(o, a, min(b, f(26)))


def duck_model():
    g = empty("duck")
    body = [(-0.9, 0.35), (-1.2, 0.85), (-0.6, 0.72), (0.0, 0.8), (0.4, 1.0)]
    body += [(0.78, 0.65), (0.72, 0.2), (0.2, 0.0), (-0.5, 0.02)]
    shape("duck_body", body, PAPER, g)
    brush("duck_line", smooth(body + body[:1]), 0.1, INK, g, (0, 0, 0.05), 0.2, tip=0.8)
    head = oval(0.42, 0.4, 24)
    shape("duck_head", head, PAPER, g, (0.5, 1.25, 0.1))
    ring = oval(0.42, 0.4, 32, -140, 215)
    brush("duck_head_line", ring, 0.09, INK, g, (0.5, 1.25, 0.15), tip=0.8)
    beak = [(0.84, 1.36), (1.1, 1.27), (1.35, 1.2), (1.1, 1.1), (0.85, 1.08)]
    shape("duck_beak", beak, INK, g, (0, 0, 0.2))
    wing = [(-0.55, 0.5), (-0.15, 0.25), (0.3, 0.32), (0.32, 0.58)]
    brush("duck_wing", wing, 0.08, INK, g, (0, 0, 0.1), 0.3)
    brush(
        "duck_eye",
        [(0.5, 1.34), (0.61, 1.26), (0.74, 1.33)],
        0.07,
        INK,
        g,
        (0, 0, 0.2),
        tip=0.7,
    )
    return g


def doodle(name):
    """Small ink drawing, about one unit wide."""
    g = empty(name)
    if name == "kettle":
        body = [(-0.42, -0.4), (-0.5, -0.05), (-0.25, 0.25), (0.25, 0.25), (0.5, -0.05)]
        shape("kettle_body", [*body, (0.42, -0.4)], INK, g)
        brush(
            "kettle_handle", oval(0.36, 0.4, 14, 160, 20), 0.09, INK, g, (0, 0.15, 0.02)
        )
        brush("kettle_spout", [(0.4, -0.1), (0.65, 0.05), (0.72, 0.28)], 0.14, INK, g)
        for x in (0.7, 0.85):
            steam = [(x, 0.36), (x + 0.08, 0.5), (x - 0.02, 0.62), (x + 0.07, 0.78)]
            brush("kettle_steam", steam, 0.05, GREY, g)
    elif name == "iron":
        sole = [(-0.55, -0.3), (0.65, -0.3), (0.45, 0.02), (0.05, 0.16), (-0.5, 0.16)]
        shape("iron_body", sole, INK, g, soft=False)
        grip = [(-0.45, 0.14), (-0.42, 0.42), (0.05, 0.46), (0.25, 0.12)]
        brush("iron_grip", grip, 0.11, INK, g)
        cord = [(-0.45, 0.4), (-0.75, 0.5), (-0.7, 0.75), (-0.95, 0.8)]
        brush("iron_cord", cord, 0.05, INK, g)
        for x in (-0.4, -0.05, 0.3):
            brush("iron_heat", [(x, -0.4), (x + 0.06, -0.5), (x, -0.62)], 0.05, INK, g)
    elif name == "bill":
        edge = [(-0.3, 0.55), (0.3, 0.55), (0.3, -0.55), (0.2, -0.45), (0.1, -0.55)]
        edge += [(0, -0.45), (-0.1, -0.55), (-0.2, -0.45), (-0.3, -0.55)]
        shape("bill_paper", edge, "#FAF5E8", g, soft=False)
        outline = [*edge, edge[0]]
        brush("bill_edge", outline, 0.05, INK, g, (0, 0, 0.02), soft=False, tip=0.8)
        for i in range(5):
            y, x = 0.4 - 0.16 * i, 0.2 if i % 2 else 0.12
            brush("bill_row", [(-0.2, y), (x, y)], 0.05, INK, g, (0, 0, 0.03), tip=0.8)
    elif name == "planet":
        shape("planet_ball", oval(0.38, 0.38, 28), INK, g)
        ring = [(x, y + 0.25 * x) for x, y in oval(0.72, 0.16, 32, 150, 390)]
        brush("planet_ring", ring, 0.07, GREY, g, (0, 0, 0.03), tip=0.7)
        for x, y in ((-0.6, 0.45), (0.6, -0.4), (0.4, 0.6)):
            shape("planet_star", oval(0.05, 0.05, 8), INK, g, (x, y, 0))
    elif name == "dino":
        pts = [(-0.95, -0.1), (-0.4, 0.05), (0.0, 0.3), (0.12, 0.6), (0.35, 0.72)]
        pts += [(0.72, 0.62), (0.7, 0.45), (0.38, 0.4), (0.36, 0.1), (0.25, -0.2)]
        pts += [(0.32, -0.6), (0.08, -0.6), (0.02, -0.3), (-0.12, -0.6), (-0.34, -0.6)]
        shape("dino_body", [*pts, (-0.3, -0.22)], INK, g)
        shape("dino_eye", oval(0.045, 0.045, 10), PAPER, g, (0.38, 0.6, 0.02))
        brush("dino_arm", [(0.34, 0.18), (0.5, 0.12), (0.52, 0.02)], 0.06, INK, g)
    else:
        duck = duck_model()
        duck.parent, duck.location = g, (-0.05, -0.75, 0)
    return g


def thoughts(t):
    """The duck is the first thought and the most stubborn one. The others fly around it."""
    f = t.frame
    head = bpy.data.objects["HEAD"]

    def fly(name, collection, visits, path):
        g = instance(name, collection, (0, 0, 0.2), 1, False, head)
        for a, b in visits:
            for q in range(f(a), f(b) + 1, 3):
                bar = (q - 1) / (4 * t.beat)
                x, y, z, size, turn = path(bar)
                grow = min(1, (q - f(a)) / 6)
                if b not in (40, BURST):
                    grow = min(grow, (f(b) - q) / 5)
                size = max(0.01, size * grow * (1.15 - 0.15 * min(1, (q - f(a)) / 12)))
                key(g, "location", [(q, (x, y, z))])
                key(g, "scale", [(q, (size, size, 1))])
                key(g, "rotation_euler", [(q, turn)], index=2)
            show(g, f(a), f(b))
        return g

    def middle(bar):
        v = skull_size(bar)
        return -0.4 * v, 1.15 + 2.3 * v, v

    def duck_path(bar):
        x, y, v = middle(bar)
        if bar < 37.2:
            return x, y - 0.1, 0.5, 0.36, 0.1 * math.sin(9 * bar)
        if bar < 38.3:
            return x - 0.35, y + 0.15, 0.5, 0.6, 0.1 * math.sin(8 * bar)
        a = 1.5 * (bar - 38.4)
        size = 0.85 + 0.3 * max(0, min(1, (bar - 40.75) * 4))
        return (
            x + 0.3 * math.cos(a),
            y + 0.22 * math.sin(a),
            0.5,
            size,
            0.12 * math.sin(3 * bar),
        )

    ducks = to_collection("THOUGHT_DUCK", [doodle("duck")])
    fly("THOUGHT_duck", ducks, THOUGHTS["duck"], duck_path)

    for i, (name, bar) in enumerate(
        ((n, b) for n, b in THOUGHTS.items() if n != "duck")
    ):
        c = to_collection(name.upper(), [doodle(name)])

        def path(bar, i=i, shift=0.0, far=1.0):
            x, y, v = middle(bar)
            a = (
                2 * math.pi * i / 5
                + shift
                + 0.8 * (bar - 38)
                + 0.25 * math.sin(2.1 * bar + i)
            )
            d = (1.72, 1.6, 1.8, 1.65, 1.75)[i] * v * far
            turn = (0.25, 0.5, 0.15, 0.7, 0.2)[i] * math.sin((2.5 + 0.6 * i) * bar)
            return (
                x + d * math.cos(a),
                y + 1.02 * d * math.sin(a),
                0.3 + 0.03 * i,
                0.72,
                turn,
            )

        # "About nothing": for one bar only the duck is there. "And about everything".
        fly(f"THOUGHT_{name}", c, [(bar, 40), (40.75, BURST)], path)
        if i % 2 == 0:
            fly(
                f"THOUGHT_{name}_2",
                c,
                [(40.9 + 0.05 * i, BURST)],
                lambda b, p=path: p(b, shift=0.63, far=1.0),
            )


def the_duck(t):
    """The only thought that stays. It meditates too."""
    f = t.frame
    c = to_collection("DUCK", [duck_model()])
    root = empty("DUCK_ROOM", None, (3.1, 0, -1))
    cushion = link(bpy.data.objects["cushion"], root, (0, 0, -0.1), GREY)
    cushion.scale = (0.72, 0.72, 1)
    show(cushion, f(BURST), t.end + 1)
    g = instance("DUCK_SITS", c, (0, 0.42, 0), 1.15, True, root)
    show(g, f(BURST), t.end + 1)

    # Out of the head: up, over, down. The cushion is there a moment earlier.
    bang, land = f(BURST), f(DUCK_LANDS)
    from_x, from_y = SEAT_X - 0.6 - 3.1, 8.0
    for o, end, rest_y, turns, middle in (
        (cushion, land - 5, 0, 1.0, 0.35),
        (g, land, 0.42, 1.0, 0.85),
    ):
        for q in [*range(bang, end, 2), end]:
            u = (q - bang) / (end - bang)
            x = from_x * (1 - u)
            y = (
                from_y
                + 1.0
                + (rest_y + middle - from_y - 1.0) * u * u
                + 3.6 * u * (1 - u)
            )
            angle = -2 * math.pi * turns * (1 - u)
            # The keys are for the base, but it turns around its middle.
            x, y = x + middle * math.sin(angle), y - middle * math.cos(angle)
            z = o.location.z
            key(o, "location", [(q, (x, y, z))])
            key(o, "rotation_euler", [(q, angle)], index=2)
    ks = [(land + 9, 0.42), (land + 14, 0.75), (land + 19, 0.42)]
    key(g, "location", [(land + 5, 0.42), *ks], index=1)
    # It shakes itself: what was that?
    ks = [(land + 24 + 3 * i, 0.13 * (-1) ** i) for i in range(6)]
    key(g, "rotation_euler", [(land + 21, 0), *ks, (land + 44, 0)], index=2)
    key(cushion, "scale", [(land, (0.72, 0.72, 1)), (land + 3, (0.84, 0.5, 1))])
    key(cushion, "scale", [(land + 9, (0.72, 0.72, 1))])

    # Chorus 3: it has seen how this works. It goes under the drop and opens the beak.
    hit = f(42 + 5.65)
    hop = f(46.7)
    ks = [(hop, 3.1), (hop + 9, 2.85), (hop + 13, 2.85), (hop + 22, 2.6)]
    key(root, "location", [*ks, (f(49.2), 2.6), (f(49.6), 3.1)], index=0)
    ks = [(hop, 0), (hop + 5, 0.16), (hop + 9, 0), (hop + 13, 0), (hop + 18, 0.16)]
    key(root, "location", [*ks, (hop + 22, 0)], index=1)
    ks = [(hop + 24, 0), (hop + 36, -0.38), (hit + 8, -0.38), (hit + 20, 0)]
    key(g, "rotation_euler", ks, index=2)

    ks = []
    for b in range(42, BARS + 1, 2):
        if not HOLD[0] < b < HOLD[1]:
            ks += [(f(b), 1.02), (f(b + 1), 0.98)]
    ks = [k for k in ks if not f(HOLD[0]) < k[0] < f(HOLD[1])]
    ks = [k for k in ks if not hop <= k[0] <= hit + 22]
    ks = [k for k in ks if k[0] > land + 50]
    ks += [(bang, 1.0), (land - 1, 1.12), (land + 3, 0.58), (land + 9, 1.16)]
    ks += [(land + 14, 1.05), (land + 19, 1.0), (land + 22, 0.9), (land + 28, 1.0)]
    ks += [(hop, 1.0), (hit, 1.04), (hit + 4, 0.84), (hit + 9, 1.1), (hit + 15, 1.0)]
    ks += [(f(HOLD[0]), 1.02)]
    for i, sign in ((0, -1), (1, 1)):
        key(
            g, "scale", [(q, 1.15 * sign * (v if i else 2 - v)) for q, v in ks], index=i
        )

    # The open eye covers the closed one. It is a child of the duck, so it moves with it.
    eye = empty("DUCK_EYE", g, (0.61, 1.29, 0.5))
    shape("duck_eye_rim", oval(0.15, 0.15, 24), INK, eye)
    shape("duck_eye_white", oval(0.11, 0.11, 24), "#FAF5E8", eye, (0, 0, 0.02))
    pupil = shape("duck_pupil", oval(0.055, 0.055, 12), INK, eye, (0.04, 0, 0.04))
    # 46.3: it looks at the hand, then up. Later it looks at him.
    looks = [(42, 0.04, 0.01), (46.4, 0.05, 0), (46.6, 0.02, 0.05), (48.2, 0.02, 0.05)]
    looks += [(48.5, 0.045, 0.02), (BARS, 0.045, 0.02)]
    for i in (0, 1):
        key(pupil, "location", [(f(q[0]), q[1 + i]) for q in looks], index=i)
    wakes = FINALE["duck_wakes"]
    hand = FINALE["hand"]
    for a, b in (
        (BURST, 43.4),
        (44.8, 45.7),
        (46.2, 49.3),
        (wakes, 59.5),
        (hand[0] + 0.3, hand[1] + 0.3),
    ):
        show(eye, f(a), f(b))
    show(eye, f(67.1), t.end + 1)

    ring = link(bpy.data.objects["enso"], None, (3.15, 1.45, -17))
    ring.scale = (
        -0.46,
        0.46,
        1,
    )  # the heavy side is behind the tail, not behind the beak
    ring["alpha"] = 1.0
    ring.rotation_euler.z = -0.5
    draw(ring, f(43), f(44.2))
    show(ring, f(43), t.end + 1)
    return g


def room(t, duck):
    """Verse 4: he sees the duck. The colour starts there and then the room gets it too."""
    f = t.frame
    start = FINALE["room"]

    def wash(name, pts, color, bar, z, alpha=0.95, parent=None, soft=False, loc=(0, 0)):
        o = shape(name, pts, color, parent, (*loc, z), 0.0, soft=soft)
        key(o, '["alpha"]', [(f(bar), 0), (f(bar + 1), alpha)])
        show(o, f(bar), t.end + 1)
        return o

    def line(name, pts, width, bar, z, parent=None, soft=True, color=INK, dry=0.7):
        o = brush(name, pts, width, color, parent, (0, 0, z), dry, soft=soft, tip=0.5)
        draw(o, f(bar), f(bar + 0.7))
        show(o, f(bar), t.end + 1)
        return o

    def rough(pts, amount=0.05, step=0.25):
        """The edge of a wash of ink is never straight."""
        out = []
        for a, b in zip(pts, [*pts[1:], pts[0]]):
            n = max(1, round(math.dist(a, b) / step))
            for i in range(n):
                x = a[0] + (b[0] - a[0]) * i / n + rng.uniform(-amount, amount)
                out.append(
                    (x, a[1] + (b[1] - a[1]) * i / n + rng.uniform(-amount, amount))
                )
        return out

    # Pale washes: the duck keeps the strongest colour.
    wall = [(-30, 0.05), (30, 0.05), (30, 30), (-30, 30)]
    wash("wall", wall, WALL, start, -19.4, 0.85)
    floor = [(-14 + 0.4 * i, 0.08 + rng.uniform(-0.04, 0.04)) for i in range(72)]
    wash("floor", [*floor, (15, -30), (-14, -30)], "#C7A987", start, -19.2, 0.9)
    for i, y in enumerate((-0.5, -1.25)):
        pts = [(-13, y), (-4, y + 0.04), (5, y - 0.02), (14, y + 0.03)]
        line("board", pts, 0.08, start + 0.3 + 0.2 * i, -19, color="#6E5A48", dry=0.9)

    # The window was always there: low and wide, above the breath.
    x0, y0, x1, y1 = 2.7, 5.0, 6.7, 6.75
    view = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    wash("sky", rough(view, 0.03), "#CFD6CC", start + 0.4, -18.8)
    wash(
        "sun",
        oval(0.27, 0.27, 28, wobble=0.04),
        "#DDB56A",
        start + 0.8,
        -18.7,
        loc=(5.75, 6.3),
    )
    ridge = [(x0, 5.5), (3.4, 5.72), (3.95, 6.08), (4.5, 5.75), (5.2, 5.58), (6, 5.82)]
    ridge = smooth([*ridge, (x1, 5.6)])
    wash("mountain", [*ridge, (x1, y0), (x0, y0)], "#A3AFB0", start + 0.6, -18.65, 0.85)
    line(
        "ridge", ridge, 0.11, start + 0.7, -18.62, soft=False, color="#6F7B80", dry=1.0
    )
    low = smooth([(x0, 5.32), (3.6, 5.2), (4.7, 5.38), (5.8, 5.22), (x1, 5.35)])
    wash("hill", [*low, (x1, y0), (x0, y0)], "#A9B294", start + 0.8, -18.6, 0.85)
    line("frame", [*view, view[0]], 0.15, start + 0.3, -18.4, soft=False, dry=0.25)
    line("frame_mid", [(4.7, y1), (4.7, y0)], 0.09, start + 0.5, -18.4)
    beam = [(x0, y1), (x1, y0), (1.6, -0.55), (-5.6, -0.55)]
    wash("light", beam, "#FFF1C4", start + 0.9, -18.95, 0.5)

    # Tea. The last drop falls here.
    bowl = empty("TEA", None, (1.2, 0.05, 0.5))
    cup = [
        (-0.42, 0.42),
        (-0.34, 0.14),
        (-0.12, 0.0),
        (0.12, 0.0),
        (0.34, 0.14),
        (0.42, 0.42),
    ]
    tea = start + 1.1
    wash("bowl", cup, "#6F8A8C", tea, 0, 1.0, bowl)
    wash("tea", oval(0.41, 0.09, 24), "#9A6B45", tea, 0.05, 1.0, bowl, loc=(0, 0.43))
    line("bowl_edge", smooth(cup), 0.07, tea, 0.1, bowl, soft=False, dry=0.3)
    line("bowl_rim", oval(0.42, 0.1, 28, 0, 359), 0.05, tea + 0.1, 0.12, bowl, dry=0.2)
    hit = f(EVENTS["splash"] + CHORUSES[3] - CHORUS)
    for i in range(3):
        a = hit + 7 * i
        ring = brush(
            "tea_ring", oval(0.36, 0.075, 28, 0, 359), 0.035, PAPER, bowl, tip=0.8
        )
        ring.location = (0, 0.43, 0.15 + 0.01 * i)
        key(ring, "scale", [(a, (0.1, 0.1, 1)), (a + 40, (1, 1, 1))])
        key(ring, '["alpha"]', [(a, 1), (a + 26, 0.8), (a + 40, 0)])
        show(ring, a, a + 41)
    # After the drop the steam makes the same curl as the breath.
    curl = [(0, 0.6), (0.18, 1.0), (-0.12, 1.5), (0.1, 2.0), (0.5, 2.25), (0.75, 1.98)]
    curl = brush(
        "steam_curl", [*curl, (0.5, 1.78), (0.36, 1.98)], 0.17, GREY, bowl, kind="wind"
    )
    curl.location.z = 0.2
    key(curl, '["reveal"]', [(hit + 6, 0.0), (hit + 130, 1.75)], interp="LINEAR")
    key(curl, '["tail"]', [(hit + 6, -0.75), (hit + 130, 1.0)], interp="LINEAR")
    show(curl, hit + 6, hit + 130)
    for i, x in enumerate((-0.12, 0.12)):
        pts = [(x, 0.6), (x + 0.15, 0.95), (x - 0.12, 1.35), (x + 0.1, 1.8)]
        o = brush("steam", pts, 0.1, GREY, bowl, (0, 0, 0.2), kind="wind")
        o["alpha"] = 0.6
        a = f(tea + 0.6) + 20 * i
        key(o, '["reveal"]', [(a, 0.0), (a + 90, 1.75)], interp="LINEAR")
        key(o, '["tail"]', [(a, -0.75), (a + 90, 1.0)], interp="LINEAR")
        cycles(o, '["reveal"]')
        cycles(o, '["tail"]')
        show(o, a, t.end + 1)

    # The duck first, then his face, and the robe at the end.
    yellow = FINALE["duck_colour"]
    feathers = link(bpy.data.objects["duck_body"], duck, (0, 0, 0.03), "#F5C63C")
    crown = link(bpy.data.objects["duck_head"], duck, (0.5, 1.25, 0.13), "#F5C63C")
    beak = link(bpy.data.objects["duck_beak"], duck, (0, 0, 0.24), "#E07B2E")
    robe = bpy.data.objects["robe"]
    robe = link(robe, bpy.data.objects["breathing"], (0, 0, 0.02), "#40566B")
    head = bpy.data.objects["HEAD"]
    cheek = shape("cheek", oval(0.17, 0.12, 20), "#E3A08C", head, (0.5, 0.62, 0.08))
    late = start + 1.0
    for o, bar in (
        (feathers, yellow),
        (crown, yellow),
        (beak, yellow + 0.15),
        (cheek, yellow + 0.4),
        (robe, late),
    ):
        key(o, '["alpha"]', [(f(bar), 0), (f(bar + 0.8), 0.95)])
        show(o, f(bar), t.end + 1)

    # In the last chorus the sleeve has the colour of the robe.
    sleeve = link(
        bpy.data.objects["arm_ask"], bpy.data.objects["ARM_ask"], (0, 0, 0.02)
    )
    tint(sleeve, "#40566B")
    show(sleeve, *(f(b) for b in FINALE["hand"]))

    for i in range(26):
        size = rng.uniform(0.02, 0.05)
        o = shape("dust", oval(size, size, 8), "#FFF8DC", None, (0, 0, -0.8 + 0.01 * i))
        x, y = rng.uniform(-4, 4), rng.uniform(0.8, 6)
        a = f(rng.uniform(start + 1, start + 2.4))
        path = [(a + 130 * k, x - 0.35 * k + 0.2 * (-1) ** k) for k in range(9)]
        key(o, "location", path, index=0)
        path = [(a + 130 * k, y - 0.22 * k + 0.12 * (-1) ** k) for k in range(9)]
        key(o, "location", path, index=1)
        key(o, '["alpha"]', [(a, 0), (a + 30, 0.9)])
        show(o, a, t.end + 1)


def burst(t):
    """The head cannot hold more. The skin tears and everything flies away."""
    f = t.frame
    bang = f(BURST)
    bpy.context.scene.frame_set(bang - 1)
    head = bpy.data.objects["HEAD"].matrix_world.copy()
    skin = bpy.data.objects["face"].data.shape_keys.key_blocks["balloon"].data
    edge = [head @ (skin[i].co * 1.12) for i in range(8, 60)]
    mx = sum(v.x for v in edge) / len(edge)
    my = sum(v.y for v in edge) / len(edge)
    for i in range(0, len(edge) - 5, 5):
        part = edge[i : i + 5]
        cx, cy = part[2].x, part[2].y
        o = brush(
            "skin", [(v.x - cx, v.y - cy) for v in part], 0.16, INK, None, (cx, cy, 4)
        )
        d = math.hypot(cx - mx, cy - my)
        ux, uy = (cx - mx) / d, (cy - my) / d
        far, life = rng.uniform(1.6, 3.2), rng.randint(22, 32)
        for k in range(0, life + 1, 4):
            u = k / life
            out = far * (1 - (1 - u) ** 2)
            x, y = cx + ux * out, cy + uy * out - 3.5 * u * u
            key(o, "location", [(bang + k, (x, y, 4))])
        key(
            o, "rotation_euler", [(bang, 0), (bang + life, rng.uniform(-4, 4))], index=2
        )
        key(o, '["alpha"]', [(bang + life // 2, 1), (bang + life, 0)])
        show(o, bang, bang + life)
    for i in range(14):
        a = 2 * math.pi * i / 14 + 0.1
        r0, r1 = 2.0, 4.6 if i % 2 else 3.7
        pts = [
            (r0 * math.cos(a), r0 * math.sin(a)),
            (r1 * math.cos(a), r1 * math.sin(a)),
        ]
        o = brush("bang", pts, 0.2, INK, None, (mx, my, 3.9))
        draw(o, bang, bang + 4)
        key(o, "scale", [(bang, (0.8, 0.8, 1)), (bang + 14, (1.35, 1.35, 1))])
        key(o, '["alpha"]', [(bang + 5, 1), (bang + 14, 0)])
        show(o, bang, bang + 14)
    things = [n for n in THOUGHTS if n != "duck"]
    for i, name in enumerate(things * 2):
        c = bpy.data.collections[name.upper()]
        g = instance(f"FLY_{name}", c, (mx, my, 4.2 + 0.1 * i), 0.8)
        a = 2 * math.pi * i / 10 + 0.35
        speed = rng.uniform(0.30, 0.42)
        spin = rng.uniform(0.06, 0.16) * rng.choice((-1, 1))
        for k in range(0, 61, 4):
            x = mx + math.cos(a) * (0.8 + speed * k)
            y = my + math.sin(a) * (0.8 + speed * k) + 0.12 * k - 0.007 * k * k
            key(g, "location", [(bang + k, (x, y, 4.2 + 0.1 * i))])
            key(g, "rotation_euler", [(bang + k, spin * k)], index=2)
        show(g, bang, bang + 60)


def mind(t):
    """The body sits here, but the attention goes for a walk. The inhale pulls it back
    like a rubber band. In the last chorus it only looks around and returns by itself."""
    f = t.frame
    faces = bpy.data.objects

    def portrait(parent, at, happy):
        """The same face, but awake."""
        head = empty("mind_head", parent, at)
        link(faces["double_face"], head, (0, 0, 0))
        line = link(faces["double_line"], head, (0, 0, 0.05))
        line["dry"] = 0.35
        for name in ("topknot", "hair", "ear", "brow", "smile" if happy else "lips"):
            o = link(faces[name], head)
            o.hide_render = o.hide_viewport = False
        eye = empty("mind_eye", head, (0.7, 1.02, 0.15))
        for name in ("eye_rim", "eye_white", "pupil"):
            o = link(faces[name], eye)
            o.hide_render = o.hide_viewport = False
        return head

    # It is not a ghost: a light sketch of the same person, on tiptoe.
    walk = empty("mind_walk")
    robe = [
        (-0.62, 0.55),
        (-0.72, 1.3),
        (-0.45, 2.1),
        (0, 2.4),
        (0.4, 2.1),
        (0.55, 1.3),
    ]
    robe += [(0.55, 0.55), (0, 0.48)]
    shape("mind_robe", robe, PAPER, walk, (0, 0, 0.1))
    outline = smooth(robe + robe[:1])
    brush("mind_robe_line", outline, 0.1, INK, walk, (0, 0, 0.12), 0.45, tip=0.7)
    portrait(walk, (0.0, 2.25, 0.3), True)
    for i, x in enumerate((-0.2, 0.2)):
        hip = empty("mind_hip", walk, (x, 0.7, 0.05 * i))
        brush(
            "mind_leg", [(0, 0), (0.02, -0.6), (0.26, -0.68)], 0.13, INK, hip, tip=0.7
        )
        swing = 0.5 if i else -0.5
        key(hip, "rotation_euler", [(1, swing), (9, -swing), (17, swing)], index=2)
        cycles(hip, "rotation_euler")
    arm = [(0.1, 1.85), (0.55, 1.45), (0.85, 1.7)]
    brush("mind_arm", arm, 0.12, INK, walk, (0, 0, 0.2), tip=0.7)
    walking = to_collection("MIND_WALKS", [walk])

    # Next to the duck it sits down and tries to be a duck.
    sit = empty("mind_sit")
    robe = link(faces["robe"], sit, (0, 0, 0), PAPER)
    robe.name = "mind_sit_robe"
    pts = [
        (-1.05, 0.0),
        (-1.18, 0.7),
        (-0.95, 1.6),
        (-0.5, 2.3),
        (0.05, 2.5),
        (0.4, 2.2),
    ]
    pts += [
        (0.55, 1.5),
        (0.95, 0.95),
        (1.7, 0.7),
        (2.1, 0.35),
        (1.9, 0.02),
        (0.5, -0.05),
    ]
    outline = smooth(pts + pts[:1])
    brush("mind_sit_line", outline, 0.12, INK, sit, (0, 0, 0.05), 0.45, tip=0.7)
    head = portrait(sit, (0.05, 2.3, 0.3), False)
    beak = [(0.8, 0.62), (1.35, 0.68), (1.85, 0.5), (1.4, 0.36), (0.8, 0.3)]
    shape("mind_beak", beak, INK, head, (0, 0, 0.3))
    brush("mind_beak_gap", [(0.9, 0.46), (1.75, 0.5)], 0.05, PAPER, head, (0, 0, 0.32))
    sitting = to_collection("MIND_SITS", [sit])

    peek = empty("mind_peek")
    portrait(peek, (0, 0, 0), True)
    peeking = to_collection("MIND_PEEKS", [peek])

    band = brush(
        "rubber",
        [(i / 20, 0) for i in range(21)],
        0.07,
        INK,
        None,
        (0, 0, 2.2),
        0.3,
        soft=False,
        tip=0.7,
    )
    home_x, home_y = SEAT_X + 0.1, 4.75

    def ease(u):
        u = min(1, max(0, u))
        return u * u * (3 - 2 * u)

    # (chorus, how far, lean there, sits)
    for chorus, far, lean, sits in (
        (10, 1.15, -0.42, False),
        (26, 0.35, 0.0, False),
        (42, 0.4, 0, True),
    ):
        size = 0.82
        a, stay, pull, end = (f(chorus + d) for d in (2.05, 2.85, 3.42, 3.9))
        g = instance(f"MIND_{chorus}", walking, (0, 0, 2.6), size)
        low = (
            instance(f"MIND_{chorus}_sits", sitting, (far, 0.05, 2.6), 0.62)
            if sits
            else None
        )
        for q in range(a, end + 1, 2):
            go = ease((q - a) / (stay - a))
            back = min(1, max(0, (q - pull) / (end - pull)))
            back = back**2.2
            x = SEAT_X + 0.9 + (far - SEAT_X - 0.9) * go
            y = 0.1 * abs(math.sin((q - a) * math.pi / 8)) * (q < stay)
            turn = lean * ease((q - stay) / 12) * (q < pull)
            grow = min(1, 0.25 + 0.75 * (q - a) / 9)
            wide = 1.0
            if q >= pull:
                # Topknot first, feet behind.
                turn = 1.15 * min(1, (q - pull) / 6)
                grow = 1 - 0.75 * back
                wide = 0.82
            sx, sy = size * grow * wide, size * grow * (1 / wide)
            if q >= pull:
                # The topknot goes straight to the other topknot, along the band.
                knot_x = far - 4.45 * size * math.sin(lean)
                knot_y = 4.45 * size * math.cos(lean)
                knot_x += (home_x - knot_x) * back
                knot_y += (home_y - knot_y) * back
                x = knot_x + 4.45 * sy * math.sin(turn)
                y = knot_y - 4.45 * sy * math.cos(turn)
            key(g, "location", [(q, (x, y, 2.6))], interp="LINEAR")
            key(g, "rotation_euler", [(q, turn)], index=2)
            key(g, "scale", [(q, (sx, sy, 1))])
            top_x, top_y = 0.02 * sx, 4.45 * sy
            if low and stay <= q < pull:
                x, y, turn, top_x, top_y = far, 0.05, 0, 0.05, 4.5 * 0.62
            tx = x + top_x * math.cos(turn) - top_y * math.sin(turn)
            ty = y + top_x * math.sin(turn) + top_y * math.cos(turn)
            length = max(0.05, math.dist((tx, ty), (home_x, home_y)))
            angle = math.atan2(ty - home_y, tx - home_x)
            key(band, "location", [(q, (home_x, home_y, 2.2))])
            key(band, "rotation_euler", [(q, angle)], index=2)
            thin = 1.6 - min(1.0, length / 5)
            key(band, "scale", [(q, (length, thin, 1))])
        if low:
            show(g, a, stay)
            show(g, pull, end)
            quack = [
                (stay, (0.7, 0.45, 1)),
                (stay + 5, (0.6, 0.66, 1)),
                (stay + 9, (0.62, 0.62, 1)),
            ]
            for i in range(3):
                q = stay + 16 + 9 * i
                quack += [
                    (q, (0.62, 0.62, 1)),
                    (q + 3, (0.66, 0.57, 1)),
                    (q + 6, (0.62, 0.62, 1)),
                ]
            key(low, "scale", quack)
            show(low, stay, pull)
        else:
            show(g, a, end)
        show(band, a + 14, end)

    # With the double there is always something to talk about.
    for i in range(4):
        mine = i % 2 == 0
        o = link(faces[f"scribble_{i}"], None, (0, 0, 3))
        a = f(26 + 2.8 + 0.14 * i)
        b = min(a + 34, f(26 + 3.9))
        x, y = (1.55, 3.0) if mine else (1.75, 2.5)
        key(
            o,
            "location",
            [(a, (x, y, 3)), (b, (x + (0.35 if mine else -0.3), y + 1.4, 3))],
        )
        key(o, "scale", [(a, (0.05, 0.05, 1)), (a + 7, (0.6, 0.6, 1))])
        key(o, '["alpha"]', [(b - 10, 1), (b, 0)])
        show(o, a, b)

    # The last chorus: it looks out, everything is here, so it goes back.
    g = instance("MIND_58", peeking, (0, 0, -0.6), 1)
    ks = [(60.1, 2.95), (60.4, 4.9), (60.5, 4.75), (61.35, 4.75), (61.75, 2.95)]
    key(g, "location", [(f(b), SEAT_X - 0.05) for b, _ in ks], index=0)
    key(g, "location", [(f(b), y) for b, y in ks], index=1)
    turn = [(60.1, 0.82), (60.7, 0.82), (60.76, -0.82), (61.0, -0.82), (61.06, 0.82)]
    key(g, "scale", [(f(b), (v, 0.82, 1)) for b, v in turn])
    show(g, f(60.1), f(61.75))


def drop(t):
    """Think, please: what does this teaching say? A drop of ink comes, but never into the open hand."""
    f, e = t.frame, EVENTS
    d = empty("DROP", None, (0, 0, 2.5))
    tear = [
        (0, 0.5),
        (0.1, 0.22),
        (0.24, -0.05),
        (0.17, -0.28),
        (0, -0.35),
        (-0.17, -0.28),
    ]
    shape("drop_ink", [*tear, (-0.24, -0.05), (-0.1, 0.22)], INK, d)
    glint = [(-0.12, 0.0), (-0.13, -0.12), (-0.06, -0.2)]
    brush("drop_glint", glint, 0.05, "#FAF5E8", d, (0, 0, 0.05))
    thread = brush("thread", [(0, 3), (0, 0)], 0.06, INK, None, (0, 0, 2.4), tip=0.8)
    ask = bubble("question", 0.62, (0, 0, 6), None, "?")
    top = 6.75
    # (x, height of the target, start and end of the question bubble)
    targets = (
        (PUDDLE[0], PUDDLE[1], (1.75, 1.45), (2.1, 2.5)),
        (2.68, 3.75, (0.95, 2.35), (0.75, 3.8)),
        (1.72, 2.35, (0.45, 2.0), (0.4, 3.3)),
        (1.2, 0.5, None, None),
    )
    offs = set()
    for chorus, (x, y, a_at, b_at) in zip(CHORUSES, targets):
        s = chorus - CHORUS
        on, off, hit = (f(e[k] + s) for k in ("drop", "drop_falls", "splash"))
        # The same gravity each time: a shorter way takes less time.
        off = hit - round((hit - off) * math.sqrt((top - y) / (top - PUDDLE[1])))
        offs.add(off)
        key(d, "location", [(on, x), (hit, x)], index=0, interp="CONSTANT")
        ks = [(on, top + 0.9), (off - 12, top), (off, top - 0.12), (hit, y)]
        key(d, "location", ks, index=1)
        grow = [(on, 0.05), (on + (off - on) // 2, 0.7), (off - 10, 1.25), (off, 1.15)]
        key(d, "scale", [(q, (v, v, 1)) for q, v in grow])
        key(d, "scale", [(off + 3, (0.85, 1.6, 1)), (hit, (0.85, 1.7, 1))])
        show(d, on, hit)
        key(thread, "location", [(on, x), (off, x)], index=0, interp="CONSTANT")
        key(thread, "location", [(on, top + 1.3), (off - 12, top + 0.4)], index=1)
        key(thread, "location", [(off, top + 0.3), (off + 8, top + 2)], index=1)
        show(thread, on, off + 8)
        splash(t, hit, x, y, 16 if chorus < 50 else 5, 1.0 if chorus < 50 else 0.35)
        if a_at:
            a, b = f(e["question"] + s), f(e["question_pops"] + s)
            for i in (0, 1):
                key(ask, "location", [(a, a_at[i]), (b, b_at[i])], index=i)
            pop(ask, a, 1.0, b)
            splash(t, b, *b_at, 8, 0.45)
    for fc in fcurves(d):
        if fc.data_path == "location" and fc.array_index == 1:
            for k in fc.keyframe_points:
                if k.co.x in offs:
                    k.interpolation, k.easing = "QUAD", "EASE_IN"


def camera(t):
    f = t.frame
    data = bpy.data.cameras.new("Camera")
    data.type, data.clip_end = "ORTHO", 200
    cam = add("Camera", data, None, (0, 0, 50))
    bpy.context.scene.camera = cam
    key(data, "ortho_scale", [(f(b), w) for b, w, _, _ in CAMERA])
    for i in (0, 1):
        key(cam, "location", [(f(r[0]), r[2 + i]) for r in CAMERA], index=i)
    jump_at_cuts(t, data, cam)
    for i, b in enumerate([0, *(c + d for c in CHORUSES for d in (0, 8))]):
        name = f"refrain {(i + 1) // 2}" if i % 2 else f"verse {i // 2 + 1}"
        if b < 66:
            bpy.context.scene.timeline_markers.new(name, frame=f(b))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=70)
    ap.add_argument("--audio")
    ap.add_argument("--scale", type=int, default=100, help="percent of 1920x1080")
    ap.add_argument("--stills", help="render these bars, for example 1,5.5")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    bpy.ops.wm.read_factory_settings(use_empty=True)
    t = Timeline(bpm=a.bpm)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, t.end
    sc.render.fps = t.fps
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = a.scale
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = 16

    paper(t)
    enso(t)
    sitter(t)
    breath(t)
    sea(t)
    scream(t)
    whale(t)
    puddle(t)
    thoughts(t)
    doubles = crowd(t)
    river(t, doubles)
    duck = the_duck(t)
    room(t, duck)
    burst(t)
    mind(t)
    drop(t)
    camera(t)

    if a.audio:
        ed = sc.sequence_editor_create()
        ed.strips.new_sound("song", str(Path(a.audio).resolve()), 1, 1)
        sc.render.use_sequencer = False

    # Only a note in the Text Editor: nothing in the scene uses it.
    note = bpy.data.texts.new("Tekst utworu")
    note.write(song_text())
    note.use_fake_user = True

    out = HERE / "out"
    out.mkdir(exist_ok=True)
    sc.render.filepath = str(out / "frames" / "f_####")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "zen.blend"))
    for b in a.stills.split(",") if a.stills else []:
        sc.frame_set(t.frame(float(b)))
        sc.render.filepath = str(out / "stills" / f"bar_{float(b):05.2f}.png")
        bpy.ops.render.render(write_still=True)


main()
