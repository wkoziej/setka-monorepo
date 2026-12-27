"""Puts one paper drawing into the Blender scene."""

import bpy
from build import link, rgba
from papier import PAPER


def ink(hexa):
    """Printed colour. The paper shows through in worn places. The wear stays on the piece."""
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

    worn = noise(co.outputs["UV"], 18, 9, 0.63, 0.7, 0, 0.6)
    grain = noise(aspect.outputs[0], 230, 3, 0.3, 0.7, 0.9, 1.06)
    mix = new("ShaderNodeMix")
    mix.data_type = "RGBA"
    colours = [s for s in mix.inputs if s.type == "RGBA"]
    colours[0].default_value, colours[1].default_value = rgba(hexa), rgba(PAPER)
    wire(worn, mix.inputs[0])
    em = new("ShaderNodeEmission")
    wire(next(s for s in mix.outputs if s.type == "RGBA"), em.inputs["Color"])
    wire(grain, em.inputs["Strength"])
    wire(em.outputs[0], new("ShaderNodeOutputMaterial").inputs["Surface"])
    return m


def scene(scale=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = scale
    sc.render.image_settings.compression = 15
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = 8
    data = bpy.data.cameras.new("Camera")
    data.type = "ORTHO"
    data.clip_end = 200
    sc.camera = link("Camera", data, None, z=100)
    link("paper", bpy.data.meshes.new("paper"), None)
    return sc


def show(paper, camera):
    me = bpy.data.meshes.new("paper")
    me.from_pydata(paper.verts, [], paper.faces)
    slots = {c: i for i, c in enumerate(dict.fromkeys(paper.colors))}
    for c in slots:
        me.materials.append(ink(c))
    me.polygons.foreach_set("material_index", [slots[c] for c in paper.colors])
    uv = me.uv_layers.new(name="UVMap")
    index = [0] * len(me.loops)
    me.loops.foreach_get("vertex_index", index)
    uv.data.foreach_set("uv", [v for i in index for v in paper.uvs[i]])
    o = bpy.data.objects["paper"]
    old, o.data = o.data, me
    bpy.data.meshes.remove(old)
    x, y, width = camera
    cam = bpy.context.scene.camera
    cam.location.xy = x, y
    cam.data.ortho_scale = width
