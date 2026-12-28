"""Modelling and animation helpers for the 3D snail clip (needs bpy)."""

import math

import bmesh
import bpy
import story as s
from bpy_extras import anim_utils
from mathutils import Vector, noise

rad = math.radians
INK = "#24252B"
RED = "#C5321F"
CREAM = "#F4EBD6"
BLUE = "#3F8391"
RAINBOW = ["#D1493A", "#E08A3C", "#E8C25A", "#6FA05A", "#4A93A0", "#4B66A8", "#8A5A9E"]
GROUND = ["#879F5E", "#C4A345", "#B0602E", "#E8E9E6"]  # spring, summer, autumn, winter
WALL = ["#5F7449", "#96733A", "#7A412A", "#A9B5C0"]


def rgb(h):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return tuple(lin(int(h[i : i + 2], 16) / 255) for i in (1, 3, 5))


def rgba(h):
    return (*rgb(h), 1.0)


# --- animation ---
def bag(idb, name="anim"):
    ad = idb.animation_data or idb.animation_data_create()
    if ad.action is None:
        ad.action = bpy.data.actions.new(name)
        ad.action_slot = ad.action.slots.new(idb.id_type, name)
    return anim_utils.action_ensure_channelbag_for_slot(ad.action, ad.action_slot)


def key(idb, path, keys, interp="LINEAR", index=None):
    """keys: [(frame, value)]; value is a number or a tuple."""
    keys = sorted(keys)
    n = len(keys[0][1]) if isinstance(keys[0][1], (tuple, list, Vector)) else 0
    for i in range(n or 1):
        idx = i if n else (index or 0)
        fcs = bag(idb).fcurves
        fc = fcs.find(path, index=idx)
        if fc:
            fcs.remove(fc)
        fc = fcs.new(path, index=idx)
        fc.keyframe_points.add(len(keys))
        co = [c for f, v in keys for c in (f, float(v[i] if n else v))]
        fc.keyframe_points.foreach_set("co", co)
        for p in fc.keyframe_points:
            p.interpolation = interp
        fc.update()


def eased(idb, path, keys, index=None):
    key(idb, path, keys, "BEZIER", index)


def bake(o, f0, f1, fn):
    """fn(frame) -> dict with loc, rot, scale. One key in each frame."""
    rows = [(f, fn(f)) for f in range(f0, f1 + 1)]
    for name, path in [
        ("loc", "location"),
        ("rot", "rotation_euler"),
        ("scale", "scale"),
    ]:
        if name in rows[0][1]:
            key(o, path, [(f, tuple(r[name])) for f, r in rows])


def show(root, *spans):
    """Visible only in the frame spans [a, b). Children follow."""
    keys = [(0, 1.0)]
    for a, b in spans:
        keys += [(a, 0.0), (b, 1.0)]
    keys = sorted(dict(keys).items())
    for o in [root, *root.children_recursive]:
        if o.type != "EMPTY":
            for path in ("hide_render", "hide_viewport"):
                key(o, path, keys, "CONSTANT")


# --- materials ---
_mats = {}


def node_input(node, *names):
    for n in names:
        if n in node.inputs:
            return node.inputs[n]
    raise KeyError(names)


def make_fog():
    """Shared by all materials: far objects turn into the sky colour."""
    g = bpy.data.node_groups.new("fog", "ShaderNodeTree")
    g.interface.new_socket("in", in_out="INPUT", socket_type="NodeSocketShader")
    g.interface.new_socket("out", in_out="OUTPUT", socket_type="NodeSocketShader")
    n, ln = g.nodes, g.links
    gi, go = n.new("NodeGroupInput"), n.new("NodeGroupOutput")
    cam, mr = n.new("ShaderNodeCameraData"), n.new("ShaderNodeMapRange")
    em, mix = n.new("ShaderNodeEmission"), n.new("ShaderNodeMixShader")
    lp, mul = n.new("ShaderNodeLightPath"), n.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    mr.name, em.name = "range", "sky"
    mr.interpolation_type = "SMOOTHSTEP"
    ln.new(cam.outputs["View Distance"], mr.inputs["Value"])
    ln.new(mr.outputs[0], mul.inputs[0])
    ln.new(lp.outputs["Is Camera Ray"], mul.inputs[1])
    ln.new(mul.outputs[0], mix.inputs[0])
    ln.new(gi.outputs[0], mix.inputs[1])
    ln.new(em.outputs[0], mix.inputs[2])
    ln.new(mix.outputs[0], go.inputs[0])
    return g


def mat(color, rough=0.7, emit=0.0, attr=False, clay=0.12, coat=0.0):
    """Painted clay. attr: read the colour from the mesh."""
    k = (color, rough, emit, attr, clay, coat)
    if k in _mats:
        return _mats[k]
    m = bpy.data.materials.new(color or "painted")
    m.use_nodes = True
    n, ln = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    node_input(b, "Coat Weight").default_value = coat
    node_input(b, "Specular IOR Level").default_value = 0.35
    if attr:
        a = n.new("ShaderNodeVertexColor")
        a.layer_name = "col"
        ln.new(a.outputs[0], b.inputs["Base Color"])
    else:
        b.inputs["Base Color"].default_value = rgba(color)
        if emit:
            node_input(b, "Emission Color").default_value = rgba(color)
            node_input(b, "Emission Strength").default_value = emit
    if clay:
        tc, nz, bp = (
            n.new("ShaderNodeTexCoord"),
            n.new("ShaderNodeTexNoise"),
            n.new("ShaderNodeBump"),
        )
        nz.inputs["Scale"].default_value = 5
        nz.inputs["Detail"].default_value = 3
        bp.inputs["Strength"].default_value = clay * 2
        bp.inputs["Distance"].default_value = 0.05
        ln.new(tc.outputs["Object"], nz.inputs["Vector"])
        ln.new(nz.outputs[0], bp.inputs["Height"])
        ln.new(bp.outputs[0], b.inputs["Normal"])
    fog = n.new("ShaderNodeGroup")
    fog.node_tree = bpy.data.node_groups["fog"]
    ln.new(b.outputs[0], fog.inputs[0])
    ln.new(fog.outputs[0], n["Material Output"].inputs["Surface"])
    _mats[k] = m
    return m


# --- objects ---
def add(name, data, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, m=None):
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    o.location, o.rotation_euler = loc, rot
    o.scale = scale if isinstance(scale, (tuple, list)) else (scale,) * 3
    if m and not data.materials:
        data.materials.append(m)
    return o


def empty(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0):
    return add(name, None, parent, loc, rot, scale)


def mesh(name, verts, faces, cols=None, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    if cols:
        me.color_attributes.new("col", "FLOAT_COLOR", "POINT").data.foreach_set(
            "color", [c for v in cols for c in (*v, 1.0)]
        )
    if smooth:
        me.shade_smooth()
    return me


_prims = {}


def prim(kind, color, bevel=0.06, **kw):
    """Unit primitives with a material; meshes are shared."""
    k = (kind, color, bevel, *sorted(kw.items()))
    if k in _prims:
        return _prims[k]
    bm = bmesh.new()
    if kind == "ball":
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1)
    elif kind == "lump":
        bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
        for v in bm.verts:
            v.co *= 1 + 0.16 * noise.noise(v.co * 1.7 + Vector((len(_prims), 0, 0)))
    elif kind == "box":
        bmesh.ops.create_cube(bm, size=1)
    elif kind in ("rod", "cone"):
        bmesh.ops.create_cone(
            bm,
            cap_ends=True,
            segments=24 if kind == "cone" else 48,
            radius1=1,
            radius2=0.12 if kind == "cone" else 1,
            depth=1,
        )
    elif kind == "roof":
        p = [(x, y, z) for x in (-0.5, 0.5) for y, z in ((-0.5, 0), (0.5, 0), (0, 1))]
        v = [bm.verts.new(c) for c in p]
        for f in [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]:
            bm.faces.new([v[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel and kind in ("box", "rod", "cone", "roof"):
        bmesh.ops.bevel(
            bm,
            geom=[e for e in bm.edges if e.calc_face_angle(0) > 0.6],
            offset=bevel,
            segments=2,
            affect="EDGES",
            profile=0.6,
        )
    me = bpy.data.meshes.new(kind)
    bm.to_mesh(me)
    bm.free()
    if kind in ("ball", "lump", "rod", "cone"):
        me.shade_smooth()
    me.materials.append(mat(color, **kw))
    _prims[k] = me
    return me


def put(kind, color, parent=None, loc=(0, 0, 0), size=1.0, rot=(0, 0, 0), **kw):
    return add(kind, prim(kind, color, **kw), parent, loc, rot, size)


def tube(name, pts, color, parent=None, **kw):
    """Smooth tube. pts: [(x, y, z, radius)]"""
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = 1.0, 6, 10
    cu.use_fill_caps = True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(pts) - 1)
    for p, (x, y, z, r) in zip(sp.points, pts):
        p.co, p.radius = (x, y, z, 1), r
    sp.use_endpoint_u, sp.order_u = True, 4
    return add(name, cu, parent, m=mat(color, **kw))


# --- places on the hill ---
def spot(u, x=0.0, side=0.0, up=0.0):
    """Place near road position u: x ahead, side towards the axis, up. Returns (loc, rot)."""
    v = u + x / (2 * math.pi * (s.radius(u) - side))
    return s.at(v, -side, up), (0, 0, s.angle(v) + math.pi / 2)


def spot_empty(name, u, x=0.0, side=0.0, up=0.0, parent=None, scale=1.0):
    loc, rot = spot(u, x, side, up)
    return empty(name, parent, loc, rot, scale)


# --- the shell: the same shape is the world and the shell of every snail ---
def shell_mesh(name, steps, color=None, mirror=False):
    """Terraced spiral hill. color=None: painted with the seasons."""
    prof = [
        (0.95, -0.35),
        (0.93, -0.08),
        (0.82, 0),
        (0.45, 0),
        (0, 0),
        (-0.45, 0),
        (-0.86, 0),
    ]
    walls = [0.0, 0.18, 0.4, 0.62, 0.82, 1.0]
    n = (s.TOP + 1) * steps
    verts, cols, faces = [], [], []
    pal = [(rgb(a), rgb(b)) for a, b in zip(GROUND, WALL)]

    def paint(u, wall):
        lap = min(max(u, 0), 3.2)
        i = min(int(lap + 0.5), 3)
        t = s.smooth(lap + 0.5 - i, 0, 0.16) if i else 1
        a, b = pal[max(i - 1, 0)][wall], pal[i][wall]
        return tuple(s.lerp(p, q, t) for p, q in zip(a, b))

    for i in range(n + 1):
        u = -1 + i / steps
        c = [(s.radius(u) + o, s.height(u) + h) for o, h in prof]
        w = u + 1
        if w <= s.TOP:
            hi = (s.radius(w) + 0.95, s.height(w) - 0.35)
        else:
            t = w - s.TOP
            hi = (s.lerp(2.95, 1.5, t), s.lerp(s.height(5) - 0.35, 11.5, t))
        lo = (s.radius(u) - 0.95, s.height(u) + 0.12)
        for t in walls:
            c.append((s.lerp(lo[0], hi[0], t**1.6), s.lerp(lo[1], hi[1], t)))
        a = s.angle(u)
        for j, (r, z) in enumerate(c):
            p = Vector((r * math.cos(a), r * math.sin(a), z))
            if 7 <= j <= 11 and not mirror:
                k = 0.22 * noise.noise(p * 0.55) + 0.07 * noise.noise(p * 2.3)
                p += Vector((math.cos(a), math.sin(a), 0)) * k
            verts.append(p)
            cols.append(rgb(color) if color else paint(u, j > 7))
    m = len(prof) + len(walls)
    for i in range(n):
        for j in range(m - 1):
            a = i * m + j
            faces.append((a, a + m, a + m + 1, a + 1))
    # the rounded underside
    if not mirror:
        rows = 8
        base = len(verts)
        for i in range(steps + 1):
            u = -1 + i / steps
            for k in range(rows + 1):
                t = k / rows * math.pi / 2
                r = (s.radius(u) + 0.95) * math.cos(t)
                z = s.lerp(s.height(u) - 0.35, -0.35, k / rows) - 7.5 * math.sin(t)
                a = s.angle(u)
                verts.append(Vector((r * math.cos(a), r * math.sin(a), z)))
                cols.append(rgb(color) if color else pal[0][1])
        for i in range(steps):
            for k in range(rows):
                a = base + i * (rows + 1) + k
                b = a + rows + 1
                faces.append((a, a + 1, b + 1, b))
    return mesh(name, verts, faces, cols)


def road_mesh(name, steps, colors, lift=0.035, u0=-0.0):
    """Ribbon with bands. The uv.x value is the road position u."""
    n = round((s.TOP - u0) * steps)
    b = len(colors)
    verts, faces, cols, us = [], [], [], []
    for i in range(n + 1):
        u = u0 + i / steps
        for j in range(b):
            for o in (j, j + 1):
                p = s.at(u, 0.45 - 0.9 * o / b, lift)
                verts.append(p)
                cols.append(rgb(colors[j]))
                us.append(u)
    w = 2 * b
    for i in range(n):
        for j in range(b):
            a = i * w + 2 * j
            faces.append((a, a + w, a + w + 1, a + 1))
    me = mesh(name, verts, faces, cols, smooth=False)
    me.attributes.new("u", "FLOAT", "POINT").data.foreach_set("value", us)
    return me


_shells = {}


def small_shell(parent, color, road, loc, r):
    """Shell of a character. Local x = ahead, z = up; the spiral looks to both sides."""
    k = (color, tuple(road))
    if k not in _shells:
        sh, rd = shell_mesh("shell", 48, color, True), road_mesh("groove", 48, road)
        sh.materials.append(mat(None, 0.42, attr=True, clay=0.03, coat=0.35))
        rd.materials.append(mat(None, 0.4, attr=True, clay=0, coat=0.3))
        _shells[k] = (sh, rd)
    root = empty("shell", parent, loc, scale=r / s.SHELL_R)
    for flip in (1, -1):
        side = empty("side", root, rot=(rad(90), 0, 0))
        side.scale = (1, 1, flip)
        for me in _shells[k]:
            add(me.name, me, side)
        put("ball", color, side, (0, 0, 10.4), (2.7, 2.7, 1.4), rough=0.42, clay=0.03)
    return root
