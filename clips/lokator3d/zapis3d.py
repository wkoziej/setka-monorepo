"""Save the 3D clip as a .blend file: cardboard, camera, lights, markers and the lyrics.

blender -b --factory-startup -P zapis3d.py -- [--bpm 96] [--from 0] [--to 41] [--name klip3d]

As in 2D, one object "FILM" shows one drawing at a time. The lyrics are never rendered.
"""

import argparse
import sys
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "lokator")]
import swiatlo  # noqa: E402
from czas import BARS, PARTS, Clock  # noqa: E402
from scena import draw  # noqa: E402
from zapis import FPS, HOLD, picker  # noqa: E402


def hold_keys(action):
    """The camera and the lights jump from drawing to drawing, as in the film."""
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for curve in bag.fcurves:
                    n = len(curve.keyframe_points)
                    curve.keyframe_points.foreach_set("interpolation", [0] * n)
                    curve.update()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=96)
    ap.add_argument("--from", dest="start", type=float, default=0)
    ap.add_argument("--to", dest="end", type=float, default=BARS)
    ap.add_argument("--name", default="klip3d")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    clock = Clock(a.bpm)
    sc = swiatlo.stage()
    sc.render.fps = FPS
    theatre = bpy.data.objects["theatre"]
    fill = sc.world.node_tree.nodes["Background"].inputs
    drawings = bpy.data.collections.new(
        "RYSUNKI"
    )  # not linked: only the picker shows it
    first, last = clock.drawing(a.start), clock.drawing(a.end)
    sc.frame_start, sc.frame_end = 1, (last - first) * HOLD
    lamps = [o for o in sc.objects if o.type == "LIGHT"]
    for n, i in enumerate(range(first, last)):
        theatre.data = bpy.data.meshes.new("next")
        swiatlo.put(*draw(clock.bar(i), i))
        o = bpy.data.objects.new(f"r{i:05d}", theatre.data)
        o.data.name = o.name
        drawings.objects.link(o)
        frame = 1 + n * HOLD
        sc.camera.keyframe_insert("location", frame=frame)
        sc.camera.keyframe_insert("rotation_euler", frame=frame)
        sc.camera.data.keyframe_insert("clip_start", frame=frame)
        for lamp in lamps:
            lamp.keyframe_insert("location", frame=frame)
            lamp.data.keyframe_insert("energy", frame=frame)
            lamp.data.keyframe_insert("color", frame=frame)
        for socket in fill[:2]:
            socket.keyframe_insert("default_value", frame=frame)
    bpy.data.objects.remove(theatre)
    for action in bpy.data.actions:
        hold_keys(action)

    film = bpy.data.objects.new("FILM", bpy.data.meshes.new("FILM"))
    sc.collection.objects.link(film)
    film.modifiers.new("Rysunek", "NODES").node_group = picker(drawings)
    for name, (bar, _) in PARTS.items():
        if a.start <= bar < a.end:
            sc.timeline_markers.new(name, frame=1 + (clock.drawing(bar) - first) * HOLD)
    bpy.data.texts.load(
        str(HERE.parent / "lokator" / "tekst.txt"), internal=True
    ).name = "tekst.txt"

    # Render > Render Animation makes a film next to this file.
    sc.render.image_settings.media_type = "VIDEO"
    sc.render.image_settings.file_format = "FFMPEG"
    sc.render.ffmpeg.format = "MPEG4"
    sc.render.ffmpeg.codec = "H264"
    sc.render.ffmpeg.constant_rate_factor = "HIGH"
    sc.render.ffmpeg.audio_codec = "AAC"
    sc.render.filepath = f"//{a.name}_z_blendera.mp4"
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces[0].shading.type = "RENDERED"
                area.spaces[0].region_3d.view_perspective = "CAMERA"
    sc.frame_set(1)
    path = HERE / "out" / f"{a.name}.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    print(f"SAVED {path} {path.stat().st_size / 1e6:.0f} MB, {last - first} drawings")


if __name__ == "__main__":
    main()
