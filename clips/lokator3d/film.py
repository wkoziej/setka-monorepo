"""Render the 3D clip "Lokator" in Blender.

python3 film.py [--bpm 96] [--from 0] [--to 41] [--jobs 3] [--sheet 24] [--scale 100]
python3 film.py --bars 3.2,8.1,21  (only these moments, for a quick look)
"""

import argparse
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "lokator")]
from czas import BARS, DRAWINGS, Clock  # noqa: E402
from klip import blender  # noqa: E402

OUT = HERE / "out"


def render(a, numbers):
    """Runs in Blender: every `jobs`-th drawing, from number `worker`."""
    import bpy
    import swiatlo
    from scena import draw

    clock = Clock(a.bpm)
    sc = swiatlo.stage(a.scale, a.samples)
    for i in numbers[a.worker :: a.jobs]:
        start = time.time()
        theatre, camera, lights = draw(clock.bar(i), i)
        swiatlo.put(theatre, camera, lights)
        built = time.time()
        sc.render.filepath = str(a.frames / f"{i:05d}.png")
        bpy.ops.render.render(write_still=True)
        print(
            f"DRAWING {i} {len(theatre.verts)} vertices,"
            f" {built - start:.2f} s + {time.time() - built:.2f} s"
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=96)
    ap.add_argument("--from", dest="start", type=float, default=0)
    ap.add_argument("--to", dest="end", type=float, default=BARS)
    ap.add_argument("--bars", help="render only these bars, for example 3.2,8.1")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--worker", type=int, default=-1, help=argparse.SUPPRESS)
    ap.add_argument("--scale", type=int, default=100, help="percent of 1920x1080")
    ap.add_argument("--samples", type=int, default=16)
    ap.add_argument(
        "--sheet", type=int, default=0, help="number of drawings on the sheet"
    )
    ap.add_argument("--name", default="lokator3d")
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    a = ap.parse_args(args)
    a.frames = OUT / "klatki" / a.name
    clock = Clock(a.bpm)
    if a.bars:
        numbers = [clock.drawing(float(b)) for b in a.bars.split(",")]
    else:
        numbers = list(range(clock.drawing(a.start), clock.drawing(a.end)))
    if a.worker >= 0:
        return render(a, numbers)

    a.frames.mkdir(parents=True, exist_ok=True)
    for f in a.frames.glob("*.png"):
        f.unlink()
    command = [
        blender(),
        "-b",
        "--factory-startup",
        "--python-exit-code",
        "1",
        "-P",
        __file__,
    ]
    runs = []
    for i in range(a.jobs):
        log = a.frames / f"log{i}.txt"
        with log.open("w") as f:
            run = subprocess.Popen(
                [*command, "--", *args, "--worker", str(i)],
                stdout=f,
                stderr=subprocess.STDOUT,
            )
        runs.append((log, run))
    failed = [log for log, run in runs if run.wait()]
    if failed:
        sys.exit(failed[0].read_text()[-3000:])
    names = sorted(a.frames.glob("*.png"))
    if len(names) != len(set(numbers)):
        sys.exit(f"{len(names)} drawings, expected {len(set(numbers))}")

    ffmpeg = ["ffmpeg", "-y", "-loglevel", "error"]
    every = [
        "-pattern_type",
        "glob",
        "-framerate",
        str(DRAWINGS),
        "-i",
        str(a.frames / "*.png"),
    ]
    if not a.bars:
        film = OUT / f"{a.name}.mp4"
        code = (
            "-r 24 -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart".split()
        )
        subprocess.run([*ffmpeg, *every, *code, str(film)], check=True)
        print(film, f"{len(names) / DRAWINGS:.1f} s")
    count = len(names) if a.bars else a.sheet
    if count:
        step = 1 if a.bars else -(-len(names) // count)
        columns = min(4, count)
        tile = f"select=not(mod(n\\,{step})),scale=640:-1,tile={columns}x{-(-count // columns)}:padding=6"
        sheet = OUT / f"{a.name}_arkusz.png"
        subprocess.run(
            [*ffmpeg, *every, "-vf", tile, "-frames:v", "1", str(sheet)], check=True
        )
        print(sheet)


if __name__ == "__main__":
    main()
