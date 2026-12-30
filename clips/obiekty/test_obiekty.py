# ABOUTME: Contract of the library: each object builds alone, has clean names, materials and moving parts.
# ABOUTME: Run with: uv run python -m pytest clips/obiekty (one Blender, all objects) or -k <name>.
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import galeria
import zaplecze

HERE = Path(__file__).parent
BLENDER = shutil.which("blender")
OBJECTS = sorted(zaplecze.objects())
PROBE = f"""
import sys, json, importlib, traceback
sys.path.insert(0, {str(HERE)!r})
import bpy, podglad
out = {{}}
for name in sys.argv[sys.argv.index("--") + 1:]:
    try:
        root = podglad.build(name)
        module = importlib.import_module(name)
        low, high = podglad.bounds(root)
        family = [root, *root.children_recursive]
        out[name] = {{
            "root": root.name, "size": (high - low).tolist(), "low": float(low[2]), "declared": module.SIZE,
            "pattern": module.PATTERN, "parts": list(module.PARTS),
            "names": [o.name for o in family],
            "strays": [o.name for o in bpy.data.objects if o not in family],
            "bare": [o.name for o in family if o.type == "MESH" and not o.data.materials],
            "faces": sum(len(o.data.polygons) for o in family if o.type == "MESH"),
            "materials": sorted({{m.name for o in family if o.type == "MESH" for m in o.data.materials}}),
            "place": [*root.location, *root.rotation_euler],
            "world": podglad.is_world(name),
        }}
        if podglad.is_world(name):
            module.mood()
            out[name]["lamps"] = sum(o.type == "LIGHT" for o in bpy.data.objects)
            out[name]["camera"] = [len(module.CAMERA[0]), len(module.CAMERA[1]), module.CAMERA[2]]
    except Exception:
        out[name] = {{"error": traceback.format_exc()}}
print("PROBE" + json.dumps(out))
"""


def test_objects_lie_in_folders():
    assert {"banka", "muszla", "swiat_rownina"} <= set(OBJECTS)
    loose = {q.stem for q in HERE.glob("*.py")} - {"test_obiekty"}
    assert loose == {"zaplecze", "podglad", "galeria"}
    for name, folder in zaplecze.objects().items():
        assert (folder == "swiaty") == name.startswith("swiat_"), name


def test_each_module_name_is_used_once():
    """One path holds all folders, so a second file with the same name would never be found."""
    names = [q.stem for folder in zaplecze.PATHS for q in folder.glob("*.py")]
    names = [q for q in names if not q.startswith("test_")]
    assert sorted(names) == sorted(set(names))


def test_gallery_shows_each_object():
    page = galeria.page()
    for name in OBJECTS:
        assert f'id="{name}"' in page
    assert "banka_krazek" in page and "zyrandol_tarcza_6" in page


@pytest.fixture(scope="module")
def built(request):
    if not BLENDER:
        pytest.skip("Blender is not installed")
    names = sorted(
        {
            q.callspec.params["name"]
            for q in request.session.items
            if hasattr(q, "callspec") and "name" in q.callspec.params
        }
    )
    lock = HERE / "out" / "lock"  # the same queue as podglad.sh: one Blender at a time
    lock.parent.mkdir(exist_ok=True)
    command = [
        "flock",
        str(lock),
        BLENDER,
        "-b",
        "--factory-startup",
        "--python-exit-code",
        "1",
        "--python-expr",
        PROBE,
        "--",
        *names,
    ]
    run = subprocess.run(
        command, timeout=600, check=False, capture_output=True, text=True
    )
    assert run.returncode == 0, run.stdout[-2000:] + run.stderr[-2000:]
    return json.loads(
        next(x for x in run.stdout.splitlines() if x.startswith("PROBE"))[5:]
    )


@pytest.mark.parametrize("name", OBJECTS)
def test_object_keeps_the_contract(built, name):
    got = built[name]
    assert "error" not in got, got.get("error")
    assert got["root"] == name
    assert got["strays"] == [], "objects outside the root"
    assert all(
        q == name or q.startswith(f"{name}_") for q in got["names"] + got["materials"]
    ), got
    assert not any(q[-4:-3] == "." for q in got["names"]), (
        "two objects have the same name"
    )
    assert set(got["parts"]) <= set(got["names"])
    assert got["bare"] == [], "forms without material"
    assert got["pattern"], "say which picture was the pattern"
    assert got["place"] == [0] * 6, "the root must stay at the origin"
    if got["world"]:
        assert got["lamps"] > 0, "a world has its own light"
        assert got["camera"][:2] == [3, 3] and got["camera"][2] > 0, (
            "CAMERA = (place, aim, lens)"
        )
    else:
        assert got["low"] > -0.05 * got["size"][2], "the object must stand on z = 0"
    assert got["size"] == pytest.approx(got["declared"], rel=0.05)
    assert 0 < got["faces"] < 600_000
