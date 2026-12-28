"""Build the 3D zen clip: a wooden toy on a rocker that wants to stop the world.

blender -b --factory-startup -P build.py -- [--bpm 70] [--audio song.wav] [--scale 100] [--stills 1,2.5] [--out DIR]
Render: blender -b out/zen3d.blend -a
"""

import argparse
import math
import random
import sys
from pathlib import Path

import bpy
from bpy_extras import anim_utils
from mathutils import Matrix, Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import story as st  # noqa: E402

rng = random.Random(4)
WOOD = ((0.60, 0.34, 0.15), (0.78, 0.52, 0.27))
TOP = 1.22  # the upper side of the platform
HEAD_R, CUT = 0.85, 0.44  # the head is a box: the lid starts at this height
BODY_Z, NECK_Z = 0.34, 1.98
SHOULDER = 1.12
ARM = 0.66
DUCK = 0.8

# --- materials --------------------------------------------------------------


def wood(name, light=WOOD, scale=9.0, rough=0.42, paint=None, along="X"):
    """Turned wood, or paint on wood: the grain stays visible in the gloss."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, link = m.node_tree.nodes, m.node_tree.links.new
    n.clear()
    out, p = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeBsdfPrincipled")
    link(p.outputs[0], out.inputs[0])
    tc = n.new("ShaderNodeTexCoord")

    def stretched(k):
        mp = n.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (k, 1, 1) if along == "X" else (1, 1, k)
        link(tc.outputs["Object"], mp.inputs[0])
        return mp.outputs[0]

    fine = n.new("ShaderNodeTexNoise")
    fine.inputs["Scale"].default_value = 55
    link(stretched(0.05), fine.inputs["Vector"])
    if paint:
        dirt = n.new("ShaderNodeTexNoise")
        dirt.inputs["Scale"].default_value = 2.5
        link(tc.outputs["Object"], dirt.inputs["Vector"])
        mix = n.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.inputs[6].default_value = (*(c * 0.82 for c in paint), 1)
        mix.inputs[7].default_value = (*(min(1, c * 1.12) for c in paint), 1)
        link(dirt.outputs["Fac"], mix.inputs[0])
        color = mix.outputs[2]
    else:
        long = stretched(0.25)
        bend = n.new("ShaderNodeTexNoise")
        bend.inputs["Scale"].default_value = 1.6
        link(long, bend.inputs["Vector"])
        mv = n.new("ShaderNodeMix")
        mv.data_type = "VECTOR"
        mv.inputs[0].default_value = 0.16
        link(long, mv.inputs[4])
        link(bend.outputs["Color"], mv.inputs[5])
        rings = n.new("ShaderNodeTexWave")
        rings.wave_type, rings.rings_direction = "RINGS", along
        rings.inputs["Scale"].default_value = scale
        rings.inputs["Distortion"].default_value = 1.5
        rings.inputs["Detail"].default_value = 2
        link(mv.outputs[1], rings.inputs["Vector"])
        ramp = n.new("ShaderNodeValToRGB")
        for e, c in zip(ramp.color_ramp.elements, light):
            e.color = (*c, 1)
        link(rings.outputs["Fac"], ramp.inputs[0])
        mul = n.new("ShaderNodeMix")
        mul.data_type, mul.blend_type = "RGBA", "MULTIPLY"
        mul.inputs[0].default_value = 0.35
        link(ramp.outputs[0], mul.inputs[6])
        link(fine.outputs["Color"], mul.inputs[7])
        color = mul.outputs[2]
    link(color, p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = rough
    bump = n.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.10
    bump.inputs["Distance"].default_value = 0.02
    link(fine.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs[0], p.inputs["Normal"])
    return m


def glow(name, color, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree.nodes
    n.clear()
    e, out = n.new("ShaderNodeEmission"), n.new("ShaderNodeOutputMaterial")
    e.inputs[0].default_value, e.inputs[1].default_value = (*color, 1), strength
    m.node_tree.links.new(e.outputs[0], out.inputs[0])
    return m, e.inputs[1]


MAT = {}


def materials():
    MAT.update(
        beech=wood("beech"),
        beech_z=wood("beech_z", along="Z"),
        table=wood("table", ((0.11, 0.055, 0.026), (0.19, 0.10, 0.05)), 2.2, 0.5),
        wall=wood("wall", ((0.20, 0.17, 0.13), (0.30, 0.26, 0.20)), 0.6, 0.8),
        wall_z=wood(
            "wall_z", ((0.20, 0.17, 0.13), (0.30, 0.26, 0.20)), 0.6, 0.8, along="Z"
        ),
        shelf=wood("shelf", ((0.16, 0.08, 0.035), (0.25, 0.14, 0.07)), 3, 0.6),
        navy=wood("navy", paint=(0.02, 0.055, 0.14)),
        red=wood("red", paint=(0.55, 0.035, 0.018)),
        ivory=wood("ivory", paint=(0.80, 0.68, 0.49)),
        lid=wood("lid", paint=(0.66, 0.50, 0.32)),
        white=wood("white", paint=(0.88, 0.85, 0.78), rough=0.25),
        yellow=wood("yellow", paint=(0.86, 0.46, 0.02)),
        black=wood("black", paint=(0.012, 0.012, 0.015), rough=0.22),
        blush=wood("blush", paint=(0.78, 0.36, 0.24)),
        mouth=wood("mouth", paint=(0.10, 0.012, 0.012), rough=0.5),
        green=wood("green", paint=(0.10, 0.20, 0.12)),
        cream=wood("cream", paint=(0.5, 0.42, 0.3)),
    )


# --- shapes -----------------------------------------------------------------


def add(name, mesh, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    o = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(o)
    o.parent, o.location, o.rotation_euler, o.scale = parent, loc, rot, scale
    # Meshes are shared, so the material belongs to the object.
    if not mesh.materials:
        mesh.materials.append(None)
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = MAT[mat] if isinstance(mat, str) else mat
    return o


def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    o.empty_display_size = 0.2
    bpy.context.scene.collection.objects.link(o)
    o.parent, o.location = parent, loc
    return o


def mesh(name, verts, faces, soft=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    if soft:
        me.shade_smooth()
    return me


def bevel(o, width, segments=3):
    b = o.modifiers.new("bevel", "BEVEL")
    b.width, b.segments, b.limit_method = width, segments, "ANGLE"
    return o


def rounded(profile, steps=8):
    """A smooth line through the points of a profile."""
    pts = [Vector(p) for p in profile]
    pts = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, c, d in zip(pts, pts[1:], pts[2:], pts[3:]):
        for i in range(steps):
            t = i / steps
            q = 2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t
            q = (q + (3 * b - a - 3 * c + d) * t**3) / 2
            out.append((max(0, q.x), q.y))
    return [*out, tuple(pts[-1])]


def lathe(name, profile, seg=56, caps=True):
    v = []
    for r, z in profile:
        for i in range(seg):
            a = 2 * math.pi * i / seg
            v.append((r * math.cos(a), r * math.sin(a), z))
    f = [
        (
            j * seg + i,
            j * seg + (i + 1) % seg,
            (j + 1) * seg + (i + 1) % seg,
            (j + 1) * seg + i,
        )
        for j in range(len(profile) - 1)
        for i in range(seg)
    ]
    if caps:
        f += [
            tuple(range(seg))[::-1],
            tuple(range((len(profile) - 1) * seg, len(profile) * seg)),
        ]
    return mesh(name, v, f)


def arc(r, a0, a1, n=20):
    """Points of a circle, from the angle a0 to a1 (from the top pole)."""
    return [
        (r * math.sin(a0 + (a1 - a0) * i / n), r * math.cos(a0 + (a1 - a0) * i / n))
        for i in range(n + 1)
    ]


def ball(name="ball"):
    return bpy.data.meshes.get(name) or lathe(
        name, arc(1, 0.001, math.pi - 0.001, 28), 40, False
    )


def shared(name, make):
    return bpy.data.meshes.get(name) or make()


def box(name, size, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), edge=0.04):
    x, y, z = (s / 2 for s in size)
    v = [(i, j, k) for i in (-x, x) for j in (-y, y) for k in (-z, z)]
    f = [
        (0, 1, 3, 2),
        (4, 6, 7, 5),
        (0, 4, 5, 1),
        (2, 3, 7, 6),
        (0, 2, 6, 4),
        (1, 5, 7, 3),
    ]
    o = add(name, mesh(name, v, f, False), mat, parent, loc, rot)
    return bevel(o, edge) if edge else o


def stick(name, points, r, mat, parent=None, loc=(0, 0, 0)):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = (
        "3D",
        r,
        4,
        True,
    )
    s = cu.splines.new("POLY")
    s.points.add(len(points) - 1)
    for p, q in zip(s.points, points):
        p.co = (*q, 1)
    cu.materials.append(MAT[mat])
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    o.parent, o.location = parent, loc
    return o


def on_head(yaw, pitch, r=HEAD_R):
    """A point on the head. Yaw to the camera (-y), pitch up, both in degrees."""
    y, p = math.radians(yaw), math.radians(pitch)
    return Vector(
        (r * math.cos(p) * math.cos(y), -r * math.cos(p) * math.sin(y), r * math.sin(p))
    )


# --- animation --------------------------------------------------------------


class Baker:
    """Collects a value for every frame and writes the curves in one go."""

    def __init__(self, t):
        self.t, self.data = t, {}

    def put(self, block, path, value):
        if not hasattr(value, "__len__"):
            self.data.setdefault((block, path, -1), []).append(value)
            return
        for i, v in enumerate(value):
            self.data.setdefault((block, path, i), []).append(v)

    def write(self):
        for (block, path, i), values in self.data.items():
            steps = path.startswith("hide")
            if max(values) - min(values) < 1e-6:
                if i < 0:
                    owner, _, name = path.rpartition(".")
                    setattr(
                        block.path_resolve(owner) if owner else block, name, values[0]
                    )
                else:
                    getattr(block, path)[i] = values[0]
                continue
            if not block.animation_data:
                block.animation_data_create()
            ad = block.animation_data
            if not ad.action:
                ad.action = bpy.data.actions.new(block.name)
                ad.action_slot = ad.action.slots.new(block.id_type, block.name)
            bag = anim_utils.action_ensure_channelbag_for_slot(
                ad.action, ad.action_slot
            )
            fc = bag.fcurves.new(path, index=max(i, 0))
            # Keep only the frames that a straight line cannot replace.
            keep = [
                k
                for k in range(len(values))
                if k in (0, len(values) - 1)
                or abs(values[k] * 2 - values[k - 1] - values[k + 1]) > 1e-6
            ]
            fc.keyframe_points.add(len(keep))
            fc.keyframe_points.foreach_set(
                "co", [c for k in keep for c in (k + 1, values[k])]
            )
            kind = "CONSTANT" if steps else "LINEAR"
            number = (
                bpy.types.Keyframe.bl_rna.properties["interpolation"]
                .enum_items[kind]
                .value
            )
            fc.keyframe_points.foreach_set("interpolation", [number] * len(keep))
            fc.update()

    def show(self, o, visible):
        self.put(o, "hide_render", int(not visible))
        self.put(o, "hide_viewport", int(not visible))


# --- the set ----------------------------------------------------------------


def workshop():
    box("table", (70, 22, 1), "table", None, (0, 3, -0.5), edge=0.12)
    for i in range(14):
        box("plank", (5.9, 0.3, 30), "wall", None, (-39 + 6 * i, 22, 8), edge=0.08)
    for side in (-1, 1):
        for i in range(8):
            loc = (side * 33, -20 + 6 * i, 8)
            box("plank", (0.3, 5.9, 30), "wall_z", None, loc, edge=0.08)
    window, power = glow("window", (1.0, 0.78, 0.50), 5)
    box("window_frame", (8.0, 0.3, 8.6), "shelf", None, (10.25, 21.85, 7.6))
    for i in range(2):
        for j in range(2):
            pane = box(
                "pane",
                (3.3, 0.1, 3.6),
                window,
                None,
                (8.4 + 3.7 * i, 21.65, 5.6 + 4 * j),
            )
            pane.visible_shadow = False
    jars = [
        [(0.5, 0), (0.6, 0.2), (0.6, 1.2), (0.3, 1.5), (0.3, 1.8)],
        [(0.7, 0), (0.75, 0.3), (0.5, 1.0), (0.2, 1.4), (0.22, 2.3), (0.28, 2.4)],
        [(0.4, 0), (0.8, 0.5), (0.8, 0.8), (0.4, 1.2), (0.5, 1.4)],
        [(0.6, 0), (0.25, 0.4), (0.5, 1.0), (0.2, 1.7), (0.35, 2.1), (0.05, 2.5)],
    ]
    meshes = [lathe(f"jar_{i}", rounded(p, 5), 28) for i, p in enumerate(jars)]
    for x0, x1, y, z in ((-17, 3.5, 20.5, 3.2), (-17, 3.5, 20.5, 7.6)):
        box("shelf", (x1 - x0, 2.2, 0.3), "shelf", None, ((x0 + x1) / 2, y, z))
        x = x0 + 1
        while x < x1 - 1:
            me = rng.choice(meshes).copy()
            mat = rng.choice(
                ["red", "navy", "cream", "green", "beech_z", "ivory", "cream"]
            )
            k = rng.uniform(0.8, 1.35)
            add(
                "jar",
                me,
                mat,
                None,
                (x, y + rng.uniform(-0.3, 0.3), z + 0.15),
                scale=(k, k, k),
            )
            x += rng.uniform(1.6, 2.7)
    for side in (-1, 1):
        for z in (3.4, 7.8):
            box("shelf", (2.2, 20, 0.3), "shelf", None, (side * 31.5, 3, z))
            for i in range(8):
                me = rng.choice(meshes).copy()
                mat = rng.choice(["red", "navy", "cream", "green", "beech_z", "ivory"])
                k = rng.uniform(0.9, 1.5)
                loc = (side * 31.5, -5.5 + 2.4 * i, z + 0.15)
                add("jar", me, mat, None, loc, scale=(k, k, k))
    # Tools and blocks on the table, out of focus.
    for x, y, h, mat in (
        (-9, 9, 1.6, "beech_z"),
        (-7.2, 10, 2.6, "red"),
        (8.4, 8, 1.1, "navy"),
    ):
        me = lathe("block", [(0.7, 0), (0.75, 0.06), (0.75, h - 0.06), (0.7, h)], 40)
        add("block", me, mat, None, (x, y, 0))
    return power


def shavings():
    """Curls of wood around the rocker. The last breath blows them away."""
    out = []
    for i in range(16):
        turns, w, r = (
            rng.uniform(1.0, 2.2),
            rng.uniform(0.12, 0.22),
            rng.uniform(0.10, 0.18),
        )
        v = []
        n = 36
        for k in range(n + 1):
            a = 2 * math.pi * turns * k / n
            q = r * (0.55 + 0.45 * k / n)
            v += [(q * math.cos(a), -w + k * 0.006, q * math.sin(a))]
            v += [(q * math.cos(a), w + k * 0.006, q * math.sin(a))]
        f = [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n)]
        o = add("shaving", mesh("shaving", v, f), "beech")
        o.modifiers.new("thick", "SOLIDIFY").thickness = 0.012
        front = i % 3 != 0
        x = rng.uniform(-5.5, 5.5)
        y = rng.uniform(-3.4, -2.0) if front else rng.uniform(2.2, 5)
        out.append((o, Vector((x, y, r)), rng.uniform(0, 6.28), rng.uniform(0.7, 1.4)))
    return out


def dust():
    mote, power = glow("mote", (1.0, 0.86, 0.62), 2.2)
    me = lathe("mote", arc(1, 0.01, math.pi - 0.01, 6), 8, False)
    out = []
    for _ in range(90):
        r = rng.uniform(0.006, 0.015)
        o = add("mote", me, mote, scale=(r, r, r))
        o.visible_shadow = False
        home = Vector(
            (rng.uniform(-6.5, 6.5), rng.uniform(-5.5, 5), rng.uniform(0.6, 7))
        )
        out.append(
            (o, home, [rng.uniform(0, 6.28) for _ in range(3)], rng.uniform(0.6, 1.4))
        )
    return out, power


# --- the toy ----------------------------------------------------------------


def breath():
    """Dust that comes out with the breath: the only part of it that we can see."""
    me = bpy.data.meshes["mote"]
    out = []
    for i in range(70):
        r = rng.uniform(0.012, 0.03)
        o = add("breath", me, bpy.data.materials["mote"], scale=(r, r, r))
        o.visible_shadow = False
        out.append(
            (
                o,
                [rng.gauss(0, 1) for _ in range(3)],
                rng.uniform(0.35, 1),
                rng.uniform(0, 0.35),
                r,
            )
        )
    return out


def rocker():
    roll = empty("ROCKER")
    base = empty("BASE", roll, (0, 0, -st.RADIUS))  # z = 0 is the runner on the table
    n, half, thick = 48, math.asin(3.25 / st.RADIUS), 0.3
    for y in (-1.08, 1.08):
        v = []
        for s in (-0.13, 0.13):
            for r in (st.RADIUS, st.RADIUS - thick):
                for i in range(n + 1):
                    a = -half + 2 * half * i / n
                    v.append((r * math.sin(a), y + s, st.RADIUS - r * math.cos(a)))
        m = n + 1
        f = []
        for i in range(n):
            f += [
                (i, i + 1, m + i + 1, m + i),
                (3 * m + i, 3 * m + i + 1, 2 * m + i + 1, 2 * m + i),
            ]
            f += [
                (2 * m + i, 2 * m + i + 1, i + 1, i),
                (m + i, m + i + 1, 3 * m + i + 1, 3 * m + i),
            ]
        f += [(0, m, 3 * m, 2 * m), (m + n, n, 2 * m + n, 3 * m + n)]
        bevel(add("runner", mesh("runner", v, f, False), "red", base), 0.03, 2)
        for x in (-1.9, 1.9):
            z0 = st.RADIUS - math.sqrt((st.RADIUS - thick) ** 2 - x * x)
            post = lathe("post", [(0.13, z0 - 0.05), (0.13, 1.02)], 24)
            add("post", post, "beech_z", base, (x, y, 0))
    # The platform is three boards.
    for y, wide in ((-0.92, 0.88), (0, 0.96), (0.92, 0.88)):
        box("board", (7.7, wide, 0.22), "beech", base, (0, y, TOP - 0.11))
    pegs = []
    for i, x in enumerate(st.PEG_X):
        ring = lathe(
            "ring",
            [(0.17, 0), (0.30, 0), (0.30, 0.05), (0.17, 0.05), (0.17, 0)],
            32,
            False,
        )
        add("ring", ring, "red", base, (x, 0, TOP))
        hole = lathe("hole", [(0.001, 0), (0.18, 0.004)], 32, False)
        add("hole", hole, "black", base, (x, 0, TOP + 0.004))
        peg = lathe("peg", [(0.10, 0), (0.13, 0.04), (0.13, 1.24), (0.21, 1.28), (0.24, 1.36), (0.21, 1.45), (0.1, 1.48)], 36)  # fmt: skip
        pegs.append(add(f"PEG_{i}", peg, "beech_z", base, (x, 0, 0)))
    rod = empty("ROD", base, (0, 0.5, 0.62))
    add(
        "rod",
        lathe("rod", [(0.07, -2.6), (0.07, 2.6)], 24),
        "beech_z",
        rod,
        rot=(0, math.pi / 2, 0),
    )
    for x in (-2.5, 2.5):
        add("rod_end", ball(), "red", rod, (x, 0, 0), scale=(0.13, 0.13, 0.13))
    pin = empty("PIN", base, (-2.5, -1.3, TOP - 0.1))
    add(
        "pin",
        lathe("pin", [(0.05, -0.05), (0.05, 0.35)], 16),
        "red",
        pin,
        rot=(math.pi / 2, 0, 0),
    )
    add("pin_knob", ball(), "red", pin, (0, -0.4, 0), scale=(0.12, 0.12, 0.12))
    return {"roll": roll, "base": base, "pegs": pegs, "rod": rod, "pin": pin}


def eye(name, parent, at, r, lid_mat):
    socket = empty(f"{name}_EYE", parent, at)
    add("eye_white", ball(), "white", socket, scale=(r, r, r))
    gaze = empty(f"{name}_GAZE", socket)
    pupil = add(
        "pupil",
        ball(),
        "black",
        gaze,
        (r * 0.74, 0, 0),
        scale=(r * 0.36, r * 0.5, r * 0.5),
    )
    add("spark", ball(), "white", pupil, (0.75, 0.35, 0.45), scale=(0.3, 0.22, 0.22))
    lid = empty(f"{name}_LID", socket)
    cap = shared(
        f"cap_{lid_mat}",
        lambda: lathe(f"cap_{lid_mat}", arc(1.07, 0.001, math.pi / 2, 14), 36, False),
    )
    add("cap", cap, lid_mat, lid, scale=(r, r, r))
    # The dark edge of the lid: this is the line of a closed eye.
    line = []
    for i in range(17):
        a = math.radians(-62 + 124 * i / 16)
        d = math.radians(16 + 10 * math.cos(a * 1.4))
        q = Vector((math.cos(a) * math.cos(d), math.sin(a), -math.cos(a) * math.sin(d)))
        q = Matrix.Rotation(math.radians(-90), 3, "Y") @ q.normalized()
        line.append(q * r * 1.08)
    stick("lash", line, r * 0.085, "black", lid)
    return gaze, lid


def figure(name, base):
    f = {"name": name}
    f["seat"] = seat = empty(f"{name}_SEAT", base, (st.HOME, 0, TOP))
    pad = rounded([(0.02, 0), (0.86, 0.0), (1.0, 0.17), (0.86, 0.34), (0.02, 0.34)], 6)
    add("cushion", shared("cushion", lambda: lathe("cushion", pad)), "red", seat)
    f["body"] = body = empty(f"{name}_BODY", seat, (0, 0, BODY_Z))
    f["belly"] = belly = empty(f"{name}_BELLY", body)
    robe = rounded([(0.02, 0), (0.74, 0.0), (0.92, 0.3), (0.80, 0.78), (0.52, 1.18), (0.34, 1.36), (0.02, 1.38)])  # fmt: skip
    add("robe", shared("robe", lambda: lathe("robe", robe)), "navy", belly)
    collar = [(0.30, 1.28), (0.40, 1.30), (0.42, 1.37), (0.30, 1.41)]
    add("collar", shared("collar", lambda: lathe("collar", collar)), "red", body)
    f["head"] = head = empty(f"{name}_HEAD", body, (0, 0, NECK_Z))
    cut = math.acos(CUT / HEAD_R)
    inner = HEAD_R - 0.09
    cut_in = math.acos(CUT / inner)
    bowl = [
        *reversed(arc(HEAD_R, cut, math.pi - 0.001, 30)),
        *arc(inner, cut_in, cut_in + 0.05, 1),
    ]
    add(
        "skull", shared("skull", lambda: lathe("skull", bowl, 64, False)), "ivory", head
    )
    inside = arc(inner, cut_in, math.pi - 0.001, 20)
    add(
        "inside",
        shared("inside", lambda: lathe("inside", inside, 48, False)),
        "beech_z",
        head,
    )
    hinge = (-HEAD_R * math.sin(cut) + 0.03, 0, CUT)
    f["lid"] = lid = empty(f"{name}_TOP", head, hinge)
    top = [*arc(HEAD_R, 0.001, cut, 16), *reversed(arc(inner, 0.001, cut_in, 12))]
    back = tuple(-c for c in hinge)
    add("top", shared("top", lambda: lathe("top", top, 64, False)), "ivory", lid, back)
    knot = (back[0], 0, back[2] + HEAD_R + 0.11)
    add("topknot", ball(), "black", lid, knot, scale=(0.17, 0.17, 0.17))
    band = (back[0], 0, back[2] + HEAD_R - 0.03)
    add("band", ball(), "red", lid, band, scale=(0.16, 0.16, 0.06))
    f["eyes"] = []
    f["brows"] = []
    f["cheeks"] = []
    for s in (1, -1):  # near the camera, far
        f["eyes"].append(
            eye(name, head, on_head(24 * s, 7, HEAD_R - 0.05), 0.185, "lid")
        )
        q = on_head(25 * s, 25, HEAD_R + 0.015)
        brow = empty(f"{name}_BROW", head, q)
        bar = [(0, -0.17, -0.015), (0.015, -0.08, 0.02), (0.02, 0, 0.03), (0.015, 0.08, 0.02), (0, 0.17, -0.015)]  # fmt: skip
        turn = Matrix.Rotation(math.radians(-25 * s), 3, "Z")
        stick("brow", [turn @ Vector(p) for p in bar], 0.034, "black", brow)
        f["brows"].append((brow, q, s))
        cheek = add("cheek", ball(), "blush", head, on_head(38 * s, -20, HEAD_R - 0.07))
        f["cheeks"].append((cheek, s))
        add(
            "ear",
            ball(),
            "ivory",
            head,
            on_head(95 * s, -2, HEAD_R),
            scale=(0.13, 0.07, 0.18),
        )
    add(
        "nose",
        ball(),
        "blush",
        head,
        on_head(0, -8, HEAD_R + 0.04),
        scale=(0.14, 0.11, 0.11),
    )
    f["mouth"] = mouth = empty(f"{name}_MOUTH", head, on_head(0, -36, HEAD_R - 0.045))
    mouth.rotation_euler = (0, math.radians(36), 0)
    add("mouth_hole", ball(), "mouth", mouth, scale=(0.09, 0.30, 0.34))
    add("tongue", ball(), "red", mouth, (0.045, 0, -0.17), scale=(0.07, 0.17, 0.12))
    add("teeth", ball(), "white", mouth, (0.05, 0, 0.24), scale=(0.06, 0.17, 0.06))
    f["smile"] = smile = empty(f"{name}_SMILE", head)
    line = [on_head(-20 + 40 * i / 12, -36 + 8 * (abs(i - 6) / 6) ** 2, HEAD_R + 0.005) for i in range(13)]  # fmt: skip
    stick("smile", line, 0.022, "black", smile)
    f["calm"] = calm = empty(f"{name}_CALM", head)
    line = [on_head(-9 + 18 * i / 8, -33, HEAD_R + 0.005) for i in range(9)]
    stick("calm", line, 0.022, "black", calm)
    f["arms"] = []
    bone = shared(
        "bone",
        lambda: lathe("bone", [(0.10, 0), (0.13, 0.12), (0.105, 0.9), (0.09, 1)], 24),
    )
    for s in (1, -1):
        parts = [
            add(f"{name}_UPPER", bone, "navy", base),
            add(f"{name}_FORE", bone, "navy", base),
            add(f"{name}_ELBOW", ball(), "navy", base, scale=(0.115,) * 3),
            add(f"{name}_HAND", ball(), "ivory", base, scale=(0.17, 0.17, 0.17)),
        ]
        add(
            "shoulder",
            ball(),
            "navy",
            body,
            (0.02, -0.55 * s, SHOULDER - 0.02),
            scale=(0.19,) * 3,
        )
        for o in parts[:2]:
            o.rotation_mode = "QUATERNION"
        f["arms"].append((parts, s))
    return f


def duck(base):
    d = {"root": empty("DUCK", base)}
    d["body"] = body = empty("DUCK_BODY", d["root"])
    shape = rounded([(0.02, -0.72), (0.30, -0.60), (0.52, -0.2), (0.50, 0.2), (0.30, 0.52), (0.10, 0.80), (0.02, 0.84)])  # fmt: skip
    egg = lathe("duck_body", shape, 48)
    add(
        "duck_body",
        egg,
        "yellow",
        body,
        (0.05, 0, 0.66),
        (0, math.radians(78), 0),
        (0.9, 0.85, 1),
    )
    for s in (-1, 1):
        add(
            "wing",
            ball(),
            "yellow",
            body,
            (0.12, 0.40 * s, 0.70),
            (0, 0.25, 0),
            (0.36, 0.09, 0.2),
        )
    d["head"] = head = empty("DUCK_HEAD", body, (-0.45, 0, 1.28))
    add("duck_skull", ball(), "yellow", head, scale=(0.38, 0.37, 0.37))
    d["beak"] = []
    for s in (1, -1):
        jaw = empty("DUCK_BEAK", head, (-0.30, 0, -0.05))
        add("beak", ball(), "red", jaw, (-0.18, 0, 0.03 * s), scale=(0.24, 0.15, 0.05))
        d["beak"].append((jaw, s))
    d["eyes"] = []
    for s in (1, -1):
        e = eye("DUCK", head, (-0.19, -0.25 * s, 0.14), 0.13, "yellow")
        e[0].parent.rotation_euler = (0, 0, math.pi + math.radians(56 * s))
        d["eyes"].append(e)
    d["wheels"] = []
    disc = lathe(
        "wheel",
        [(0.02, -0.06), (0.20, -0.06), (0.22, 0), (0.20, 0.06), (0.02, 0.06)],
        36,
    )
    for x in (-0.36, 0.42):
        for y in (-0.40, 0.40):
            hub = empty("WHEEL", d["root"], (x, y, 0.22))
            add("wheel", disc, "red", hub, rot=(math.pi / 2, 0, 0))
            for k in range(4):
                a = k * math.pi / 2
                loc = (
                    0.12 * math.cos(a),
                    0.062 * (1 if y > 0 else -1),
                    0.12 * math.sin(a),
                )
                add("dot", ball(), "ivory", hub, loc, scale=(0.028, 0.012, 0.028))
            d["wheels"].append(hub)
    return d


# --- one frame --------------------------------------------------------------

rad = math.radians


def rocker_matrix(b):
    """The runners roll on the table. In the dream the whole toy turns in the air."""
    a = st.tilt(b)
    r = rad(a)
    roll = Vector((-st.RADIUS * r, 0, st.RADIUS))
    if st.DREAM[0] < b < 10:
        u = st.smooth((b - 7.7) / 0.9) * (1 - st.smooth((b - 9.5) / 0.45) * 0)
        turn = Matrix.Rotation(-r, 3, "Y")
        pivot = Vector((0, 0, 2.3 - st.RADIUS))
        roll = roll.lerp(Vector((0, 0, 4.1)) - turn @ pivot, u)
    return roll, -r


def matrix(loc=(0, 0, 0), ry=0.0, rz=0.0, rx=0.0):
    return (
        Matrix.Translation(loc)
        @ Matrix.Rotation(rz, 4, "Z")
        @ Matrix.Rotation(ry, 4, "Y")
        @ Matrix.Rotation(rx, 4, "X")
    )


def bend(k, shoulder, target, side):
    """Two bones from the shoulder to the hand. The wood stretches a little if it must."""
    d = target - shoulder
    length = max(0.05, d.length)
    bone = max(ARM, length / 1.98)
    along = d / length
    pole = Vector((-0.35, -0.9 * side, -0.6))
    pole = (pole - along * pole.dot(along)).normalized()
    h = math.sqrt(max(0, bone**2 - (length / 2) ** 2))
    elbow = shoulder + along * length / 2 + pole * h
    upper, fore, joint, hand = k
    out = []
    for o, a, z in ((upper, shoulder, elbow), (fore, elbow, target)):
        out.append((o, a, (z - a).to_track_quat("Z", "Y"), (z - a).length))
    return out, (joint, elbow), (hand, target)


def animate_figure(k, f, p, b, fallen=None):
    """`fallen` is the matrix of the seat after the fall."""
    flip = math.pi if f["name"] == "COPY" else 0
    seat = matrix((p["x"], 0, TOP), rz=flip) if fallen is None else fallen
    k.put(f["seat"], "location", seat.translation)
    k.put(f["seat"], "rotation_euler", seat.to_euler())
    body = seat @ matrix((0, 0, BODY_Z), ry=rad(p["lean"]))
    k.put(f["body"], "rotation_euler", (0, rad(p["lean"]), 0))
    fat = 1 + 0.035 * p["breath"]
    k.put(f["belly"], "scale", (fat, fat, 1 + 0.012 * p["breath"]))
    k.put(f["head"], "location", (0, 0, NECK_Z + 0.025 * p["breath"]))
    k.put(f["head"], "rotation_euler", (0, rad(p["nod"]), -rad(p["turn"])))
    k.put(f["lid"], "rotation_euler", (0, -rad(100) * p["lid"], 0))
    side, up = p["look"]
    for gaze, lid in f["eyes"]:
        k.put(gaze, "rotation_euler", (0, -rad(up), -rad(side)))
        k.put(lid, "rotation_euler", (0, rad(90 - 112 * min(1.05, p["open"])), 0))
    for brow, q, s in f["brows"]:
        k.put(brow, "location", q + Vector((-0.02, 0, 1)) * (0.07 * p["brow"]))
        k.put(brow, "rotation_euler", (rad(18) * p["brow"] * s, 0, 0))
    for cheek, s in f["cheeks"]:
        c = p["puff"]
        r = 0.115 + 0.17 * c
        k.put(cheek, "scale", (r, r, r))
        k.put(
            cheek,
            "location",
            on_head(38 * s - 4 * c * s, -20 - 5 * c, HEAD_R - 0.07 + 0.02 * c),
        )
    m = p["mouth"]
    k.put(
        f["mouth"],
        "scale",
        (0.02 + min(1, m * 3), 0.02 + 0.45 * m + 0.35 * min(1, m * 3), 0.02 + 0.95 * m),
    )
    wide = 1 if m < 0.04 else 0.001
    s = p["smile"]
    small = 1 if p["puff"] < 0.1 else 0.98
    k.put(f["smile"], "scale", (wide * (1 if s > 0.5 else 0.001),) * 3)
    k.put(f["calm"], "scale", (wide * small * (1 if s <= 0.5 else 0.001),) * 3)

    def place(spot):
        space, q = spot
        if space == "body":
            return body @ Vector(q)
        i = int(space[-1])
        top = st.peg_height(i, b) + 1.48
        return Vector((st.PEG_X[i], 0, top)) + Vector(q)

    for (parts, s), hand in zip(f["arms"], (p["hand_near"], p["hand_far"])):
        a, z, u = hand
        near = s if fallen is None or True else s
        a, z = place(a), place(z)
        target = a.lerp(z, u) + Vector(
            (0, 0, 0.25 * math.sin(math.pi * u) * (a - z).length * 0.4)
        )
        shoulder = body @ Vector((0.02, -0.55 * near, SHOULDER))
        pole = near * (-1 if flip else 1)
        bones, (joint, elbow), (palm, spot) = bend(parts, shoulder, target, pole)
        for o, at, turn, length in bones:
            k.put(o, "location", at)
            k.put(o, "rotation_quaternion", turn)
            k.put(o, "scale", (1, 1, length))
        k.put(joint, "location", elbow)
        k.put(palm, "location", spot)
    return body


def fall(b):
    """The other one tips over the right edge and is gone."""
    d = b - st.EVENTS["copy_falls"]
    if d <= 0:
        return None
    sec = d * 240 / 70
    a = min(3.6, 3.4 * sec * sec * 1.4)
    edge = Vector((3.85, 0, TOP))
    m = (
        Matrix.Translation(edge)
        @ Matrix.Rotation(a, 4, "Y")
        @ Matrix.Translation(-edge)
    )
    late = max(0, sec - 0.45)
    drop = Vector((2.6 * late, 0, -4.9 * late * late * 1.6))
    return Matrix.Translation(drop) @ m @ matrix((2.5, 0, TOP), rz=math.pi)


def animate_duck(k, d, b, head_world, base_inv):
    e = st.EVENTS
    p = st.duck(b)
    k.show(d["root"], b >= 40)
    inside = base_inv @ head_world @ Vector((0.02, 0, -0.18))
    size, spin = 0.5, 0.0
    if b < e["duck_jumps"]:
        at = inside + Vector((0, 0, 0.55 * st.smooth((b - 40.6) / 0.5)))
        at.z += 0.05 * abs(math.sin(math.pi * 4 * b)) * (b > 41.1)
        turn = 65 * st.smooth((b - 40.5) / 0.4)
    elif b < e["duck_lands"]:
        u = (b - e["duck_jumps"]) / (e["duck_lands"] - e["duck_jumps"])
        a = inside + Vector((0, 0, 0.55))
        z = Vector((p["x"], 0, TOP))
        at = a.lerp(z, u) + Vector((0, 0, 7.2 * u * (1 - u)))
        size, spin, turn = (
            st.lerp(0.5, DUCK, st.smooth(u * 1.6)),
            2 * math.pi * st.smooth(u),
            65 * (1 - u),
        )
    else:
        at, size, turn = Vector((p["x"], 0, TOP)), DUCK, p["turn"]
    squash = 1 - 0.38 * math.exp(-14 * (b - e["duck_lands"])) * math.cos(50 * (b - e["duck_lands"])) if b >= e["duck_lands"] else 1  # fmt: skip
    k.put(d["root"], "location", at)
    k.put(d["root"], "rotation_euler", (0, spin, 0))
    k.put(
        d["root"],
        "scale",
        (size / math.sqrt(squash), size / math.sqrt(squash), size * squash),
    )
    k.put(d["head"], "rotation_euler", (0, -rad(p["nod"]), rad(turn)))
    for jaw, s in d["beak"]:
        k.put(jaw, "rotation_euler", (0, s * rad(4 + 20 * p["beak"]), 0))
    for _, lid in d["eyes"]:
        k.put(lid, "rotation_euler", (0, rad(90 - 118 * p["open"]), 0))
    for hub in d["wheels"]:
        k.put(hub, "rotation_euler", (0, p["x"] / (0.22 * DUCK), 0))


def animate_pegs(k, r, b):
    for i, o in enumerate(r["pegs"]):
        h = st.peg_height(i, b)
        at, turn = Vector((st.PEG_X[i], 0, h)), Vector((0, 0, 0))
        away = b - st.EVENTS["pull"][i] - 0.08
        if away > 0:
            # Thrown over the shoulder: it flies back and rolls on the table.
            s = away * 240 / 70
            u = min(1, s / 0.85)
            at += Vector((-1.0 + 1.6 * i, 5.0, 0)) * u + Vector(
                (0, 0, 5.2 * u * (1 - u) - (h + 0.0) * u)
            )
            at.z = max(at.z, 0.2 if u >= 1 else at.z)
            turn = Vector((-math.pi / 2 - 2 * math.pi, 0, 0.5 - i)) * u
        k.put(o, "location", at)
        k.put(o, "rotation_euler", turn)
        k.show(o, away < 0.3)


def camera_at(b, base):
    s = st.shot_at(b)
    u = (b - s.start) / (s.end - s.start)
    u = st.smooth((u - s.settle) / (1 - s.settle))
    pos, at = Vector(s.pos), Vector(s.at)
    if s.orbit:
        a = rad(st.lerp(*s.orbit, (b - s.start) / (s.end - s.start)))
        d = (pos - at).length
        pos = at + Vector((d * math.sin(a), -d * math.cos(a), pos.z - at.z))
    elif s.pos2:
        pos, at = pos.lerp(Vector(s.pos2), u), at.lerp(Vector(s.at2), u)
    look = (at - pos).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    m = Matrix.Translation(pos) @ look
    if s.bound:
        w = s.bound * st.smooth((b - s.start) / 1.2) * 0.85
        ride = Matrix.Identity(4).lerp(base, w)
        m = ride @ m
        at = ride @ at
    return m, (at - m.translation).length


def lights():
    out = {}
    for name, loc, size, color in (
        ("SUN", (-7, -7, 9), 2.6, (1.0, 0.82, 0.60)),
        ("SKY", (8, 6, 7), 6, (0.55, 0.72, 1.0)),
        ("FILL", (3, -14, 5), 8, (1.0, 0.90, 0.78)),
        ("MOON", (5, -4, 10), 2.2, (0.42, 0.60, 1.0)),
        ("WALL", (-6, 12, 12), 9, (1.0, 0.80, 0.58)),
        ("WALL_L", (-20, -4, 13), 9, (1.0, 0.80, 0.58)),
        ("WALL_R", (20, -4, 13), 9, (1.0, 0.80, 0.58)),
    ):
        d = bpy.data.lights.new(name, "AREA")
        d.size, d.color = size, color
        o = bpy.data.objects.new(name, d)
        bpy.context.scene.collection.objects.link(o)
        o.location = loc
        goal = {"WALL": (-6, 22, 5), "WALL_L": (-33, 4, 5), "WALL_R": (33, 4, 5)}
        goal = Vector(goal.get(name, (0, 0, 1.8)))
        o.rotation_euler = (goal - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        out[name] = d
    w = bpy.data.worlds.new("world")
    bpy.context.scene.world = w
    w.use_nodes = True
    back = w.node_tree.nodes["Background"]
    back.inputs[0].default_value = (0.16, 0.18, 0.24, 1)
    return out, back.inputs[1]


DAY = {
    "SUN": 2300,
    "SKY": 700,
    "FILL": 520,
    "MOON": 0,
    "WALL": 6500,
    "WALL_L": 5500,
    "WALL_R": 5500,
}
DARK = {
    "SUN": 30,
    "SKY": 420,
    "FILL": 30,
    "MOON": 2600,
    "WALL": 160,
    "WALL_L": 60,
    "WALL_R": 60,
}


def animate(t):
    k = Baker(t)
    window = workshop()
    curls = shavings()
    motes, mote_power = dust()
    puffs, source = breath(), {}
    r = rocker()
    hero, other = figure("HERO", r["base"]), figure("COPY", r["base"])
    bird = duck(r["base"])
    lamps, sky = lights()
    cam = bpy.data.cameras.new("CAMERA")
    cam.lens = 65
    cam.dof.use_dof = True
    cam.dof.aperture_fstop = 0.55
    eye_ = bpy.data.objects.new("CAMERA", cam)
    eye_.rotation_mode = "QUATERNION"
    sc = bpy.context.scene
    sc.collection.objects.link(eye_)
    sc.camera = eye_
    hidden = [o for o in other["seat"].children_recursive] + [
        o for a, _ in other["arms"] for o in a
    ]
    birds = bird["root"].children_recursive
    last = Vector((1, 0, 0, 0))
    for frame in range(1, t.end + 1):
        b = t.bar(frame)
        at, turn = rocker_matrix(b)
        k.put(r["roll"], "location", at)
        k.put(r["roll"], "rotation_euler", (0, turn, 0))
        base = matrix(at, ry=turn) @ Matrix.Translation((0, 0, -st.RADIUS))
        p = st.pose(b)
        body = animate_figure(k, hero, p, b)
        head = body @ matrix((0, 0, NECK_Z), ry=rad(p["nod"]), rz=-rad(p["turn"]))
        there = 18 <= b < 36
        gone = fall(b)
        animate_figure(k, other, st.copy_pose(b), b, gone)
        for o in hidden:
            k.show(o, there)
        animate_duck(k, bird, b, base @ head, base.inverted())
        for o in birds:
            k.show(o, b >= 40)
        animate_pegs(k, r, b)
        # The rod: the lower end of a leaning figure goes the other way.
        push = -0.42 * math.sin(rad(st.pose(b)["lean"])) if 18 <= b < 34.9 else 0
        late = max(0, (b - 34.9) * 240 / 70)
        k.put(r["rod"], "location", (push, 0.5, max(0.08, 0.62 - 4.9 * late * late)))
        for o in r["rod"].children:
            k.show(o, 18 <= b < 36)
        pull = st.smooth((b - 34.55) / 0.35)
        k.put(
            r["pin"],
            "location",
            (-2.5, -1.3 - 1.1 * pull, TOP - 0.1 - 1.3 * st.smooth((b - 34.9) / 0.25)),
        )
        for o in r["pin"].children:
            k.show(o, 18 <= b < 35.2)

        clock = st.dust_time(b)
        blow = max(0, clock - 50.6 - (b - 58)) if b > 58 else 0
        for i, (o, home, ph, speed) in enumerate(motes):
            c = clock * 0.55 * speed
            q = (
                home
                + Vector(
                    (
                        math.sin(c + ph[0]),
                        math.sin(c * 0.8 + ph[1]),
                        math.sin(c * 0.7 + ph[2]),
                    )
                )
                * 0.7
            )
            q.x += 0.25 * math.sin(math.pi * clock) + blow * 0.55 * speed
            q.x = (q.x + 7) % 14 - 7
            k.put(o, "location", q)
        now = max((e for e in st.EXHALES if e[0] <= b), default=None)
        if now and now not in source:
            face = base @ head
            source[now] = (
                face @ on_head(0, -32, HEAD_R + 0.1),
                face.to_3x3() @ Vector((1, 0, -0.25)),
            )
        for i, (o, spread, speed, late, size) in enumerate(puffs):
            u = (b - now[0] - late * 0.6) / 1.5 if now else -1
            on = 0 < u < 1 and i < 45 * now[1]
            if on:
                nose, way = source[now]
                far = (1 - (1 - u) ** 2.5) * speed * (1.6 + 2.6 * now[1])
                q = (
                    nose
                    + way * far
                    + Vector(spread) * 0.16 * far
                    + Vector((0, 0, 0.5 * u * u))
                )
                k.put(o, "location", q)
                r_ = size * min(1, u * 8) * (1 - u) ** 0.7
                k.put(o, "scale", (r_, r_, r_))
            else:
                k.put(o, "location", (0, 0, -3))
                k.put(o, "scale", (size, size, size))
            k.show(o, bool(on))
        gust = st.smooth((b - 58) / 1.1)
        for i, (o, home, ph, speed) in enumerate(curls):
            go = gust * speed * (2.2 + 0.4 * math.sin(i))
            hop = 0.5 * speed * math.sin(math.pi * min(1, gust)) if 58 < b < 59.2 else 0
            k.put(o, "location", home + Vector((go, 0.2 * go * math.sin(i * 2), hop)))
            k.put(o, "rotation_euler", (0, go / 0.2, ph))

        view, focus = camera_at(b, base)
        q = view.to_quaternion()
        if q.dot(last) < 0 if hasattr(last, "to_matrix") else False:
            q.negate()
        last = q
        k.put(eye_, "location", view.translation)
        k.put(eye_, "rotation_quaternion", q)
        k.put(cam, "dof.focus_distance", focus - 0.35)

        dark, fade = st.night(b), st.fade(b)
        for name, lamp in lamps.items():
            k.put(lamp, "energy", st.lerp(DAY[name], DARK[name], dark) * fade)
        k.put(
            sky.id_data,
            sky.path_from_id("default_value"),
            st.lerp(0.55, 0.14, dark) * fade,
        )
        k.put(
            window.id_data,
            window.path_from_id("default_value"),
            st.lerp(2.2, 0.10, dark) * fade,
        )
        k.put(
            mote_power.id_data,
            mote_power.path_from_id("default_value"),
            st.lerp(1.1, 2.6, dark) * fade,
        )
    k.write()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=70)
    ap.add_argument("--audio")
    ap.add_argument("--scale", type=int, default=100)
    ap.add_argument("--samples", type=int, default=24)
    ap.add_argument("--stills")
    ap.add_argument("--out", default=str(HERE / "out"))
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    bpy.ops.wm.read_factory_settings(use_empty=True)
    t = st.Timeline(bpm=a.bpm)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, t.end
    sc.render.fps = t.fps
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = a.scale
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.eevee.taa_render_samples = a.samples
    sc.eevee.use_raytracing = True
    materials()
    animate(t)

    if a.audio:
        ed = sc.sequence_editor_create()
        ed.strips.new_sound("song", str(Path(a.audio).resolve()), 1, 1)
        sc.render.use_sequencer = False

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sc.render.filepath = str(out / "frames" / "f_####")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "zen3d.blend"))
    for b in a.stills.split(",") if a.stills else []:
        sc.frame_set(t.frame(float(b)))
        sc.render.filepath = str(out / "stills" / f"bar_{float(b):05.2f}.png")
        bpy.ops.render.render(write_still=True)


main()
