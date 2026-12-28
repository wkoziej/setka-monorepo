"""Rules of the 3D story: it is the 2D story, and nobody walks through a wall or over a hole."""

import math
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "lokator")]
import dom3d  # noqa: E402
import scena  # noqa: E402
from czas import BARS, Clock, track  # noqa: E402
from historia import CAMERA, CUTS  # noqa: E402
from papier import SUN  # noqa: E402

CLOCK = Clock()
MOMENTS = range(0, CLOCK.drawings, 7)


@pytest.mark.parametrize("part", range(8))
def test_each_drawing_is_complete(part):
    for i in list(MOMENTS)[part::8]:
        p, camera, lights = scena.draw(CLOCK.bar(i), i)
        assert len(p.faces) == len(p.colors)
        assert all(math.isfinite(c) for v in p.verts for c in v)
        assert camera["dist"] > 0


def test_the_camera_cuts_when_the_2d_camera_cuts():
    """A turn of the camera may start only inside a shot."""
    cuts = {k[0] for k in CAMERA if len(k) > 2 and k[2] == 0.0}
    turns = [k for k in scena.ORBIT if len(k) > 2]
    for bar, _, length in turns:
        if length == 0.0:
            assert bar in cuts, bar
        else:
            assert not any(bar - length + 1e-6 < c < bar - 1e-6 for c in cuts), bar


def test_he_never_stands_over_the_hatch():
    back, front = dom3d.HATCH_Z
    assert front < dom3d.PLACE - 0.05
    assert back > dom3d.BACK


def test_the_ladder_goes_through_the_hatch():
    assert dom3d.HATCH_Z[0] < dom3d.LADDER_Z < dom3d.HATCH_Z[1]


@pytest.mark.parametrize("t", [36.0, 36.1, 36.3, 36.5, 36.8])
def test_at_the_heart_he_is_in_the_chamber(t):
    s = scena.tenant_in_3d(t)
    assert s["x"] < dom3d.HEART[2] - 0.12


def test_the_sun_is_in_the_last_picture():
    i = CLOCK.drawings - 1
    p, camera, _ = scena.draw(CLOCK.bar(i), i)
    suns = [f for f, c in zip(p.faces, p.colors, strict=True) if c == "SUNSKY"]
    x, y, w = scena.on_screen(p.verts[suns[0][0]], camera)
    assert abs(x) < 0.5 and abs(y) < 0.29 and w > 0


def test_the_bird_is_alone_yellow_when_it_comes_back():
    i = CLOCK.drawing(40.5)
    p, camera, _ = scena.draw(CLOCK.bar(i), i)
    seen = [p.verts[f[0]] for f, c in zip(p.faces, p.colors, strict=True) if c == SUN]
    assert any(abs(scena.on_screen(v, camera)[0]) < 0.4 for v in seen)


def test_the_story_has_the_same_length():
    assert track(CAMERA, BARS)["at"] == CAMERA[-1][1]["at"]
    assert max(CUTS) < BARS


@pytest.mark.parametrize("t", [18.95, 19.0, 23.5, 23.6, 23.7, 23.8])
def test_the_ceiling_does_not_hide_the_flight(t):
    assert scena.bird_in_3d(t, scena.tenant_in_3d(t))["at"][1] < 3.13


def test_the_last_picture_is_closer_than_in_2d():
    assert scena.view(BARS, 0, 0)["width"] < CAMERA[-1][1]["at"][2]
