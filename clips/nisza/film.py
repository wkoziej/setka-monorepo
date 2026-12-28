"""Render the clip "Nisza" in Blender.

python3 film.py [--from 0] [--to 62.5] [--jobs 2] [--scale 100] [--samples 32] [--every 1]
python3 film.py --bars 3.2,8.1,21 --sheet 3   (only these moments, for a quick look)

Finished drawings stay in the folder and are not rendered again. Remove the folder to start again.
The lyrics are stored in the .blend file as a text block. They are never rendered.
"""

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import czas  # noqa: E402

MAC = "/Applications/Blender.app/Contents/MacOS/Blender"


def blender():
    return shutil.which("blender") or MAC


def numbers(a):
    if a.bars:
        return [round(float(t) * czas.SECONDS * czas.FPS) for t in a.bars.split(",")]
    first, last = (round(t * czas.SECONDS * czas.FPS) for t in (a.start, a.end))
    return list(range(first, min(last, czas.FRAMES), a.every))


def build(names):
    import bpy

    from sceny import SETS

    bpy.ops.wm.read_factory_settings(use_empty=True)
    empty = bpy.context.scene
    sets = {n: SETS[n]() for n in names}
    bpy.data.scenes.remove(empty)
    bpy.data.texts.new("tekst.txt").write((HERE / "tekst.txt").read_text())
    return sets


def work(a):
    """Runs in Blender: each `jobs`-th drawing, from number `worker`."""
    import bpy

    todo = [
        i
        for i in numbers(a)[a.worker :: a.jobs]
        if not (a.frames / f"{i:05d}.png").exists()
    ]
    sets = build(sorted({czas.shot(czas.bar(i))[1] for i in todo}))
    for i in todo:
        start, t = time.time(), czas.bar(i)
        _, name, camera = czas.shot(t)
        stage = sets[name]
        stage.pose(t, camera)
        sc = stage.s.sc
        sc.render.resolution_percentage = a.scale
        sc.eevee.taa_render_samples = a.samples
        sc.render.filepath = str(a.frames / f"part{a.worker}.png")
        bpy.ops.render.render(write_still=True, scene=sc.name)
        Path(sc.render.filepath).rename(a.frames / f"{i:05d}.png")
        print(f"DRAWING {i} {name} {time.time() - start:.2f} s", flush=True)
    if a.save:
        bpy.ops.wm.save_as_mainfile(filepath=str(a.save.resolve()))


def join(a, todo):
    names = [a.frames / f"{i:05d}.png" for i in todo]
    if a.sheet:
        listing = a.frames / "sheet.txt"
        listing.write_text("".join(f"file '{n}'\n" for n in names))
        rows = -(-len(names) // a.sheet)
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                listing,
                "-vf",
                f"scale=480:-1,tile={a.sheet}x{rows}",
                "-frames:v",
                "1",
                a.out,
            ],
            check=True,
        )
    else:
        rate = czas.FPS / a.every
        pics = [
            "-framerate",
            str(rate),
            "-pattern_type",
            "glob",
            "-i",
            str(a.frames / "[0-9]*.png"),
        ]
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-y",
                *pics,
                "-c:v",
                "libx264",
                "-crf",
                "17",
                "-pix_fmt",
                "yuv420p",
                "-r",
                str(czas.FPS),
                "-movflags",
                "+faststart",
                a.out,
            ],
            check=True,
        )
    print(a.out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="start", type=float, default=0)
    ap.add_argument("--to", dest="end", type=float, default=czas.BARS)
    ap.add_argument("--bars")
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--scale", type=int, default=100)
    ap.add_argument("--samples", type=int, default=32)
    ap.add_argument("--sheet", type=int, help="columns of a contact sheet; no film")
    ap.add_argument("--frames", type=Path, default=HERE / "out" / "frames")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--save", type=Path, help="also save the sets as a .blend file")
    ap.add_argument("--worker", type=int)
    inside = "--" in sys.argv
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if inside else None)
    a.frames = a.frames.resolve()
    a.out = (
        a.out or HERE / "out" / ("sheet.png" if a.sheet else "nisza.mp4")
    ).resolve()
    a.frames.mkdir(parents=True, exist_ok=True)
    if inside:
        return work(a)
    todo = numbers(a)
    a.jobs = min(a.jobs, len(todo))
    base = [
        "nice",
        "-n",
        "10",
        blender(),
        "-b",
        "--factory-startup",
        "--python-exit-code",
        "1",
        "-P",
        __file__,
        "--",
        *sys.argv[1:],
        "--jobs",
        str(a.jobs),
    ]
    parts = []
    for w in range(a.jobs):
        with open(a.frames / f"log{w}.txt", "w") as log:
            parts.append(
                subprocess.Popen(
                    [*base, "--worker", str(w)], stdout=log, stderr=subprocess.STDOUT
                )
            )
    codes = [p.wait() for p in parts]
    if any(codes):
        sys.exit(f"Blender failed, see {a.frames}/log*.txt")
    join(a, todo)


if __name__ == "__main__":
    main()
