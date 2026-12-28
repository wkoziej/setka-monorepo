"""The cardboard engine: solids, paint and depth."""

import math
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "lokator")]
from karton import Theatre, turned  # noqa: E402

SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]


def depths(p):
    return [v[2] for v in p.verts]


def normal(p, face):
    a, b, c = (p.verts[i] for i in face[:3])
    u, v = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def test_a_cut_is_a_solid_with_sides():
    p = Theatre()
    p.cut(SQUARE, "#fff", 1, 0)
    assert max(depths(p)) > min(depths(p))
    assert len(p.faces) >= 5  # the front and four sides


def test_a_brush_is_paint_without_thickness():
    p = Theatre()
    p.brush([(0, 0), (1, 0)], 0.04, "#000", 0.2)
    assert max(depths(p)) == min(depths(p))


def test_a_wide_brush_without_dry_ends_is_a_strip_of_cardboard():
    p = Theatre()
    p.brush([(0, 0), (1, 0)], 0.2, "#000", 0)
    assert max(depths(p)) > min(depths(p))


def test_the_next_piece_is_in_front_of_the_last_one():
    p = Theatre()
    p.cut(SQUARE, "#a", 1, 0)
    first = max(depths(p))
    p.cut(SQUARE, "#b", 1, 0)
    assert max(depths(p)) > first
    second = max(depths(p))
    p.brush([(0, 0), (1, 0)], 0.04, "#c", 0.2)
    assert p.verts[-1][2] > second


def test_a_stage_has_its_own_depth_and_gives_the_old_one_back():
    p = Theatre()
    before = p.z
    with p.stage(-3):
        p.cut(SQUARE, "#a", 1, 0)
        assert max(depths(p)) < -2.8
    assert p.z == before


def test_a_stage_can_turn_around_a_vertical_axis():
    p = Theatre()
    with p.stage(0, yaw=90, pivot=(0, 0)):
        p.quad([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], "#a")
    assert p.verts[1] == pytest.approx((0, 0, -1), abs=1e-9)


@pytest.mark.parametrize("flip", [False, True])
def test_the_front_looks_at_the_camera_also_in_a_mirror(flip):
    p = Theatre()
    with p.at(0, 0, 0, 1, flip):
        p.cut(SQUARE, "#a", 1, 0)
    assert normal(p, p.faces[0])[2] > 0


def test_a_plate_keeps_its_holes_open():
    p = Theatre()
    hole = (0.3, 0.3, 0.7, 0.7)
    p.plate(SQUARE, [hole], "#a", 0, 0.1)
    front = p.faces[0]
    pts = [p.verts[i] for i in front]
    area = sum(
        a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1], strict=True)
    )
    assert area / 2 == pytest.approx(1 - 0.16)


def test_a_tube_and_a_lathe_are_round():
    p = Theatre()
    p.tube([(0, 0, 0), (0, 1, 0)], 0.1, "#a")
    assert max(math.hypot(v[0], v[2]) for v in p.verts) == pytest.approx(0.1)
    p = Theatre()
    with p.at(2, 3, 0, 2):
        p.lathe([(0.1, 0), (0.2, 1)], 0, 0, -1, "#a")
    assert max(v[1] for v in p.verts) == pytest.approx(5)
    assert max(v[2] for v in p.verts) <= -1 + 0.4 + 1e-9


def test_every_face_has_a_colour_and_every_vertex_a_uv():
    p = Theatre()
    p.cut(SQUARE, "#a", 1, 0)
    p.block(0, 0, 1, 1, -1, 0, "#b")
    p.ball(0, 0, 0, 1, "#c")
    p.tube([(0, 0, 0), (0, 1, 0), (1, 1, 1)], 0.1, "#d")
    assert len(p.colors) == len(p.faces)
    assert len(p.uvs) == len(p.verts)
    assert all(0 <= i < len(p.verts) for f in p.faces for i in f)


def test_turned_moves_in_the_horizontal_plane():
    assert turned((1, 5, 0), 180, (0, 0)) == pytest.approx((-1, 5, 0))
