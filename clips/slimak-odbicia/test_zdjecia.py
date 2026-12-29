# ABOUTME: End-to-end tests in real Blender: each shot shows its actors, the loops close, the glasses fit.
# ABOUTME: The scenes are built once per shot and measured by a probe inside Blender.
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import filmy

HERE = Path(__file__).parent
BLENDER = shutil.which("blender")
ACTORS = {  # (film, shot): {object: a frame in which its middle is in the picture}
    ("okulary", "twarz"): {"f14_face": 60, "glass_0": 200, "helmet": 250},
    ("okulary", "deszcz"): {
        "f15_face": 60,
        "tower_trunk": 1,
        "glass_0": 200,
        "helmet": 210,
    },
    ("okulary", "koral"): {
        "f16_face": 60,
        "coral_ring": 1,
        "blue_hole": 1,
        "glass_0": 200,
    },
    ("okulary", "helm"): {"f17_dome": 1, "f17_beard": 60, "glass_0": 200},
    ("okulary", "maszyna"): {"f19_hide": 60, "f19_rods": 1, "glass_0": 250},
    ("nadajnik", "rampa"): {"ramp_body": 1, "horn_0": 120, "helmet": 1},
    ("nadajnik", "uchwyt"): {"lever_grip": 1, "horn_0": 40, "tools": 150},
    ("nadajnik", "kabel"): {"helmet": 90, "castle_body": 200},
    ("nadajnik", "twierdza"): {
        "castle_body": 250,
        "sun": 250,
        "moon": 250,
        "halo_1": 250,
    },
    ("nadajnik", "piramida"): {
        "moon_black_ball": 60,
        "moon_gold_ball": 200,
        "sun_ring_body": 300,
        "helmet": 240,
    },
    ("nadajnik", "odbiornik"): {"f19_hide": 1, "answer_horns": 160, "helmet": 160},
    ("nadajnik", "cisza"): {"ramp_body": 1, "helmet": 180, "horn_0": 180},
    ("jezdziec", "wzgorze"): {"r_body": 180},
    ("jezdziec", "wedrowka"): {"r_body": 1, "g_hair": 150, "mask_can": 200},
    ("jezdziec", "wyscig"): {"w_tank": 70, "helmet": 160, "j_face": 220},
    ("jezdziec", "oddech"): {"mask_grille": 60, "glass_1": 200},
    ("jezdziec", "cien"): {"castle_body": 100, "r_body": 200, "w_tank": 1, "j_tank": 1},
    ("jezdziec", "ratunek"): {"helmet": 60, "rope": 150, "r_body": 170, "hull": 250},
    ("jezdziec", "razem"): {"r_body": 1, "helmet": 1, "w_visor": 1},
}
PROBE = f"""
import sys, json
sys.path.insert(0, {str(HERE)!r})
import bpy, zdjecia
from bpy_extras.object_utils import world_to_camera_view as view
from mathutils import Vector
film, shot, actors = sys.argv[-3], sys.argv[-2], json.loads(sys.argv[-1])
sc, screens = zdjecia.build(film, shot, 4, 10)
out = {{"end": sc.frame_end, "seen": {{}}, "cam": [], "glass": [], "poses": {{}}}}
for hero, frame in actors.items():
    sc.frame_set(frame)
    dg = bpy.context.evaluated_depsgraph_get()
    o = bpy.data.objects[hero].evaluated_get(dg)
    v = o.data.vertices
    mid = sum((q.co for q in v), Vector()) / len(v)
    p = view(sc, sc.camera, o.matrix_world @ mid)
    out["seen"][hero] = [p.x, p.y, p.z, o.hide_render]
for frame in (1, sc.frame_end):
    sc.frame_set(frame)
    out["cam"].append([x for row in sc.camera.matrix_world for x in row] + [sc.camera.data.lens])
    out["glass"].append(zdjecia.corners(sc, screens))
    for name in ("machine", "child_stage", "lever", "helmet"):
        if name in bpy.data.objects:
            out["poses"].setdefault(name, []).append([x for row in bpy.data.objects[name].matrix_world for x in row])
out["bare"] = [o.name for o in sc.objects if o.type == "MESH" and not o.data.materials]
print("PROBE" + json.dumps(out))
"""


@pytest.fixture(scope="module")
def shot():
    if not BLENDER:
        pytest.skip("Blender is not installed")
    seen = {}

    def get(film, name):
        if (film, name) not in seen:
            command = [
                BLENDER,
                "-b",
                "--factory-startup",
                "--python-exit-code",
                "1",
                "--python-expr",
                PROBE,
            ]
            command += ["--", film, name, json.dumps(ACTORS[film, name])]
            run = subprocess.run(
                command, timeout=300, check=False, capture_output=True, text=True
            )
            assert run.returncode == 0, run.stdout[-2000:] + run.stderr[-2000:]
            seen[film, name] = json.loads(
                next(x for x in run.stdout.splitlines() if x.startswith("PROBE"))[5:]
            )
        return seen[film, name]

    return get


def test_each_shot_has_actors():
    assert set(ACTORS) == {(film, s) for film in filmy.FILMS for s in filmy.shots(film)}


@pytest.mark.parametrize(("film", "name"), ACTORS)
def test_shot_shows_its_actors(shot, film, name):
    probe = shot(film, name)
    assert probe["end"] == filmy.rendered(film, name)
    assert probe["bare"] == []
    for hero, (x, y, depth, hidden) in probe["seen"].items():
        assert -0.05 < x < 1.05 and -0.05 < y < 1.05 and depth > 0, (hero, x, y)
        assert not hidden, hero


@pytest.mark.parametrize("name", filmy.FILMS["okulary"])
def test_glass_fills_the_last_picture(shot, name):
    corners = shot("okulary", name)["glass"][1][0]
    for got, want in zip(corners, ((0, 0), (1, 0), (1, 1), (0, 1)), strict=True):
        assert got == pytest.approx(want, abs=2e-3)


@pytest.mark.parametrize(
    ("film", "first", "last"),
    [("nadajnik", "rampa", "cisza"), ("jezdziec", "wzgorze", "razem")],
)
def test_film_ends_where_it_starts(shot, film, first, last):
    assert shot(film, first)["cam"][0] == pytest.approx(
        shot(film, last)["cam"][1], abs=1e-4
    )


def test_the_hero_waits_again_at_the_ramp(shot):
    a, b = shot("nadajnik", "rampa")["poses"], shot("nadajnik", "cisza")["poses"]
    for name in ("child_stage", "lever"):
        assert a[name][0] == pytest.approx(b[name][1], abs=0.02), name
    assert a["machine"][0][3] == pytest.approx(b["machine"][1][3], abs=0.05)
