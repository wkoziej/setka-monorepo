"""Save the animated clip as a .blend file: all drawings, camera, markers and the lyrics.

blender -b --factory-startup -P zapis.py -- [--bpm 96] [--from 0] [--to 41] [--name klip]

One object "FILM" shows one drawing at a time. Geometry Nodes pick it by the frame number.
The lyrics are a text block (Text Editor). They are never rendered.
"""

import argparse
import sys
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rysunek  # noqa: E402
from czas import BARS, DRAWINGS, PARTS, Clock  # noqa: E402
from historia import draw  # noqa: E402

FPS = 24
HOLD = FPS // DRAWINGS  # frames for each drawing


def picker(drawings):
    """Geometry Nodes: show the drawing number (frame - 1) // HOLD."""
    tree = bpy.data.node_groups.new("Rysunek na klatkę", "GeometryNodeTree")
    tree.interface.new_socket(
        "Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry"
    )
    new, wire = tree.nodes.new, tree.links.new
    time = new("GeometryNodeInputSceneTime")
    index = new("ShaderNodeMath")
    index.operation = "MULTIPLY_ADD"
    index.inputs[1].default_value = 1 / HOLD
    index.inputs[2].default_value = -1 / HOLD + 0.001
    floor = new("ShaderNodeMath")
    floor.operation = "FLOOR"
    info = new("GeometryNodeCollectionInfo")
    info.inputs["Collection"].default_value = drawings
    info.inputs["Separate Children"].default_value = True
    point = new("GeometryNodePoints")
    place = new("GeometryNodeInstanceOnPoints")
    place.inputs["Pick Instance"].default_value = True
    out = new("NodeGroupOutput")
    wire(time.outputs["Frame"], index.inputs[0])
    wire(index.outputs[0], floor.inputs[0])
    wire(floor.outputs[0], place.inputs["Instance Index"])
    wire(point.outputs[0], place.inputs["Points"])
    wire(info.outputs[0], place.inputs["Instance"])
    wire(place.outputs[0], out.inputs[0])
    return tree


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bpm", type=float, default=96)
    ap.add_argument("--from", dest="start", type=float, default=0)
    ap.add_argument("--to", dest="end", type=float, default=BARS)
    ap.add_argument("--name", default="klip")
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])

    clock = Clock(a.bpm)
    sc = rysunek.scene()
    sc.render.fps = FPS
    paper = bpy.data.objects["paper"]
    cam = sc.camera
    drawings = bpy.data.collections.new(
        "RYSUNKI"
    )  # not linked: only the picker shows it
    first, last = clock.drawing(a.start), clock.drawing(a.end)
    sc.frame_start, sc.frame_end = 1, (last - first) * HOLD
    for n, i in enumerate(range(first, last)):
        sheet, camera = draw(clock.bar(i), i)
        paper.data = bpy.data.meshes.new("next")
        rysunek.show(sheet, camera)
        o = bpy.data.objects.new(f"r{i:05d}", paper.data)
        o.data.name = o.name
        drawings.objects.link(o)
        frame = 1 + n * HOLD
        cam.keyframe_insert("location", frame=frame)
        cam.data.keyframe_insert("ortho_scale", frame=frame)
    bpy.data.objects.remove(paper)

    film = bpy.data.objects.new("FILM", bpy.data.meshes.new("FILM"))
    sc.collection.objects.link(film)
    film.modifiers.new("Rysunek", "NODES").node_group = picker(drawings)

    for name, (bar, _) in PARTS.items():
        if a.start <= bar < a.end:
            sc.timeline_markers.new(name, frame=1 + (clock.drawing(bar) - first) * HOLD)
    bpy.data.texts.load(str(HERE / "tekst.txt"), internal=True).name = "tekst.txt"

    # Render > Render Animation makes a film next to this file.
    sc.render.image_settings.media_type = "VIDEO"
    sc.render.image_settings.file_format = "FFMPEG"
    sc.render.ffmpeg.format = "MPEG4"
    sc.render.ffmpeg.codec = "H264"
    sc.render.ffmpeg.constant_rate_factor = "HIGH"
    sc.render.ffmpeg.audio_codec = "AAC"
    sc.render.filepath = f"//{a.name}_z_blendera.mp4"

    # Open the file with the view through the camera, with the real colours.
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces[0].shading.type = "RENDERED"
                area.spaces[0].region_3d.view_perspective = "CAMERA"
    sc.frame_set(1)
    path = HERE / "out" / f"{a.name}.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    size = sum(len(m.vertices) for m in bpy.data.meshes)
    print(
        f"SAVED {path} {path.stat().st_size / 1e6:.0f} MB, {last - first} drawings, {size} vertices"
    )


if __name__ == "__main__":
    main()
