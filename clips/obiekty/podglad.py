# ABOUTME: Preview of one object: front, three quarters, side and back on one sheet, and a .blend file.
# ABOUTME: Usage: blender -b --factory-startup --python-exit-code 1 -P podglad.py -- <name> [size of one view]
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import zaplecze  # noqa: F401
import bpy
import numpy as np

import kit as k

VIEWS = (0, 35, 90, 180)  # degrees


def build(name):
    """The object alone in an empty file. Returns its root."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    k.setup(16, 100, "BLENDER_EEVEE")
    root = importlib.import_module(name).figure()
    bpy.context.view_layer.update()
    return root


def is_world(name):
    return name.startswith("swiat_")


def bounds(root):
    """The lowest and the highest corner of all meshes below the root."""
    v = np.vstack([k.places(o) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]
                   for o in [root, *root.children_recursive] if o.type == "MESH"])  # fmt: skip
    return v.min(0), v.max(0)


def world_picture(module, out, name, size):
    """One wide picture of a world with its own sky, ground, light and camera."""
    module.mood()
    k.camera(*module.CAMERA)
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = size * 16 // 9, size
    bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{name}.blend"), compress=True)
    sc.render.filepath = str(out / "arkusz.png")
    bpy.ops.render.render(write_still=True)


def main():
    name, *size = sys.argv[sys.argv.index("--") + 1 :]
    size = int(size[0]) if size else 700
    out = HERE / "out" / name
    out.mkdir(parents=True, exist_ok=True)
    root = build(name)
    low, high = bounds(root)
    middle, s = (low + high) / 2, np.linalg.norm(high - low) / 4
    print(f"SIZE = ({', '.join(f'{q:.2f}' for q in high - low)})", flush=True)
    if is_world(name):
        world_picture(importlib.import_module(name), out, name, size)
        return
    k.sky(
        [(-0.4, "#8A7A66"), (0, "#B9A58E"), (0.05, "#A8A796"), (0.36, "#54686B")],
        fill="#8E9A92",
        fill_strength=0.35,
    )
    k.lamp(
        "key",
        tuple(middle + np.array((-4, -7, 5)) * s),
        tuple(middle),
        700 * s * s,
        "#FFEBCB",
        2 * s,
    )
    k.lamp(
        "rim",
        tuple(middle + np.array((6, 4, 3)) * s),
        tuple(middle),
        500 * s * s,
        "#A9D2DA",
        2 * s,
    )
    # VIEW: how many degrees the camera looks down, for an object whose top is important
    a = np.radians(getattr(importlib.import_module(name), "VIEW", 5))
    way = np.array((0, -6.8 * np.cos(a), 6.8 * np.sin(a)))
    k.camera(tuple(middle + way * s), tuple(middle), 55)
    sc = bpy.context.scene
    sc.render.resolution_x = sc.render.resolution_y = size
    bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{name}.blend"), compress=True)
    centre = np.array((middle[0], middle[1], 0))
    for view in VIEWS:
        a = np.radians(view)
        turned = np.array(
            (
                centre[0] * np.cos(a) - centre[1] * np.sin(a),
                centre[0] * np.sin(a) + centre[1] * np.cos(a),
                0,
            )
        )
        root.rotation_euler[2], root.location = a, centre - turned
        sc.render.filepath = str(out / f"{view:03}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
