# ABOUTME: Tests of render.sh with a program that stands in for a frozen Blender.
# ABOUTME: Run: uv run --no-project --with pytest pytest test_render.py
import os
import subprocess
from pathlib import Path

HERE = Path(__file__).parent


def test_a_frozen_shot_is_stopped_and_started_again(tmp_path):
    film = tmp_path / "film"
    film.mkdir()
    (film / "fabula.py").write_text('SHOTS = {"one": 1}\n')
    (film / "sceny.py").write_text("")
    frozen = tmp_path / "frozen"
    frozen.write_text("#!/bin/bash\nexec sleep 60\n")
    frozen.chmod(0o755)
    env = os.environ | {"BLENDER": str(frozen), "LIMIT": "0.2s"}
    path = os.path.relpath(film, HERE.parent)
    run = subprocess.run([HERE / "render.sh", path, "x"], env=env, capture_output=True, text=True, timeout=40)  # fmt: skip
    assert run.returncode == 1
    assert run.stderr.count("one stopped") == 3
