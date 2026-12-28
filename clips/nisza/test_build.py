"""Build all the sets in Blender without rendering and check what the file contains."""

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

import czas

HERE = Path(__file__).parent
MAC = "/Applications/Blender.app/Contents/MacOS/Blender"
BLENDER = shutil.which("blender") or (MAC if os.path.exists(MAC) else None)

PROBE = f"""
import sys, json
sys.path.insert(0, {str(HERE)!r})
import bpy, czas, film
sets = film.build(sorted({{s[1] for s in czas.SHOTS}}))
bars = [czas.BARS * i / 100 for i in range(100)] + [s[0] for s in czas.SHOTS]
seen = {{}}
for t in bars:
    _, name, camera = czas.shot(t)
    sets[name].pose(t, camera)
    drops = [d for d in vars(sets[name]).values() if type(d).__name__ == "Drop"]
    seen[f"{{t:.3f}}"] = any(not d.o.hide_render for d in drops)
print("PROBE" + json.dumps({{
    "text": bpy.data.texts["tekst.txt"].as_string(),
    "fonts": [o.name for o in bpy.data.objects if o.type == "FONT"],
    "scenes": sorted(s.name for s in bpy.data.scenes),
    "drop": seen,
}}))
"""


@pytest.fixture(scope="module")
def film(tmp_path_factory):
    if not BLENDER:
        pytest.skip("Blender is not installed")
    run = subprocess.run(
        [
            BLENDER,
            "-b",
            "--factory-startup",
            "--python-exit-code",
            "1",
            "--python-expr",
            PROBE,
        ],
        timeout=240,
        check=False,
        capture_output=True,
        text=True,
    )
    assert run.returncode == 0, run.stdout[-2000:] + run.stderr[-2000:]
    line = next(x for x in run.stdout.splitlines() if x.startswith("PROBE"))
    return json.loads(line[5:])


def test_every_shot_has_a_set(film):
    assert film["scenes"] == sorted({s[1] for s in czas.SHOTS})


def test_the_drop_is_never_away_for_long(film):
    """Apart from the moon at the start and the arrival of the finger."""
    away = [float(t) for t, here in film["drop"].items() if not here]
    assert all(t < 1.8 or 16 <= t < 16.9 or 28 <= t < 28.15 for t in away)


def test_lyrics_are_stored_but_never_drawn(film):
    assert film["text"] == (HERE / "tekst.txt").read_text()
    assert film["fonts"] == []
