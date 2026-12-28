"""Clay, milk and lamps: the Blender side of the clip "Nisza"."""

import math
from contextlib import contextmanager
from itertools import pairwise

import bmesh
import bpy
from mathutils import Matrix, Vector

from paleta import CITY, DARK, HEX

BONE, SKIN, CREASE = HEX["BONE"], HEX["SKIN"], HEX["CREASE"]


def rgba(hexa):
    out = []
    for i in (1, 3, 5):
        c = int(hexa[i : i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1.0)


# ---------------------------------------------------------------- materials


def material(name, make):
    m = bpy.data.materials.get(name)
    if not m:
        m = bpy.data.materials.new(name)
        m.use_nodes = True
        make(m.node_tree, m.node_tree.nodes["Principled BSDF"])
    return m


def clay(hexa, size=1.0, glow=0.0, dent=1.0):
    """Matt clay with dents, fine grain and slightly uneven colour."""

    def make(nt, bsdf):
        new, wire = nt.nodes.new, nt.links.new
        co = new("ShaderNodeTexCoord").outputs["Object"]

        def cloud(scale, detail):
            n = new("ShaderNodeTexNoise")
            n.inputs["Scale"].default_value = scale / size
            n.inputs["Detail"].default_value = detail
            wire(co, n.inputs["Vector"])
            return n.outputs[0]

        ramp = new("ShaderNodeValToRGB")
        col = rgba(hexa)
        ramp.color_ramp.elements[0].position = 0.3
        ramp.color_ramp.elements[1].position = 0.7
        ramp.color_ramp.elements[0].color = (*[c * 0.72 for c in col[:3]], 1)
        ramp.color_ramp.elements[1].color = (*[min(1, c * 1.12) for c in col[:3]], 1)
        wire(cloud(1.6, 3), ramp.inputs[0])
        wire(ramp.outputs[0], bsdf.inputs["Base Color"])
        normal = None
        for scale, detail, strength, distance in (
            (3.0, 1, 0.55, 0.09),
            (38.0, 4, 0.3, 0.012),
        ):
            bump = new("ShaderNodeBump")
            bump.inputs["Strength"].default_value = strength
            bump.inputs["Distance"].default_value = distance * size * dent
            wire(cloud(scale, detail), bump.inputs["Height"])
            if normal:
                wire(normal, bump.inputs["Normal"])
            normal = bump.outputs[0]
        wire(normal, bsdf.inputs["Normal"])
        bsdf.inputs["Roughness"].default_value = 0.72
        bsdf.inputs["Specular IOR Level"].default_value = 0.3
        if glow:
            wire(ramp.outputs[0], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = glow

    # Blender reads digits after the last dot as a copy number and fails if there are too many.
    return material(f"{hexa} {size:.2f} {glow:.2f} {dent:.2f} clay", make)


def milk(power, seen_power=0.42):
    """Thick light: bright in the middle, warm at the edge, wet on the surface."""

    def make(nt, bsdf):
        new, wire = nt.nodes.new, nt.links.new
        facing = new("ShaderNodeLayerWeight")
        facing.inputs["Blend"].default_value = 0.45
        ramp = new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color = rgba("#FFE9BE")
        ramp.color_ramp.elements[1].color = rgba("#C39360")
        wire(facing.outputs["Facing"], ramp.inputs[0])
        wire(ramp.outputs[0], bsdf.inputs["Emission Color"])
        # The camera sees soft milk. The things around it get the full light.
        seen = new("ShaderNodeMapRange")
        seen.inputs["To Min"].default_value = power
        seen.inputs["To Max"].default_value = seen_power
        wire(new("ShaderNodeLightPath").outputs["Is Camera Ray"], seen.inputs["Value"])
        wire(seen.outputs[0], bsdf.inputs["Emission Strength"])
        bsdf.inputs["Base Color"].default_value = rgba("#CDB993")
        bsdf.inputs["Subsurface Weight"].default_value = 0.6
        bsdf.inputs["Subsurface Scale"].default_value = 0.3
        bsdf.inputs["Roughness"].default_value = 0.14
        bsdf.inputs["Coat Weight"].default_value = 0.6

    return material(f"milk {power} {seen_power}", make)


def tea(hexa):
    def make(_, bsdf):
        bsdf.inputs["Base Color"].default_value = rgba(hexa)
        bsdf.inputs["Roughness"].default_value = 0.08
        bsdf.inputs["Coat Weight"].default_value = 1.0
        bsdf.inputs["Subsurface Weight"].default_value = 0.4
        bsdf.inputs["Subsurface Scale"].default_value = 0.2

    return material("tea", make)


def lamp_glass(hexa, power):
    def make(_, bsdf):
        bsdf.inputs["Base Color"].default_value = rgba(hexa)
        bsdf.inputs["Emission Color"].default_value = rgba(hexa)
        bsdf.inputs["Emission Strength"].default_value = power

    return material(f"lamp {hexa} {power}", make)


def window(i):
    """Three groups of windows. The film changes their power with the beat."""
    return lamp_glass(HEX["WINDOW"], 3.0 + i / 100)


def eye_glass():
    def make(_, bsdf):
        bsdf.inputs["Base Color"].default_value = rgba(DARK)
        bsdf.inputs["Roughness"].default_value = 0.08

    return material("eye", make)


# ---------------------------------------------------------------- shapes


def press(balls, fine=4):
    bm = bmesh.new()
    for b in balls:
        for c, r in spots(b):
            m = Matrix.Translation(c) @ Matrix.Diagonal((*r, 1))
            bmesh.ops.create_icosphere(bm, subdivisions=fine, radius=1, matrix=m)
    return bm


def spots(b):
    if len(b) == 2:
        return [(Vector(b[0]), b[1] if isinstance(b[1], tuple) else (b[1],) * 3)]
    p, q = Vector(b[0]), Vector(b[1])
    n = max(2, int((q - p).length / (min(b[2:]) * 0.25)) + 1)
    return [
        (p.lerp(q, i / (n - 1)), (b[2] + (b[3] - b[2]) * i / (n - 1),) * 3)
        for i in range(n)
    ]


class Set:
    """One scene. Everything that is made here belongs to it."""

    def __init__(self, name, sky, power=0.5):
        self.sc = sc = bpy.data.scenes.new(name)
        self.parent = None
        sc.render.engine = "BLENDER_EEVEE"
        sc.eevee.use_raytracing = True
        sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
        sc.render.image_settings.compression = 15
        sc.view_settings.view_transform = "AgX"
        sc.view_settings.look = "AgX - Medium High Contrast"
        sc.world = bpy.data.worlds.new(name)
        sc.world.use_nodes = True
        back = sc.world.node_tree.nodes["Background"]
        back.inputs[0].default_value = rgba(sky)
        back.inputs[1].default_value = power
        cam = bpy.data.cameras.new("camera")
        cam.dof.use_dof = True
        sc.camera = self.add("camera", cam)

    def add(self, name, data, mat=None, at=None):
        o = bpy.data.objects.new(name, data)
        if mat:
            data.materials.append(mat)
        o.parent = self.parent
        if at is not None:
            o.matrix_basis = at
        self.sc.collection.objects.link(o)
        return o

    @contextmanager
    def group(self, name):
        """Everything that is made inside moves together with the group."""
        before = self.parent
        self.parent = o = self.add(name, None)
        yield o
        self.parent = before

    def mesh(self, name, bm, mat, at=None):
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        me.shade_smooth()
        return self.add(name, me, mat, at)

    def lump(self, name, balls, mat, at=None, voxel=0.06, soft=12):
        """Balls and sausages pressed into one piece of clay.

        A ball is (centre, radius or radii). A sausage is (start, end, radius, radius).
        """
        bm = press(balls)
        o = self.mesh(name, bm, mat, at)
        re = o.modifiers.new("press", "REMESH")
        re.mode, re.voxel_size, re.use_smooth_shade = "VOXEL", voxel, True
        sm = o.modifiers.new("soft", "SMOOTH")
        sm.factor, sm.iterations = 0.5, soft
        return o

    def lathe(self, name, profile, mat, at=None, n=96):
        """Turn (x, radius) points around the X axis."""
        bm = bmesh.new()
        rings = [
            [
                bm.verts.new((x, r * math.cos(k), r * math.sin(k)))
                for k in (math.tau * i / n for i in range(n))
            ]
            for x, r in profile
        ]
        for a, b in pairwise(rings):
            for i in range(n):
                bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return self.mesh(name, bm, mat, at)

    def wire(self, name, pts, r, mat, at=None, closed=False):
        cu = bpy.data.curves.new(name, "CURVE")
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", r, 8
        cu.use_fill_caps = True
        sp = cu.splines.new("NURBS")
        sp.points.add(len(pts) - 1)
        for p, q in zip(sp.points, pts, strict=True):
            p.co = (*q, 1)
        sp.use_cyclic_u, sp.use_endpoint_u, sp.order_u = closed, not closed, 3
        sp.resolution_u = 12
        return self.add(name, cu, mat, at)

    def house(self, rnd, at, w, h, size=1.0, hexa=None):
        """A crooked block with warm windows: one mesh. Its foot is at z = 0."""
        lean, twist = rnd.uniform(-0.14, 0.14), rnd.uniform(-0.2, 0.2)
        top, d = rnd.uniform(0.75, 1.2), w * rnd.uniform(0.8, 1.1)
        hexa = hexa or rnd.choice(CITY)

        def warp(p):
            t = p.z / h
            k = 1 + (top - 1) * t
            q = Matrix.Rotation(twist * t, 3, "Z") @ Vector((p.x * k, p.y * k, p.z))
            return q + Vector((lean * h * t * t, 0, 0))

        bm = bmesh.new()

        def paint(number, made):
            for f in {f for v in made["verts"] for f in v.link_faces}:
                f.material_index = number

        m = Matrix.Translation((0, 0, h / 2)) @ Matrix.Diagonal((w, d, h, 1))
        bmesh.ops.create_cube(bm, size=1, matrix=m)
        bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=5, use_grid_fill=True)
        for v in bm.verts:
            v.co = warp(v.co)
        if rnd.random() < 0.65:
            tall = w * rnd.uniform(0.8, 1.4)
            m = Matrix.Translation(warp(Vector((0, 0, h))) + Vector((0, 0, tall / 2)))
            r = w * top * 0.72
            made = bmesh.ops.create_cone(
                bm,
                cap_ends=True,
                segments=20,
                radius1=r,
                radius2=r * 0.05,
                depth=tall,
                matrix=m,
            )
            paint(1, made)
        cols, rows = max(2, round(w / (0.42 * size))), max(2, round(h / (0.55 * size)))
        for i in range(cols):
            for j in range(rows):
                if rnd.random() < 0.45:
                    continue
                x = w * ((i + 0.5) / cols - 0.5) * 0.85
                p = warp(Vector((x, -d / 2, h * (j + 0.6) / (rows + 0.3))))
                m = Matrix.Translation(p) @ Matrix.Diagonal(
                    (w * 0.3 / cols, 0.05 * size, 0.13 * size, 1)
                )
                made = bmesh.ops.create_icosphere(
                    bm, subdivisions=2, radius=1, matrix=m
                )
                paint(2 + rnd.randrange(3), made)
        o = self.mesh("house", bm, clay(hexa, size), at)
        o.data.materials.append(clay(rnd.choice([c for c in CITY if c != hexa]), size))
        for i in range(3):
            o.data.materials.append(window(i))
        be = o.modifiers.new("round", "BEVEL")
        be.width, be.segments, be.angle_limit = w * 0.07, 3, 0.9
        be.limit_method = "ANGLE"
        return o

    def bake(self):
        """Apply the modifiers once. Without this Blender does it again for each drawing."""
        layer = self.sc.view_layers[0]
        layer.update()
        graph = layer.depsgraph
        ready = [
            (
                o,
                bpy.data.meshes.new_from_object(
                    o.evaluated_get(graph), depsgraph=graph
                ),
            )
            for o in self.sc.objects
            if o.type in {"MESH", "CURVE"} and (o.modifiers or o.type == "CURVE")
        ]
        for o, me in ready:
            if o.type == "CURVE":
                new = bpy.data.objects.new(o.name, me)
                new.parent, new.matrix_basis = o.parent, o.matrix_basis.copy()
                self.sc.collection.objects.link(new)
                bpy.data.objects.remove(o)
            else:
                o.modifiers.clear()
                o.data = me

    def light(self, kind, at, to, power, hexa, size=1.0):
        li = bpy.data.lights.new("light", kind)
        li.energy, li.color = power, rgba(hexa)[:3]
        if kind == "AREA":
            li.size = size
        elif kind == "SUN":
            li.angle = size
        else:
            li.shadow_soft_size = size
        return self.add("light", li, at=aimed(at, to))

    def look(self, at, to, lens, focus=None, fstop=2.0):
        cam = self.sc.camera
        cam.data.lens, cam.data.dof.aperture_fstop = lens, fstop
        cam.data.dof.focus_distance = (Vector(focus or to) - Vector(at)).length
        cam.matrix_basis = aimed(at, to)


def aimed(at, to):
    """A place and a turn for a camera or a lamp."""
    turn = (Vector(to) - Vector(at)).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    return Matrix.Translation(at) @ turn


def move(x, y, z):
    return Matrix.Translation((x, y, z))


def finger(s, at, size=1.0, voxel=0.06, sleeve=6.0):
    """The pointing hand, seen from the palm side (-Y). The finger ends at z = 9."""
    dent = 0.6 * at.to_scale().x  # a small hand needs small dents
    skin, line = clay(SKIN, size, 0.0, dent), clay(CREASE, size)
    s.lump(
        "palm",
        [
            ((1.5, 0.35, -0.7), (2.5, 0.95, 2.0)),
            ((1.2, 0.3, -3.4), (1.3, 0.3, -1.5), 1.35, 1.6),
        ],
        skin,
        at,
        voxel,
        10,
    )
    s.lump(
        "finger",
        [
            ((0, 0.1, -0.4), (0.05, 0, 3.6), 0.95, 0.88),
            ((0.05, 0, 3.6), (0.1, 0, 6.2), 0.9, 0.82),
            ((0.1, 0, 6.2), (0.1, 0, 8.2), 0.84, 0.72),
        ],
        skin,
        at,
        voxel,
        8,
    )
    for x, top, w in ((1.5, 1.75, 0.72), (2.75, 1.45, 0.68), (3.8, 0.95, 0.58)):
        s.lump(
            "folded",
            [
                ((x, 0.2, top - 0.5), (x, -0.75, top - 0.35), w, w),
                ((x, -0.75, top - 0.35), (x - 0.1, -0.85, -0.9), w, w * 0.88),
            ],
            skin,
            at,
            voxel,
            6,
        )
    s.lump(
        "thumb",
        [
            ((-0.7, -0.2, -2.3), (-0.2, -1.2, -1.0), 0.85, 0.72),
            ((-0.2, -1.2, -1.0), (2.1, -1.9, -0.25), 0.7, 0.56),
        ],
        skin,
        at,
        voxel,
        8,
    )
    s.lump(
        "nail",
        [((2.15, -2.38, -0.1), (0.42, 0.12, 0.33))],
        clay(BONE, size),
        at,
        0.03,
        3,
    )
    cuff = (
        at
        @ Matrix.Translation((1.2, 0.3, -5.6))
        @ Matrix.Rotation(-math.pi / 2, 4, "Y")
    )
    s.lathe(
        "sleeve",
        [(-sleeve, 2.3), (1.7, 2.1), (1.7, 1.5)],
        clay(HEX["PLUM"], size),
        cuff,
    )
    s.lathe(
        "cuff",
        [(1.2, 1.5), (1.2, 2.3), (1.4, 2.42), (2.2, 2.42), (2.4, 2.3), (2.4, 1.4)],
        clay(BONE, size),
        cuff,
    )

    def skin_y(x, z):
        k = 0.88 - 0.1 * max(0, z - 3.6) / 4.6
        return -math.sqrt(max(0.0, k * k - (x - 0.1) ** 2))

    for z in (3.35, 3.6, 6.0):
        pts = [
            (x, skin_y(x, z), z + 0.12 * (x - 0.1) ** 2)
            for x in (-0.55 + 0.13 * i for i in range(11))
        ]
        s.wire("crease", pts, 0.03, line, at)

    # The finger print: crooked loops, not a target. The drop cannot stop looking at them.
    def groove(name, points, closed):
        spots = []
        for x, z in points:
            w = 0.79 if z < 8.0 else 0.79 - 0.22 * (z - 8.0) ** 2
            spots.append((x, -math.sqrt(max(0.01, w * w - (x - 0.1) ** 2)) + 0.03, z))
        s.wire(name, spots, 0.022, line, at, closed=closed)

    for i in range(1, 5):
        q = 0.02 + i * 0.105
        loop = []
        for k in (math.tau * j / 32 for j in range(32)):
            r = q * (
                1 + 0.13 * math.sin(2 * k + 0.8 * i) + 0.08 * math.sin(3 * k + 1.7)
            )
            loop.append(
                (
                    0.16 - 0.035 * i + r * math.cos(k),
                    7.9 - 0.05 * i + 1.3 * r * math.sin(k),
                )
            )
        groove("print", loop, True)
    for i in range(3):
        xs = [-0.42 + 0.095 * j for j in range(12)]
        groove(
            "print",
            [
                (x, 6.98 - 0.15 * i + (0.2 - 0.05 * i) * math.sin(3 * x + 0.9))
                for x in xs
            ],
            False,
        )


class Drop:
    """The hero. It has no shape of its own: `pose` builds it again for each drawing."""

    def __init__(self, s, power=1.6, seen=0.55, voxel=0.045, soft=16, lamp=60.0):
        self.o = s.lump(
            "drop", [((0, 0, 0), 0.5)], milk(power, seen), voxel=voxel, soft=soft
        )
        self.beads = [
            s.lump("eye", [((0, 0, 0), 1.0)], eye_glass(), voxel=0.12, soft=2)
            for _ in "ab"
        ]
        self.lamp = s.light("POINT", (0, 0, 0), (0, 0, -1), lamp, "#FFE2AE", 0.4)
        self.power = lamp

    def hide(self, hidden=True):
        for o in (self.o, *self.beads, self.lamp):
            o.hide_render = hidden

    def pose(self, balls, centre, look, r=0.1, gap=0.2, shut=0.0, at=None, up=None):
        """`centre` is inside the head. `look` is where the face turns. `shut` closes the eyes."""
        at = at or Matrix()
        self.hide(False)
        bm = press(balls, 3)
        bm.to_mesh(self.o.data)
        bm.free()
        self.o.matrix_basis = at
        parts = [x for b in balls for x in spots(b)]
        shut = shut if isinstance(shut, tuple) else (shut, shut)
        look = Vector(look).normalized()
        up = up or Vector((0, 0, 1))
        side = look.cross(up).normalized()
        for s, bead, lid in zip((-1, 1), self.beads, shut, strict=True):
            start = Vector(centre) + side * s * gap
            spot, out = skin(start, look, parts)
            m = Matrix.Translation(spot) @ upright(out, up)
            bead.matrix_basis = (
                at
                @ m
                @ Matrix.Diagonal((r, r * 0.4, r * max(0.12, 1.25 * (1 - lid)), 1))
            )
        size = max(max(q) for _, q in parts)
        self.lamp.matrix_basis = Matrix.Translation(
            at @ (Vector(centre) + look * size * 1.3 + up * size)
        )


def upright(out, up):
    """The axes of an eye: y goes out of the skin, z goes up."""
    x = out.cross(up).normalized()
    return Matrix((x, out, x.cross(out))).transposed().to_4x4()


def skin(start, look, parts):
    """The last point where the ray leaves the balls, and the direction out of the skin."""
    best, out = 0.0, look
    for c, r in parts:
        p = Vector([(start[i] - c[i]) / r[i] for i in range(3)])
        d = Vector([look[i] / r[i] for i in range(3)])
        a, b, e = d.dot(d), p.dot(d), p.dot(p) - 1
        root = b * b - a * e
        if e < 0 and (k := (-b + math.sqrt(root)) / a) > best:
            best = k
            hit = p + d * k
            out = Vector([hit[i] / r[i] for i in range(3)]).normalized()
    return start + look * best, out
