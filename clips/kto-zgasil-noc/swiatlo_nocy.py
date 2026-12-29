# ABOUTME: Light that a film can turn on and off: glowing materials of the library, lamps, sky and ground.
# ABOUTME: A glowing thing gets its power from the red channel of its object color: 0 = off, 1 = as built.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "obiekty"))
import zaplecze  # noqa: F401
import bpy
import numpy as np

import kit as k

AMBER, WAX = "#E9A64C", "#FFE5A1"


def dimmable(objects):
    """All materials of the objects glow with the power of the object color. One material is changed once."""
    for mat in {m for o in objects if o.type == "MESH" for m in o.data.materials}:
        if mat.get("dimmable"):
            continue
        mat["dimmable"] = True
        tree = mat.node_tree
        for node in list(tree.nodes):
            name = {"EMISSION": "Strength", "BSDF_PRINCIPLED": "Emission Strength"}.get(
                node.type
            )
            if not name:
                continue
            power = node.inputs[name]
            if not power.is_linked and power.default_value == 0:
                continue
            info = tree.nodes.new("ShaderNodeObjectInfo")
            red = tree.nodes.new("ShaderNodeSeparateColor")
            times = tree.nodes.new("ShaderNodeMath")
            times.operation = "MULTIPLY"
            tree.links.new(info.outputs["Color"], red.inputs[0])
            tree.links.new(red.outputs[0], times.inputs[0])
            if power.is_linked:
                tree.links.new(power.links[0].from_socket, times.inputs[1])
            else:
                times.inputs[1].default_value = power.default_value
            tree.links.new(times.outputs[0], power)


def family(root):
    return [o for o in [root, *root.children_recursive] if o.type == "MESH"]


def glow(meshes, power, last):
    """The glowing parts of the objects have the power(frame)."""
    dimmable(meshes)
    for o in meshes:
        k.move(o, "color", lambda i: (power(i), 1, 1, 1), None, last)


def point(name, power, last, parent=None, loc=(0, 0, 0), color=AMBER, size=0.5):
    """A lamp that shines to all sides. power(frame) in watts."""
    data = bpy.data.lights.new(name, "POINT")
    data.color, data.shadow_soft_size = k.rgba(color)[:3], size
    o = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(o)
    o.parent, o.location = parent, loc
    k.move(data, "energy", power, None, last)
    return o


def moon(power=0.25, color="#8AA4D8", rot=(48, 0, -40)):
    """Weak light from far away: the night has a shape."""
    data = bpy.data.lights.new("moon", "SUN")
    data.color, data.energy, data.angle = k.rgba(color)[:3], power, 0.1
    o = bpy.data.objects.new("moon", data)
    bpy.context.collection.objects.link(o)
    o.rotation_euler = [np.radians(q) for q in rot]
    return o


def daylight(power, last, things=()):
    """Sky, its light and the far color of the ground follow power(frame)."""
    tree = bpy.context.scene.world.node_tree
    for node in tree.nodes:
        if node.type == "BACKGROUND":
            full = node.inputs[1].default_value
            k.move(
                tree,
                f'nodes["{node.name}"].inputs[1].default_value',
                lambda i, q=full: q * power(i),
                None,
                last,
            )
    dimmable(things)
    for o in things:
        k.move(o, "color", lambda i: (power(i), 1, 1, 1), None, last)
