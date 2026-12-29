# ABOUTME: Renders one shot of a clip to numbered pictures. A stopped render goes on.
# ABOUTME: Usage: blender -b -P zdjecia.py -- <film> <shot> [--scale 100] [--samples 32] [--frames 1,50] [--out dir] [--blend file]
import argparse
import importlib
import json
import sys
import time
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import filmy
import rzezba  # noqa: F401
import kit
from bpy_extras.object_utils import world_to_camera_view

MODULES = {"jezdziec": "jazda_glowy"}  # the name "jezdziec" belongs to the hero


def build(film, shot, samples=32, scale=100):
    """The scene of a shot. For "okulary" also the pictures in the glasses: [empty, corners]."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    kit.setup(samples, scale, "BLENDER_EEVEE")
    bpy.context.view_layer.aovs.add().name = "lens"
    kit.air()
    look = importlib.import_module(MODULES.get(film, film)).SHOTS[shot]()
    look, screens = look if isinstance(look, tuple) else (look, [])
    kit.brush(look["brush"])
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, filmy.rendered(film, shot)
    sc["grain"] = look["grain"]
    return sc, screens


def write_mask(sc, folder):
    """The compositor also writes the pass "lens": where the glasses are."""
    tree = sc.compositing_node_group
    layers = next(n for n in tree.nodes if n.type == "R_LAYERS")
    out = tree.nodes.new("CompositorNodeOutputFile")
    out.format.media_type = "IMAGE"
    out.format.file_format, out.format.color_mode = "PNG", "RGB"
    out.file_output_items.new("RGBA", "mask")
    out.save_as_render = False
    out.directory, out.file_name = str(folder), "part_"
    tree.links.new(layers.outputs["lens"], out.inputs[0])


def corners(sc, screens):
    """Places of the pictures in the glasses, in parts of the picture: x to the right, y down."""
    from mathutils import Vector

    out = []
    for parent, points in screens:
        seen = [
            world_to_camera_view(sc, sc.camera, parent.matrix_world @ Vector(q))
            for q in points
        ]
        out.append([(v.x, 1 - v.y) for v in seen])
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("film", choices=filmy.FILMS)
    a.add_argument("shot")
    a.add_argument("--scale", type=int, default=100)
    a.add_argument("--samples", type=int, default=32)
    a.add_argument("--frames")
    a.add_argument("--out", type=Path)
    a.add_argument("--blend", type=Path)
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    start = time.time()
    sc, screens = build(a.film, a.shot, a.samples, a.scale)
    print(f"BUILT {a.shot} {time.time() - start:.1f} s", flush=True)
    if a.blend:
        bpy.ops.wm.save_as_mainfile(filepath=str(a.blend.resolve()), compress=True)
        return
    out = (a.out or HERE / "out" / a.film).resolve() / (a.shot if screens else "")
    out.mkdir(parents=True, exist_ok=True)
    first = 1 if screens else filmy.spans(a.film)[a.shot][0]
    if screens:
        write_mask(sc, out)
    frames = map(int, a.frames.split(",")) if a.frames else range(1, sc.frame_end + 1)
    for frame in frames:
        done = out / f"{first + frame - 1:04}.png"
        if done.exists():
            continue
        start = time.time()
        part = out / f"part_{a.shot}.png"
        sc.frame_set(frame)
        sc.render.filepath = str(part)
        bpy.ops.render.render(write_still=True)
        if screens:
            mask = next(q for q in out.glob("part_*mask*.png"))
            mask.rename(out / f"mask_{frame:04}.png")
            (out / f"{frame:04}.json").write_text(json.dumps(corners(sc, screens)))
        else:
            kit.grain(part, sc["grain"])
        part.rename(done)
        print(f"FRAME {a.shot} {frame} {time.time() - start:.1f} s", flush=True)


if __name__ == "__main__":
    main()
