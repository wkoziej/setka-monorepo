# ABOUTME: Renders one shot of the film to numbered pictures, with brush strokes and paper grain.
# ABOUTME: Usage: blender -b -P film.py -- <shot> [--scale 100] [--samples 32] [--first 1] [--last n] [--out dir]
import argparse
import sys
import time
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kadry
import kit
import plan


def main():
    p = argparse.ArgumentParser()
    p.add_argument("name", choices=plan.BARS)
    p.add_argument("--scale", type=int, default=100)
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--first", type=int, default=1)
    p.add_argument("--last", type=int)
    p.add_argument("--out", type=Path, default=HERE / "out" / "klatki")
    a = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    a.out = a.out.resolve()
    a.out.mkdir(parents=True, exist_ok=True)
    sc = kadry.build(a.name, a.samples, a.scale, "BLENDER_EEVEE")
    begin = plan.SPANS[a.name][0]
    for frame in range(a.first, (a.last or plan.length(a.name)) + 1):
        done = a.out / f"{begin + frame - 1:04}.png"
        if done.exists():
            continue  # a stopped render goes on from its last picture
        start = time.time()
        part = a.out / f"part_{a.name}.png"
        sc.frame_set(frame)
        sc.render.filepath = str(part)
        bpy.ops.render.render(write_still=True)
        kit.grain(part, sc["grain"])
        part.rename(done)
        print(f"FRAME {a.name} {frame} {time.time() - start:.1f} s", flush=True)


if __name__ == "__main__":
    main()
