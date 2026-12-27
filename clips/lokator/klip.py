"""Render the clip "Lokator" in Blender.

python3 klip.py [--bpm 96] [--from 0] [--to 41] [--jobs 4] [--sheet 24]

Each drawing is built from zero as one mesh and rendered by Blender. The parts run at the
same time. ffmpeg joins the drawings. `--sheet N` also makes a sheet with N drawings.
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from czas import BARS, DRAWINGS, Clock  # noqa: E402

OUT = HERE / "out"
MAC = "/Applications/Blender.app/Contents/MacOS/Blender"


def blender():
    found = shutil.which("blender") or (MAC if os.path.exists(MAC) else None)
    if not found:
        sys.exit("Blender is not installed")
    return found


def render(a):
    """Runs in Blender: every `jobs`-th drawing, from number `worker`."""
    import bpy
    import rysunek
    from historia import draw

    clock = Clock(a.bpm)
    sc = rysunek.scene(a.scale)
    for i in range(clock.drawing(a.start) + a.worker, clock.drawing(a.end), a.jobs):
        paper, camera = draw(clock.bar(i), i)
        rysunek.show(paper, camera)
        sc.render.filepath = str(a.frames / f"{i:05d}.png")
        bpy.ops.render.render(write_still=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=96)
    ap.add_argument("--from", dest="start", type=float, default=0)
    ap.add_argument("--to", dest="end", type=float, default=BARS)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--worker", type=int, default=-1, help=argparse.SUPPRESS)
    ap.add_argument("--scale", type=int, default=100, help="percent of 1920x1080")
    ap.add_argument(
        "--sheet", type=int, default=0, help="number of drawings on the sheet"
    )
    ap.add_argument("--name", default="lokator")
    args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    a = ap.parse_args(args)
    a.frames = OUT / "klatki" / a.name
    if a.worker >= 0:
        return render(a)

    if a.frames.exists():
        for f in a.frames.glob("*.png"):
            f.unlink()
    a.frames.mkdir(parents=True, exist_ok=True)
    command = [
        blender(),
        "-b",
        "--factory-startup",
        "--python-exit-code",
        "1",
        "-P",
        __file__,
        "--",
        *args,
    ]
    logs = [a.frames / f"log{i}.txt" for i in range(a.jobs)]
    runs = []
    for i, log in enumerate(logs):
        with log.open("w") as f:
            run = subprocess.Popen(
                [*command, "--worker", str(i)], stdout=f, stderr=subprocess.STDOUT
            )
        runs.append((log, run))
    failed = [log for log, run in runs if run.wait()]
    if failed:
        sys.exit(failed[0].read_text()[-3000:])

    clock = Clock(a.bpm)
    first, last = clock.drawing(a.start), clock.drawing(a.end)
    count = len(list(a.frames.glob("*.png")))
    if count != last - first:
        sys.exit(f"{count} drawings, expected {last - first}")
    source = [
        "-framerate",
        str(DRAWINGS),
        "-start_number",
        str(first),
        "-i",
        str(a.frames / "%05d.png"),
    ]
    film = OUT / f"{a.name}.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            *source,
            "-r",
            "24",
            "-c:v",
            "libx264",
            "-crf",
            "17",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            str(film),
        ],
        check=True,
    )
    print(film, f"{count / DRAWINGS:.1f} s")
    if a.sheet:
        sheet = OUT / f"{a.name}_arkusz.png"
        rows = -(-a.sheet // 4)
        step = -(-count // a.sheet)
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                *source,
                "-vf",
                f"select=not(mod(n\\,{step})),scale=480:-1,tile=4x{rows}:padding=6",
                "-frames:v",
                "1",
                str(sheet),
            ],
            check=True,
        )
        print(sheet, f"every {step / DRAWINGS * a.bpm / 240:.3f} bar")


if __name__ == "__main__":
    main()
