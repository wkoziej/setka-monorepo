# ABOUTME: Renders one shot of "Kto zgasil noc?" to pictures with film numbers. A stopped render goes on.
# ABOUTME: Usage: blender -b -P kadry_nocy.py -- <shot> [--scale 100] [--samples 32] [--frames 1,50] [--out dir] [--blend file]
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import noc
import plan_nocy as plan
import bpy
import kit


def build(shot, samples=32, scale=100):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    kit.setup(samples, scale, "BLENDER_EEVEE")
    kit.air()
    look = noc.SHOTS[shot]()
    kit.brush(look["brush"])
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, plan.length(shot)
    sc["grain"] = look["grain"]
    return sc


def main():
    a = argparse.ArgumentParser()
    a.add_argument("shot", choices=noc.SHOTS)
    a.add_argument("--scale", type=int, default=100)
    a.add_argument("--samples", type=int, default=32)
    a.add_argument("--frames")
    a.add_argument("--out", type=Path, default=HERE / "out" / "film")
    a.add_argument("--blend", type=Path)
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    start = time.time()
    sc = build(a.shot, a.samples, a.scale)
    print(f"BUILT {a.shot} {time.time() - start:.1f} s", flush=True)
    if a.blend:
        bpy.ops.wm.save_as_mainfile(filepath=str(a.blend.resolve()), compress=True)
        return
    out = a.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    first = plan.spans()[a.shot][0]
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
        kit.grain(part, sc["grain"])
        part.rename(done)
        print(f"FRAME {a.shot} {frame} {time.time() - start:.1f} s", flush=True)


if __name__ == "__main__":
    main()
