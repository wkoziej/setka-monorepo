# ABOUTME: Renders one shot of a film to pictures with film numbers. A stopped render goes on.
# ABOUTME: Usage: blender -b -P kadry.py -- <film folder> <shot> [--scale 100] [--samples 32] [--frames 1,50] [--out dir] [--blend file]
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import scena  # noqa: F401
import bpy
import kit
import rozklad


def build(shot, bars, function, samples, scale):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    kit.setup(samples, scale, "BLENDER_EEVEE")
    kit.air()
    look = function(bars * rozklad.BAR)
    kit.brush(look["brush"])
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, bars * rozklad.BAR
    sc["grain"] = look["grain"]
    return sc


def main():
    a = argparse.ArgumentParser()
    a.add_argument("film", type=Path)
    a.add_argument("shot")
    a.add_argument("--scale", type=int, default=100)
    a.add_argument("--samples", type=int, default=32)
    a.add_argument("--frames")
    a.add_argument("--out", type=Path)
    a.add_argument("--blend", type=Path)
    a = a.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    film = a.film.resolve()
    sys.path.insert(0, str(film))
    import fabula
    import sceny

    start = time.time()
    sc = build(a.shot, fabula.SHOTS[a.shot], getattr(sceny, a.shot), a.samples, a.scale)
    print(f"BUILT {a.shot} {time.time() - start:.1f} s", flush=True)
    if a.blend:
        bpy.ops.wm.save_as_mainfile(filepath=str(a.blend.resolve()), compress=True)
        return
    out = (a.out or film / "out" / "film" / "kadry").resolve()
    out.mkdir(parents=True, exist_ok=True)
    first = rozklad.spans(fabula.SHOTS)[a.shot][0]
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
