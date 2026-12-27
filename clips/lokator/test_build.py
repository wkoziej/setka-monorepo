"""Build the scene in Blender without rendering and check what the file contains."""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).parent
MAC = "/Applications/Blender.app/Contents/MacOS/Blender"
BLENDER = shutil.which("blender") or (MAC if os.path.exists(MAC) else None)

PROBE = """
import bpy, json
sc = bpy.context.scene
print("PROBE" + json.dumps({
    "text": bpy.data.texts["tekst.txt"].as_string() if "tekst.txt" in bpy.data.texts else None,
    "font_objects": [o.name for o in bpy.data.objects if o.type == "FONT"],
    "shots": [[m.frame, m.name, m.camera.name] for m in sorted(sc.timeline_markers, key=lambda m: m.frame)],
}))
"""


@pytest.fixture(scope="module")
def scene(tmp_path_factory):
    if not BLENDER:
        pytest.skip("Blender is not installed")
    out = tmp_path_factory.mktemp("lokator")
    base = [BLENDER, "-b", "--python-exit-code", "1"]
    subprocess.run(
        [*base, "--factory-startup", "-P", HERE / "build.py", "--", "--out", out],
        check=True,
        timeout=120,
    )
    run = subprocess.run(
        [*base, out / "lokator.blend", "--python-expr", PROBE],
        check=True,
        timeout=120,
        capture_output=True,
        text=True,
    )
    line = next(x for x in run.stdout.splitlines() if x.startswith("PROBE"))
    return json.loads(line[5:])


def test_lyrics_are_stored_in_the_blend_file(scene):
    assert scene["text"].strip() == (HERE / "tekst.txt").read_text("utf-8").strip()


def test_lyrics_are_not_rendered(scene):
    assert scene["font_objects"] == []


def test_one_shot_for_each_verse(scene):
    verses = (HERE / "tekst.txt").read_text("utf-8").strip().split("\n\n")
    assert [s[1] for s in scene["shots"]] == ["wnetrze", "cialo", "szczescie", "zycie"]
    assert len(scene["shots"]) == len(verses)
    assert len({s[2] for s in scene["shots"]}) == len(verses)
