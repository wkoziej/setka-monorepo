# ABOUTME: Builds a shot of the film or a study of a hero, saves the scene and renders one frame.
# ABOUTME: Usage: blender -b -P kadry.py -- <name> [--scale 100] [--samples 128] [--frame 1] [--out file.png]
import argparse
import importlib
import sys
import time
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit
import plan

FRAMES = ["olbrzym", "jezdziec", "dziecko"]  # studies of the heroes, 240 frames each


def build(name, samples=128, scale=100, engine="CYCLES"):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.preferences.addon_enable(module="cycles")
    kit.setup(samples, scale, engine)
    kit.air()
    if name in plan.BARS:
        look = importlib.import_module("ujecia").SHOTS[name]()
        bpy.context.scene.frame_end = plan.length(name)
    else:
        look = importlib.import_module(name).build()
    kit.brush(look["brush"])
    sc = bpy.context.scene
    sc["grain"] = look["grain"]
    return sc


def main():
    p = argparse.ArgumentParser()
    p.add_argument("name", choices=[*FRAMES, *plan.BARS])
    p.add_argument("--scale", type=int, default=100)
    p.add_argument("--samples", type=int, default=128)
    p.add_argument("--engine", choices=["CYCLES", "BLENDER_EEVEE"], default="CYCLES")
    p.add_argument("--frame", type=int, default=1)
    p.add_argument("--out", type=Path)
    a = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    out = (a.out or HERE / "out" / f"{a.name}.png").resolve()
    out.parent.mkdir(exist_ok=True)
    sc = build(a.name, a.samples, a.scale, a.engine)
    sc.render.filepath = str(out)
    sc.frame_set(a.frame)
    bpy.ops.wm.save_as_mainfile(filepath=str(out.with_suffix(".blend")), compress=True)
    start = time.time()
    bpy.ops.render.render(write_still=True)
    kit.grain(out, sc["grain"])
    print(f"RENDER {a.name} {time.time() - start:.1f} s")


if __name__ == "__main__":
    main()
