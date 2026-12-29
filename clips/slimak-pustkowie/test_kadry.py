# ABOUTME: Integration and end-to-end tests of the three test frames, run in real Blender.
# ABOUTME: They check what is in each scene and that a small render gives a real picture.
import json
import shutil
import subprocess
from pathlib import Path

import pytest

import plan

HERE = Path(__file__).parent
BLENDER = shutil.which("blender")
HEROES = {
    "olbrzym": ["shell_big", "shell_middle", "shell_top", "body"],
    "jezdziec": ["hull", "helmet", "coat", "wheel_rear", "horned"],
    "dziecko": [
        "shell_low",
        "shell_white",
        "shell_cap",
        "neck",
        "horn_0",
        "horn_1",
        "horn_2",
    ],
}

PROBE = f"""
import sys, json
sys.path.insert(0, {str(HERE)!r})
import bpy, kadry
from bpy_extras.object_utils import world_to_camera_view as view
from mathutils import Vector
seen = {{}}
for name in kadry.FRAMES:
    sc = kadry.build(name)
    bpy.context.view_layer.update()
    seen[name] = {{}}
    for o in sc.objects:
        if o.type == "MESH":
            box = [view(sc, sc.camera, o.matrix_world @ Vector(c)) for c in o.bound_box]
            mid = sum(box, Vector()) / 8
            seen[name][o.name] = [mid.x, mid.y, mid.z, len(o.data.materials)]
print("PROBE" + json.dumps(seen))
"""


def blender(*args):
    if not BLENDER:
        pytest.skip("Blender is not installed")
    command = [BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", *args]
    run = subprocess.run(
        command, timeout=600, check=False, capture_output=True, text=True
    )
    assert run.returncode == 0, run.stdout[-2000:] + run.stderr[-2000:]
    return run.stdout


@pytest.fixture(scope="module")
def scenes():
    out = blender("--python-expr", PROBE)
    return json.loads(next(x for x in out.splitlines() if x.startswith("PROBE"))[5:])


def test_all_three_frames_exist(scenes):
    assert sorted(scenes) == sorted(HEROES)


@pytest.mark.parametrize("name", HEROES)
def test_heroes_are_in_the_picture(scenes, name):
    for hero in HEROES[name]:
        x, y, depth, _ = scenes[name][hero]
        assert 0 < x < 1 and 0 < y < 1 and depth > 0, hero


@pytest.mark.parametrize("name", HEROES)
def test_every_mesh_has_a_material(scenes, name):
    assert [k for k, v in scenes[name].items() if v[3] == 0] == []


@pytest.mark.parametrize("name", HEROES)
def test_small_render_is_a_real_picture(tmp_path, name):
    out = tmp_path / f"{name}.png"
    blender(
        "-P",
        str(HERE / "kadry.py"),
        "--",
        name,
        "--scale",
        "10",
        "--samples",
        "4",
        "--out",
        str(out),
    )
    probe = f"""
import bpy, numpy as np
i = bpy.data.images.load({str(out)!r})
p = np.array(i.pixels[:]).reshape(-1, 4)[:, :3]
print("PROBE", *i.size, p.std(), p.mean())
"""
    line = next(
        x for x in blender("--python-expr", probe).splitlines() if x.startswith("PROBE")
    )
    w, h, spread, mean = map(float, line.split()[1:])
    assert (w, h) == (192, 108)
    assert spread > 0.05 and 0.1 < mean < 0.8


MOTION = f"""
import sys, json
sys.path.insert(0, {str(HERE)!r})
import bpy, kadry, ruch
out = {{}}
for name in ("jezdziec", "olbrzym"):
    sc = kadry.build(name)
    out[name] = {{"end": sc.frame_end, "poses": []}}
    for frame in (1, 38, 1 + ruch.LOOP):
        sc.frame_set(frame)
        dg = bpy.context.evaluated_depsgraph_get()
        pose = {{}}
        for o in sc.objects:
            m = o.matrix_world
            pose[o.name] = [*m.translation, *m.to_3x3()[0], *m.to_3x3()[2]]
            if o.type == "MESH" and o.data.shape_keys:
                pose[o.name + ".keys"] = [b.value for b in o.data.shape_keys.key_blocks]
        out[name]["poses"].append(pose)
    out[name]["modifiers"] = [o.name for o in sc.objects if o.type == "MESH" and o.modifiers]
print("PROBE" + json.dumps(out))
"""


@pytest.fixture(scope="module")
def motion():
    out = blender("--python-expr", MOTION)
    return json.loads(next(x for x in out.splitlines() if x.startswith("PROBE"))[5:])


@pytest.mark.parametrize("name", ["jezdziec", "olbrzym"])
def test_animation_loops(motion, name):
    first, _, last = motion[name]["poses"]
    assert motion[name]["end"] == 240
    for key, pose in first.items():
        if (
            key != "pebbles"
        ):  # moves by one tile; test_picture_repeats_after_each_loop covers it
            assert last[key] == pytest.approx(pose, abs=1e-3), key


@pytest.mark.parametrize(
    ("name", "moving"),
    [
        (
            "jezdziec",
            [
                "wheel_rear",
                "wheel_front",
                "hull",
                "helmet",
                "horned.keys",
                "pebbles",
                "dust_3",
            ],
        ),
        ("olbrzym", ["body.keys", "shell_big", "shell_middle", "shell_top", "loop"]),
    ],
)
def test_parts_move(motion, name, moving):
    first, later, _ = motion[name]["poses"]
    for key in moving:
        assert (
            max(abs(a - b) for a, b in zip(first[key], later[key], strict=True)) > 1e-3
        ), key


@pytest.mark.parametrize("name", ["jezdziec", "olbrzym"])
def test_no_modifier_slows_the_playback(motion, name):
    assert motion[name]["modifiers"] == []


LOOPED = f"""
import sys, json, pathlib
sys.path.insert(0, {str(HERE)!r})
import bpy, kadry, numpy as np
name, folder = sys.argv[-2:]
sc = kadry.build(name, samples=8, scale=12)
sc.compositing_node_group = None
pictures = []
for frame in (1, 241, 60, 300):
    sc.frame_set(frame)
    sc.render.filepath = str(pathlib.Path(folder) / f"{{frame}}.png")
    bpy.ops.render.render(write_still=True)
    pictures.append(np.array(bpy.data.images.load(sc.render.filepath).pixels[:]))
gap = lambda a, b: float(np.abs(pictures[a] - pictures[b]).mean())
print("PROBE" + json.dumps([gap(0, 1), gap(2, 3), gap(0, 2)]))
"""


@pytest.mark.parametrize("name", ["jezdziec", "olbrzym"])
def test_picture_repeats_after_each_loop(tmp_path, name):
    """The same picture one loop later, also after the last key, but not in between."""
    out = blender("--python-expr", LOOPED, "--", name, str(tmp_path))
    line = next(x for x in out.splitlines() if x.startswith("PROBE"))
    seam, later, between = json.loads(line[5:])
    assert between > 0.004
    assert seam < 0.0005 and later < 0.0005


def test_tyres_touch_the_road_and_stones_repeat():
    probe = f"""
import sys; sys.path.insert(0, {str(HERE)!r})
import bpy, kadry
sc = kadry.build("jezdziec")
bpy.context.view_layer.update()
for name in ("wheel_rear", "wheel_front"):
    o = bpy.data.objects[name]
    print("PROBE", min((o.matrix_world @ v.co).z for v in o.data.vertices))
rest = bpy.data.objects["pebbles"].data.attributes["rest"].data
third = len(rest) // 3
print("TILES", all((rest[i].vector - rest[i + third].vector).length < 1e-4 for i in range(third)))
"""
    out = blender("--python-expr", probe)
    assert "TILES True" in out
    lows = [float(x.split()[1]) for x in out.splitlines() if x.startswith("PROBE")]
    assert lows == pytest.approx([0, 0], abs=0.01)


# --- the shots of the film ---
ACTORS = {  # shot: {object: a frame in which it is in the picture}
    "okno": {"window_roots": 1, "moon": 120},
    "swiatynia": {"sun": 1, "ruin_walls": 1, "hull": 90},
    "jazda": {"hull": 60, "helmet": 120},
    "wyscig": {"w_visor": 70, "j_face": 170, "egg": 230, "hull": 1},
    "jajo": {
        "egg_whole": 60,
        "hull": 60,
        "horn_0": 150,
        "horn_2": 160,
        "shell_low": 210,
        "ruin_walls": 280,
    },
    "morze": {"eclipse": 1, "helmet": 90, "z_trunk": 90, "bird_0": 60},
    "korowod": {"h_lens": 70, "d_body": 160, "helmet": 160},
    "szron": {"moon": 1, "w_tank": 1, "j_tank": 1, "hull": 90, "horn_0": 235},
    "odjazd": {"hull": 40, "ruin_walls": 40, "shell_big": 210, "body": 210},
    "powrot": {"shell_big": 1, "window_roots": 150, "moon": 150},
}
SHOT = f"""
import sys, json
sys.path.insert(0, {str(HERE)!r})
import bpy, kadry
from bpy_extras.object_utils import world_to_camera_view as view
from mathutils import Vector
name, actors = sys.argv[-2], json.loads(sys.argv[-1])
sc = kadry.build(name, engine="BLENDER_EEVEE")
cam = lambda: [list(row) for row in sc.camera.matrix_world] + [[sc.camera.data.lens]]
out = {{"end": sc.frame_end, "seen": {{}}, "cam": []}}
for hero, frame in actors.items():
    sc.frame_set(frame)
    o = bpy.data.objects[hero]
    box = [view(sc, sc.camera, o.matrix_world @ Vector(c)) for c in o.bound_box]
    mid = sum(box, Vector()) / 8
    out["seen"][hero] = [mid.x, mid.y, mid.z, o.hide_render]
for frame in (1, sc.frame_end):
    sc.frame_set(frame)
    out["cam"].append(cam())
out["bare"] = [o.name for o in sc.objects if o.type == "MESH" and not o.data.materials]
print("PROBE" + json.dumps(out))
"""


@pytest.fixture(scope="module")
def shot():
    seen = {}

    def get(name):
        if name not in seen:
            out = blender("--python-expr", SHOT, "--", name, json.dumps(ACTORS[name]))
            line = next(x for x in out.splitlines() if x.startswith("PROBE"))
            seen[name] = json.loads(line[5:])
        return seen[name]

    return get


@pytest.mark.parametrize("name", plan.BARS)
def test_shot_shows_its_actors(shot, name):
    probe = shot(name)
    assert probe["end"] == plan.length(name)
    assert probe["bare"] == []
    for hero, (x, y, depth, hidden) in probe["seen"].items():
        assert -0.05 < x < 1.05 and -0.05 < y < 1.05 and depth > 0, (hero, x, y)
        assert not hidden, hero


def test_film_ends_where_it_starts(shot):
    first, last = shot("okno")["cam"][0], shot("powrot")["cam"][1]
    for a, b in zip(first, last, strict=True):
        assert a == pytest.approx(b, abs=1e-4)


def test_ruin_is_seen_twice_from_the_same_place(shot):
    for a, b in zip(shot("swiatynia")["cam"][0], shot("szron")["cam"][0], strict=True):
        assert a == pytest.approx(b, abs=1e-6)
