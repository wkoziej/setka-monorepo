"""Blender side: matt cardboard, theatre lights, a real camera."""

import math

import bpy
from papier import BLACK, NIGHT, PAPER, SUN, WHITE
from scena import LENS, SENSOR

GLOW = {  # these give light or are painted sets: no shadow falls on them
    "SKY": (PAPER, 0.97),
    "NIGHTSKY": (NIGHT, 0.8),
    "STAR": (WHITE, 0.95),
    "SUNSKY": (SUN, 1.05),
    "LIGHT": (SUN, 1.15),
    "FIRE": (SUN, 1.6),
}


def rgba(hexa):
    out = []
    for i in (1, 3, 5):
        c = int(hexa[i : i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (*out, 1.0)


def board(name):
    """Printed cardboard: worn places, fibres and a fine grain on the whole picture."""
    m = bpy.data.materials.get(f"board_{name}")
    if m:
        return m
    hexa, power = GLOW.get(name, (name, None))
    m = bpy.data.materials.new(f"board_{name}")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    new, wire = nt.nodes.new, nt.links.new
    co = new("ShaderNodeTexCoord")

    def noise(source, scale, detail, lo, hi, out_lo, out_hi):
        n = new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = scale
        n.inputs["Detail"].default_value = detail
        r = new("ShaderNodeMapRange")
        for i, v in enumerate((lo, hi, out_lo, out_hi), 1):
            r.inputs[i].default_value = v
        wire(source, n.inputs["Vector"])
        wire(n.outputs[0], r.inputs[0])
        return r.outputs[0]

    aspect = new("ShaderNodeVectorMath")
    aspect.operation = "MULTIPLY"
    aspect.inputs[1].default_value = (16 / 9, 1, 1)
    wire(co.outputs["Window"], aspect.inputs[0])
    grain = noise(aspect.outputs[0], 230, 3, 0.3, 0.7, 0.9, 1.06)
    worn = noise(co.outputs["UV"], 18, 9, 0.63, 0.7, 0, 0.6 if name != BLACK else 0.45)
    mix = new("ShaderNodeMix")
    mix.data_type = "RGBA"
    a, b = [s for s in mix.inputs if s.type == "RGBA"]
    a.default_value, b.default_value = rgba(hexa), rgba(PAPER)
    wire(worn, mix.inputs[0])
    colour = next(s for s in mix.outputs if s.type == "RGBA")
    shade = new("ShaderNodeMix")
    shade.data_type = "RGBA"
    shade.blend_type = "MULTIPLY"
    shade.inputs[0].default_value = 1.0
    c, d = [s for s in shade.inputs if s.type == "RGBA"]
    wire(colour, c)
    wire(grain, d)
    colour = next(s for s in shade.outputs if s.type == "RGBA")
    if power:
        out = new("ShaderNodeEmission")
        out.inputs["Strength"].default_value = power
    else:
        out = new("ShaderNodeBsdfDiffuse")
        fibre = noise(co.outputs["UV"], 60, 4, 0.2, 0.8, 0, 1)
        bump = new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.12
        bump.inputs["Distance"].default_value = 0.01
        wire(fibre, bump.inputs["Height"])
        wire(bump.outputs[0], out.inputs["Normal"])
    wire(colour, out.inputs["Color"])
    wire(out.outputs[0], new("ShaderNodeOutputMaterial").inputs["Surface"])
    return m


def lamp(kind, name, **settings):
    data = bpy.data.lights.new(name, kind)
    for k, v in settings.items():
        setattr(data, k, v)
    o = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(o)
    return o


def stage(scale=100, samples=16):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = scale
    sc.render.image_settings.compression = 15
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = samples
    sc.world = bpy.data.worlds.new("World")
    sc.world.use_nodes = True
    data = bpy.data.cameras.new("Camera")
    data.lens, data.sensor_width = LENS, SENSOR
    data.clip_start, data.clip_end = 0.5, 200
    sc.camera = bpy.data.objects.new("Camera", data)
    sc.collection.objects.link(sc.camera)
    o = bpy.data.objects.new("theatre", bpy.data.meshes.new("theatre"))
    sc.collection.objects.link(o)
    key = lamp("SUN", "key", angle=math.radians(5))
    key.rotation_euler = (math.radians(62), 0, math.radians(-36))
    lamp("AREA", "room", shape="RECTANGLE", size=2.6, size_y=0.5)
    lamp("POINT", "kitchen", shadow_soft_size=0.2, color=(1.0, 0.76, 0.45))
    lamp("POINT", "bird", shadow_soft_size=0.15, color=(1.0, 0.86, 0.5))
    lamp("POINT", "window", shadow_soft_size=0.25, color=(1.0, 0.72, 0.25))
    lamp("POINT", "burner", shadow_soft_size=0.12, color=(1.0, 0.55, 0.15))
    lamp("POINT", "heart", shadow_soft_size=0.4, color=(1.0, 0.6, 0.5))
    return sc


def put(theatre, camera, lights):
    """One drawing: the mesh, the camera and the lights."""
    me = bpy.data.meshes.new("theatre")
    # Blender: x to the right, z up. The clip: y up, z towards the camera.
    me.from_pydata([(x, -z, y) for x, y, z in theatre.verts], [], theatre.faces)
    slots = {c: i for i, c in enumerate(dict.fromkeys(theatre.colors))}
    for c in slots:
        me.materials.append(board(c))
    me.polygons.foreach_set("material_index", [slots[c] for c in theatre.colors])
    uv = me.uv_layers.new(name="UVMap")
    index = [0] * len(me.loops)
    me.loops.foreach_get("vertex_index", index)
    uv.data.foreach_set("uv", [v for i in index for v in theatre.uvs[i]])
    o = bpy.data.objects["theatre"]
    old, o.data = o.data, me
    bpy.data.meshes.remove(old)

    sc = bpy.context.scene
    x, y, z = camera["at"]
    yaw, pitch, d = (
        math.radians(camera["yaw"]),
        math.radians(camera["pitch"]),
        camera["dist"],
    )
    cam = sc.camera
    cam.location = (
        x + d * math.sin(yaw) * math.cos(pitch),
        -z - d * math.cos(yaw) * math.cos(pitch),
        y + d * math.sin(pitch),
    )
    cam.rotation_euler = (math.pi / 2 - pitch, 0, yaw)
    cam.data.clip_start = max(0.1, d * 0.25)

    night = lights["night"]
    ob = bpy.data.objects

    def place(name, at, energy):
        ob[name].location = (at[0], -at[2], at[1])
        ob[name].data.energy = energy

    key = ob["key"].data
    key.energy = 1.45 if night else 2.9
    key.color = (0.78, 0.88, 1.0) if night else (1.0, 0.97, 0.9)
    fill = sc.world.node_tree.nodes["Background"].inputs
    fill[0].default_value = (0.86, 0.9, 1.0, 1) if night else (0.97, 0.97, 1.0, 1)
    fill[1].default_value = 0.42 if night else 0.48
    place("room", lights["room"], 30 if night else 16)
    ob["room"].data.color = (1.0, 0.8, 0.52) if night else (1.0, 0.95, 0.85)
    place("kitchen", lights["kitchen"], 11 if night else 3)
    place("bird", lights["bird"], 5 * lights["joy"])
    place("window", lights["window"], 7 * lights["blinds"])
    place("burner", lights["burner"], 22 * lights["fire"])
    place("heart", lights["heart"], 4)
