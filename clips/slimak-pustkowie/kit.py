# ABOUTME: Blender helpers of the wasteland snail clip: objects, painted materials, air, light.
# ABOUTME: All looks are procedural; the finish adds brush strokes and paper grain.
import bpy
import numpy as np
from bpy_extras import anim_utils
from mathutils import Vector

import forma as f
import ruch


def rgba(h):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return (*(lin(int(h[i : i + 2], 16) / 255) for i in (1, 3, 5)), 1.0)


# --- objects ---
def pin(me, places=None):
    """Stores the rest shape, or the given places. The textures use it, so they stay on a surface that bends."""
    co = np.empty(len(me.vertices) * 3, np.float32)
    me.vertices.foreach_get("co", co)
    if places is not None:
        co = np.asarray(places, np.float32).ravel()
    rest = me.attributes.get("rest") or me.attributes.new(
        "rest", "FLOAT_VECTOR", "POINT"
    )
    rest.data.foreach_set("vector", co)


def settle(o):
    """Applies the modifiers, so the playback does not calculate them in each frame."""
    me = bpy.data.meshes.new_from_object(
        o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    )
    o.modifiers.clear()
    o.data = me
    pin(me)


def add(name, shape, material, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), size=1.0):
    """Mesh object from a forma.Shape. `rot` is in degrees."""
    me = bpy.data.meshes.new(name)
    me.from_pydata(shape.verts.tolist(), [], shape.faces)
    for key in ("s", "c"):
        me.attributes.new(key, "FLOAT", "POINT").data.foreach_set(
            "value", getattr(shape, key)
        )
    pin(me)
    me.shade_smooth()
    me.materials.append(material)
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    o.parent, o.location, o.scale = (
        parent,
        loc,
        (size,) * 3 if np.isscalar(size) else size,
    )
    o.rotation_euler = np.radians(rot)
    return o


def obj(name):
    return bpy.data.objects[name]


def empty(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), size=1.0):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    o.parent, o.location, o.scale, o.rotation_euler = (
        parent,
        loc,
        (size,) * 3,
        np.radians(rot),
    )
    return o


def merge(name, objects, voxel, soften=8):
    """One continuous skin from many overlapping forms with the same parent."""
    first = objects[0]
    with bpy.context.temp_override(
        active_object=first,
        object=first,
        selected_objects=objects,
        selected_editable_objects=objects,
    ):
        bpy.ops.object.join()
    m = first.modifiers.new("skin", "REMESH")
    m.mode, m.voxel_size, m.use_smooth_shade = "VOXEL", voxel, True
    m = first.modifiers.new("soft", "SMOOTH")
    m.factor, m.iterations = 0.5, soften
    first.name = name
    settle(first)
    return first


def cut(o, tool):
    """Cuts the closed form `tool` out of `o`. The hole gets the material of the tool."""
    m = o.modifiers.new("cut", "BOOLEAN")
    m.object, m.operation, m.solver, m.material_mode = (
        tool,
        "DIFFERENCE",
        "EXACT",
        "TRANSFER",
    )
    settle(o)
    bpy.data.objects.remove(tool)


# --- motion ---
def channel(idb, path, index, values, cycle):
    """One curve with a key in each frame. With a `cycle` it repeats for ever.

    A curve that ends higher than it starts, such as a rolling wheel, goes on from there.
    """
    ad = idb.animation_data or idb.animation_data_create()
    if ad.action is None:
        ad.action = bpy.data.actions.new("motion")
        ad.action_slot = ad.action.slots.new(idb.id_type, "motion")
    curves = anim_utils.action_ensure_channelbag_for_slot(
        ad.action, ad.action_slot
    ).fcurves
    curve = curves.new(path, index=index)
    curve.keyframe_points.add(len(values))
    co = np.stack([np.arange(1, len(values) + 1), values], 1)
    curve.keyframe_points.foreach_set("co", co.ravel())
    curve.keyframe_points.foreach_set("interpolation", [1] * len(values))
    if cycle:
        again = curve.modifiers.new("CYCLES")
        again.mode_before = again.mode_after = cycle
    curve.update()


def move(idb, path, fn, cycle="REPEAT", last=ruch.LOOP + 1):
    """Animates a property: fn(frame) gives its value, a number or a tuple."""
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, ruch.LOOP
    rows = np.array([fn(i) for i in range(1, last + 1)], float)
    if rows.ndim == 1:
        channel(idb, path, 0, rows, cycle)
    else:
        for i, values in enumerate(rows.T):
            channel(idb, path, i, values, cycle)


def act(o, last, loc=None, rot=None, size=None):
    """Moves an object once through a shot: places in metres, angles in degrees, no repeat."""
    if loc:
        move(o, "location", loc, None, last)
    if rot:
        move(o, "rotation_euler", lambda i: np.radians(rot(i)), None, last)
    if size:
        move(o, "scale", lambda i: (size(i),) * 3, None, last)


def show(o, last, first=1, until=None):
    """The object is in the picture only from the frame `first` to the frame `until`."""
    for path in ("hide_render", "hide_viewport"):
        move(o, path, lambda i: float(not first <= i <= (until or last)), None, last)


def sway(o, loc=None, rot=None, cycle="REPEAT"):
    """Moves an object round its place: loc in metres, rot in degrees, both from fn(frame)."""
    if loc:
        home = np.array(o.location)
        move(o, "location", lambda i: home + loc(i))
    if rot:
        rest = np.array(o.rotation_euler)
        move(o, "rotation_euler", lambda i: rest + np.radians(rot(i)), cycle)


def bend(o, name, offset, fn, last=None):
    """Shape key: `offset` moves each vertex, fn(frame) gives the strength.

    last: the last frame of a motion that happens once.
    """
    if not o.data.shape_keys:
        o.shape_key_add(name="rest")
    block = o.shape_key_add(name=name)
    block.slider_min, block.slider_max = -10, 10
    block.points.foreach_set("co", (places(o) + offset).ravel())
    once = (None, last) if last else ()
    move(o.data.shape_keys, f'key_blocks["{name}"].value', fn, *once)


def ease(x, a, b):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def places(o):
    co = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertices.foreach_get("co", co)
    return co.reshape(-1, 3)


def pour(o, **values):
    """Sets the attributes s and c again: a merged skin has lost them."""
    for key, v in values.items():
        a = o.data.attributes.get(key) or o.data.attributes.new(key, "FLOAT", "POINT")
        a.data.foreach_set("value", np.asarray(v, np.float32))


def normals(o):
    n = np.empty(len(o.data.vertices) * 3, np.float32)
    o.data.vertex_normals.foreach_get("vector", n)
    return n.reshape(-1, 3)


def limb(o, name, points, ways):
    """Bends a horn, a feeler or a tail. ways: [(direction of the tip, fn(frame), power)].

    A high power bends only the tip, so a delay between two ways looks like a whip.
    """
    place, near = f.along(places(o), points)
    for i, (way, fn, power) in enumerate(ways):
        bend(
            o, f"{name}_{i}", (place**power * near)[:, None] * np.array(way, float), fn
        )


# --- materials ---
class Nodes:
    """Short way to write a node tree: n("Type", {input: value or socket}, property=...)."""

    def __init__(self, tree):
        self.tree = tree
        tree.nodes.clear()

    def __call__(self, kind, inputs=None, out=0, **props):
        node = self.tree.nodes.new(kind)
        for k, v in props.items():
            setattr(node, k, v)
        for k, v in (inputs or {}).items():
            if isinstance(v, bpy.types.NodeSocket):
                self.tree.links.new(v, node.inputs[k])
            else:
                node.inputs[k].default_value = v
        return node.outputs[out] if node.outputs else None

    def math(self, op, a, b=0.0, clamp=False):
        return self("ShaderNodeMath", {0: a, 1: b}, operation=op, use_clamp=clamp)

    def mix(self, t, a, b, blend="MIX"):
        return self(
            "ShaderNodeMix",
            {0: t, 6: a, 7: b},
            out=2,
            data_type="RGBA",
            blend_type=blend,
        )

    def ramp(self, t, stops):
        out = self("ShaderNodeValToRGB", {0: t})
        e = out.node.color_ramp.elements
        while len(e) < len(stops):
            e.new(0.5)
        for el, (p, c) in zip(e, stops):
            el.position, el.color = p, rgba(c) if isinstance(c, str) else (c, c, c, 1)
        return out

    def span(self, x, a, b):
        """0 at a, 1 at b, smooth between them."""
        return self(
            "ShaderNodeMapRange",
            {0: x, 1: a, 2: b, 3: 0.0, 4: 1.0},
            interpolation_type="SMOOTHSTEP",
        )


def shader(name):
    """Writer for the node tree of a new material; the material is in `.material`."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    n = Nodes(mat.node_tree)
    n.material = mat
    return n


AIR = {}  # color, near, end, most: the haze that all later paint() materials get


def air(color=None, near=40.0, end=250.0, most=0.6):
    """Far things melt into the color of the horizon. Without a color it is off."""
    AIR.clear()
    if color:
        AIR.update(color=color, near=near, end=end, most=most)


def paint(
    name,
    colors,
    scale=1.0,
    ribs=0.0,
    rib_rate=20.0,
    cracks=0.0,
    crack_scale=3.0,
    wrinkles=0.3,
    dark="#1B1218",
    rough=0.6,
    coat=0.0,
    metal=0.0,
    stripes=None,
    patches=None,
    sheen=0.0,
    low=None,
    bump=1.0,
    bands=0.0,
):
    """Painted organic surface.

    colors: from dark to light, spread by large noise. ribs: strength of lines across the form.
    bands: lines along the form. stripes: (color, rate, width) by attribute s.
    patches: (color, amount). low: (color, z0, z1): the color takes over below z0 in the world.
    """
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    n = Nodes(mat.node_tree)
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    s = n("ShaderNodeAttribute", out=2, attribute_name="s")
    c = n("ShaderNodeAttribute", out=2, attribute_name="c")

    def noise(k, detail=6.0, distortion=0.0, rough_=0.6):
        return n(
            "ShaderNodeTexNoise",
            {0: place, 2: k * scale, 3: detail, 4: rough_, 8: distortion},
        )

    big, fine, pores = noise(1.3, 5, 0.6), noise(9, 8, 0.4, 0.7), noise(45, 4)
    tone = n.math("ADD", n.math("MULTIPLY", big, 0.75), n.math("MULTIPLY", fine, 0.35))
    k = len(colors)
    color = n.ramp(
        tone, [(0.36 + 0.34 * i / max(k - 1, 1), h) for i, h in enumerate(colors)]
    )
    height = n.math(
        "ADD",
        n.math("MULTIPLY", fine, 0.5 * wrinkles + 0.1),
        n.math("MULTIPLY", pores, 0.12),
    )
    if stripes:
        tint, rate, width = stripes
        wobble = n.math(
            "ADD", n.math("MULTIPLY", s, rate), n.math("MULTIPLY", big, 0.9)
        )
        wave = n.math("SINE", n.math("MULTIPLY", wobble, 6.2832))
        edge = n.math(
            "ADD", wave, n.math("MULTIPLY", n.math("SUBTRACT", fine, 0.5), 1.6)
        )
        color = n.mix(
            n.span(edge, 1 - 2 * width - 0.12, 1 - 2 * width + 0.12), color, rgba(tint)
        )
    if patches:
        tint, amount = patches
        spots = n.math("ADD", noise(2.6, 9, 0.8, 0.72), 0.0)
        color = n.mix(
            n.span(spots, 0.72 - 0.4 * amount, 0.76 - 0.4 * amount), color, rgba(tint)
        )
    for strength, x, rate in ((ribs, s, rib_rate), (bands, c, 9.0)):
        if strength:
            line = n(
                "ShaderNodeCombineXYZ",
                {0: n.math("MULTIPLY", x, rate), 1: n.math("MULTIPLY", big, 1.2)},
            )
            comb = n("ShaderNodeTexNoise", {0: line, 2: 1.0, 3: 5.0, 4: 0.65})
            color = n.mix(
                n.math("MULTIPLY", n.span(comb, 0.56, 0.36), min(strength, 1) * 0.8),
                color,
                rgba(dark),
            )
            color = n.mix(
                n.math("MULTIPLY", n.span(comb, 0.55, 0.72), min(strength, 1) * 0.35),
                color,
                rgba("#F3E3C0"),
                "SOFT_LIGHT",
            )
            height = n.math("ADD", height, n.math("MULTIPLY", comb, strength))
    if cracks:
        bend = n(
            "ShaderNodeVectorMath",
            {
                0: n("ShaderNodeTexNoise", {0: place, 2: 2.5}, out=1),
                3: min(1.5 / crack_scale, 1),
            },
            operation="SCALE",
        )
        warp = n("ShaderNodeVectorMath", {0: place, 1: bend}, operation="ADD")
        plates = n(
            "ShaderNodeTexVoronoi",
            {0: warp, 2: crack_scale},
            feature="DISTANCE_TO_EDGE",
        )
        near = n.span(plates, 0.0, 0.07)
        color = n.mix(
            n.math("MULTIPLY", n.math("SUBTRACT", 1.0, near), 0.8 * min(cracks, 1)),
            color,
            rgba(dark),
        )
        height = n.math(
            "ADD", height, n.math("MULTIPLY", n.span(plates, 0.0, 0.16), cracks * 0.8)
        )
    hollow = n("ShaderNodeAmbientOcclusion", {1: 0.5 / scale}, out=1, samples=6)
    color = n.mix(
        n.math("MULTIPLY", n.span(hollow, 0.85, 0.25), 0.85), color, rgba(dark)
    )
    if low:
        tint, z0, z1 = low
        z = n("ShaderNodeSeparateXYZ", {0: n("ShaderNodeNewGeometry")}, out=2)
        z = n.math(
            "ADD", z, n.math("MULTIPLY", n.math("SUBTRACT", big, 0.5), 1.2 * (z1 - z0))
        )
        color = n.mix(n.math("MULTIPLY", n.span(z, z1, z0), 0.9), color, rgba(tint))
    bumps = n("ShaderNodeBump", {0: 0.85, 1: 0.07 * bump / scale, 3: height})
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": rough,
            "Metallic": metal,
            "Normal": bumps,
            "Coat Weight": coat,
            "Coat Roughness": 0.3,
            "Sheen Weight": sheen,
            "Specular IOR Level": 0.35,
        },
    )
    if AIR:
        depth = n("ShaderNodeCameraData", out=2)
        veil = n.math("MULTIPLY", n.span(depth, AIR["near"], AIR["end"]), AIR["most"])
        far = n("ShaderNodeEmission", {0: rgba(AIR["color"])})
        skin = n("ShaderNodeMixShader", {0: veil, 1: skin, 2: far})
    n("ShaderNodeOutputMaterial", {0: skin})
    return mat


def haze(name, color):
    """Soft cloud: thin at the edges. The alpha of the object color fades it."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.surface_render_method = "BLENDED"
    n = Nodes(mat.node_tree)
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    # its own piece of the noise, which stays the same when the puff moves
    chance = n("ShaderNodeObjectInfo", out="Random")
    offset = n("ShaderNodeCombineXYZ", {0: n.math("MULTIPLY", chance, 90.0)})
    spread = n(
        "ShaderNodeVectorMath",
        {0: place, 1: offset},
        operation="ADD",
    )
    lumps = n.span(n("ShaderNodeTexNoise", {0: spread, 2: 1.4, 3: 4.0}), 0.3, 0.7)
    core = n.math(
        "POWER",
        n.math("SUBTRACT", 1.0, n("ShaderNodeLayerWeight", {0: 0.5}, out=1)),
        2.0,
    )
    fade = n("ShaderNodeObjectInfo", out=2)
    alpha = n.math("MULTIPLY", n.math("MULTIPLY", core, lumps), fade, clamp=True)
    dust = n("ShaderNodeBsdfDiffuse", {0: rgba(color)})
    clear = n("ShaderNodeBsdfTransparent")
    n(
        "ShaderNodeOutputMaterial",
        {0: n("ShaderNodeMixShader", {0: alpha, 1: clear, 2: dust})},
    )
    return mat


def glass(name, color="#0A0D10", rough=0.12):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    n = Nodes(mat.node_tree)
    n(
        "ShaderNodeOutputMaterial",
        {
            0: n(
                "ShaderNodeBsdfPrincipled",
                {"Base Color": rgba(color), "Roughness": rough, "Coat Weight": 0.6},
            )
        },
    )
    return mat


def shrink(root, scale):
    """Fits the relief of all materials below `root` to a small copy of the model."""
    done = set()
    for o in root.children_recursive:
        for m in o.data.materials if o.type == "MESH" else ():
            if m.name in done:
                continue
            done.add(m.name)
            for node in m.node_tree.nodes:
                if node.type in ("BUMP", "AMBIENT_OCCLUSION"):
                    node.inputs["Distance"].default_value *= scale


# --- the wasteland ---
def sky(stops, strength=1.0, fill="#8B9384", fill_strength=0.6):
    """The camera sees a painted gradient: stops are (height of the view ray, color)."""
    w = bpy.data.worlds.new("sky")
    bpy.context.scene.world = w
    w.use_nodes = True
    n = Nodes(w.node_tree)
    ray = n("ShaderNodeTexCoord")
    z = n("ShaderNodeSeparateXYZ", {0: ray}, out=2)
    wash = n("ShaderNodeTexNoise", {0: ray, 2: 3.5, 3: 7.0, 4: 0.62, 8: 0.8})
    low, high = stops[0][0], stops[-1][0]
    # no stains at the horizon: there the sky must have the plain color of the far ground
    above = n.span(z, 0.0, 0.07)
    lift = n.math("MULTIPLY", n.math("SUBTRACT", wash, 0.5), 0.22 * (high - low))
    z = n.math("ADD", z, n.math("MULTIPLY", lift, above))
    t = n("ShaderNodeMapRange", {0: z, 1: low, 2: high})
    color = n.ramp(t, [((p - low) / (high - low), c) for p, c in stops])
    color = n.mix(
        n.math("MULTIPLY", above, 0.35),
        color,
        n.ramp(wash, [(0.3, 0.32), (0.7, 0.68)]),
        "OVERLAY",
    )
    seen = n("ShaderNodeBackground", {0: color, 1: strength})
    lamp = n("ShaderNodeBackground", {0: rgba(fill), 1: fill_strength})
    is_camera = n("ShaderNodeLightPath")
    n(
        "ShaderNodeOutputWorld",
        {0: n("ShaderNodeMixShader", {0: is_camera, 1: lamp, 2: seen})},
    )


def ground(
    colors,
    far,
    near=14.0,
    end=70.0,
    grain=1.0,
    dunes=0.25,
    bump=0.05,
    streaks=0.35,
    scroll=None,
):
    """Plain that fades into the color of the horizon. `streaks` below 1 stretch the stains sideways.

    scroll: (x, y) that the ground moves in a loop. Two pictures of it melt into each other,
    so the end of the loop fits its start.
    """
    side = np.concatenate(
        [
            np.linspace(-300, -14, 40),
            np.linspace(-14, 14, 260)[1:-1],
            np.linspace(14, 300, 40),
        ]
    )
    x, y = np.meshgrid(side, side, indexing="ij")
    calm = np.exp(-(x**2 + y**2) / 300)
    z = (
        dunes
        * calm
        * (
            0.5 * np.sin(x * 0.7 + 0.6 * np.sin(y * 0.5))
            + 0.5 * np.sin(y * 0.9 + x * 0.3)
        )
        * 0.3
    )
    k = len(side)
    i = (np.arange(k - 1)[:, None] * k + np.arange(k - 1)).ravel()
    mat = bpy.data.materials.new("ground")
    mat.use_nodes = True
    n = Nodes(mat.node_tree)
    place = n("ShaderNodeTexCoord", out=3)
    step = n("ShaderNodeValue", out=0)

    def stains(place):
        wide = n(
            "ShaderNodeVectorMath",
            {0: place, 1: (streaks, 1.0, 1.0)},
            operation="MULTIPLY",
        )
        return (
            n("ShaderNodeTexNoise", {0: wide, 2: 0.6, 3: 8.0, 4: 0.65, 8: 0.7}),
            n("ShaderNodeTexNoise", {0: place, 2: 38.0 * grain, 3: 5.0, 4: 0.75}),
        )

    if scroll:

        def slide(t):
            way = n(
                "ShaderNodeVectorMath", {0: (*scroll, 0.0), 3: t}, operation="SCALE"
            )
            return n("ShaderNodeVectorMath", {0: place, 1: way}, operation="SUBTRACT")

        quarter = n.math("MULTIPLY", n.span(step, 0.0, 1.0), np.pi / 2)

        def melt(x, y):
            """Keeps the contrast in the middle of the change."""
            parts = [
                n.math("MULTIPLY", n.math("SUBTRACT", v, 0.5), n.math(way, quarter))
                for v, way in ((x, "COSINE"), (y, "SINE"))
            ]
            return n.math("ADD", n.math("ADD", *parts), 0.5)

        old, young = stains(slide(step)), stains(slide(n.math("SUBTRACT", step, 1.0)))
        a, b = (melt(x, y) for x, y in zip(old, young, strict=True))
        path = f'nodes["{step.node.name}"].outputs[0].default_value'
        move(mat.node_tree, path, lambda i: (i - 1) / ruch.LOOP)
    else:
        a, b = stains(place)
    tone = n.math("ADD", n.math("MULTIPLY", a, 0.8), n.math("MULTIPLY", b, 0.25))
    m = len(colors)
    color = n.ramp(tone, [(0.38 + 0.3 * j / (m - 1), h) for j, h in enumerate(colors)])
    height = n.math("ADD", n.math("MULTIPLY", a, 1.5), n.math("MULTIPLY", b, 0.35))
    bumps = n("ShaderNodeBump", {0: 0.8, 1: bump, 3: height})
    earth = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": 0.95,
            "Normal": bumps,
            "Specular IOR Level": 0.1,
        },
    )
    air = n("ShaderNodeEmission", {0: rgba(far)})
    depth = n("ShaderNodeCameraData", out=2)
    n(
        "ShaderNodeOutputMaterial",
        {0: n("ShaderNodeMixShader", {0: n.span(depth, near, end), 1: earth, 2: air})},
    )
    shape = f.Shape(
        np.stack([x, y, z], -1).reshape(-1, 3),
        np.stack([i, i + k, i + k + 1, i + 1], -1).tolist(),
        np.zeros(k * k),
        np.zeros(k * k),
    )
    return add("ground", shape, mat)


def lamp(name, loc, aim, power, color, size=3.0):
    d = bpy.data.lights.new(name, "AREA")
    d.energy, d.color, d.size = power, rgba(color)[:3], size
    o = bpy.data.objects.new(name, d)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False
    return o


def camera(loc, aim, lens, focus=None, fstop=2.8):
    d = bpy.data.cameras.new("camera")
    d.lens, d.clip_end = lens, 1000
    o = bpy.data.objects.new("camera", d)
    sc = bpy.context.scene
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if focus:
        d.dof.use_dof = True
        d.dof.focus_distance, d.dof.aperture_fstop = (
            (Vector(focus) - Vector(loc)).length,
            fstop,
        )
    sc.camera = o
    return o


def film(o, last, loc, aim, lens=None):
    """Camera move: place and aim from fn(frame), the lens too when it changes."""

    def look(i):
        way = Vector(aim(i)) - Vector(loc(i))
        return tuple(way.to_track_quat("-Z", "Y").to_euler())

    move(o, "location", loc, None, last)
    move(o, "rotation_euler", look, None, last)
    if lens:
        move(o.data, "lens", lens, None, last)


# --- render ---
def setup(samples, scale, engine="CYCLES"):
    sc = bpy.context.scene
    sc.render.engine = engine
    sc.render.fps = ruch.FPS
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = scale
    sc.view_settings.view_transform = "Standard"
    if engine != "CYCLES":
        sc.eevee.taa_render_samples = samples
        return
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == "OPTIX"
    if not any(d.use for d in prefs.devices):
        raise RuntimeError("No OptiX device")
    sc.cycles.device = "GPU"
    sc.cycles.samples, sc.cycles.use_denoising = samples, True
    sc.cycles.max_bounces, sc.cycles.diffuse_bounces = 6, 3
    sc.cycles.transparent_max_bounces = 32


def brush(size):
    """Brush strokes: an anisotropic Kuwahara filter in the compositor."""
    sc = bpy.context.scene
    t = bpy.data.node_groups.new("finish", "CompositorNodeTree")
    t.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    n = Nodes(t)
    image = n("CompositorNodeRLayers")
    n(
        "NodeGroupOutput",
        {
            0: n(
                "CompositorNodeKuwahara",
                {
                    "Image": image,
                    "Size": size * sc.render.resolution_percentage / 100,
                    "Uniformity": 2,
                },
            )
        },
    )
    sc.compositing_node_group = t


def grain(path, amount=0.05, seed=0):
    """Canvas weave and film grain on the finished picture."""
    im = bpy.data.images.load(str(path))
    w, h = im.size
    p = np.empty(w * h * 4, np.float32)
    im.pixels.foreach_get(p)
    p = p.reshape(h, w, 4)
    rng = np.random.default_rng(seed)
    dots = rng.normal(0, 1, (h, w))
    soft = (
        dots + np.roll(dots, 1, 0) + np.roll(dots, 1, 1) + np.roll(dots, (1, 1), (0, 1))
    ) / 2
    threads = np.repeat(rng.normal(0, 1, (h, 1)), w, 1) + np.repeat(
        rng.normal(0, 1, (1, w)), h, 0
    )
    noise = amount * (soft + 0.12 * threads)
    light = p[..., :3].mean(-1)
    y, x = np.mgrid[-1 : 1 : h * 1j, -1 : 1 : w * 1j]
    corner = 1 - 0.22 * np.clip(x**2 * 0.6 + y**2 * 0.5 - 0.2, 0, 1)
    p[..., :3] = np.clip(
        (p[..., :3] + (noise * (0.35 + light))[..., None]) * corner[..., None], 0, 1
    )
    im.pixels.foreach_set(p.ravel())
    im.filepath_raw, im.file_format = str(path), "PNG"
    im.save()
    bpy.data.images.remove(im)
