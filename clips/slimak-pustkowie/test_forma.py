# ABOUTME: Unit tests of the pure geometry used by the wasteland snail clip.
# ABOUTME: They run without Blender.
import sys
from itertools import pairwise
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent))
import forma as f


def edges(faces):
    count = {}
    for face in faces:
        for a, b in zip(face, [*face[1:], face[0]]):
            count[frozenset((a, b))] = count.get(frozenset((a, b)), 0) + 1
    return count


def test_curve_goes_through_its_control_points():
    points = [(0, 0, 0, 1), (1, 0, 2, 0.5), (3, 1, 2, 0.1)]
    curve = f.curve(points, 21)
    assert curve.shape == (21, 4)
    for i, p in zip((0, 10, 20), points):
        assert curve[i] == pytest.approx(p)


def test_tube_is_closed_and_keeps_its_radius():
    tube = f.tube([(0, 0, 0, 0.5), (0, 0, 4, 0.5)], steps=20, sides=16)
    assert set(edges(tube.faces).values()) == {2}
    middle = tube.verts[np.abs(tube.verts[:, 2] - 2) < 0.3]
    assert np.hypot(middle[:, 0], middle[:, 1]) == pytest.approx(0.5)


def test_tube_ends_are_round():
    tube = f.tube([(0, 0, 0, 0.5), (0, 0, 4, 0.5)], steps=20, sides=16)
    assert tube.verts[:, 2].min() == pytest.approx(-0.5, abs=0.02)
    assert tube.verts[:, 2].max() == pytest.approx(4.5, abs=0.02)


def test_whorls_of_a_shell_touch_each_other():
    """The outer edge of a whorl meets the inner edge of the next whorl."""
    for growth in (1.8, 2.9):
        k = f.whorl(growth)
        assert (1 + k) / growth == pytest.approx(1 - k)


def test_shell_grows_and_fits_its_radius():
    shell = f.shell(radius=2, turns=4, growth=2.5)
    reach = np.hypot(shell.verts[:, 0], shell.verts[:, 2])
    assert reach.max() == pytest.approx(2, rel=0.02)
    assert shell.s.min() == pytest.approx(0) and shell.s.max() == pytest.approx(4)
    assert set(edges(shell.faces).values()) == {2}


def test_spire_moves_the_apex_to_the_viewer():
    flat = f.shell(radius=1, turns=3, growth=2, spire=0)
    tall = f.shell(radius=1, turns=3, growth=2, spire=1)
    assert (
        tall.verts[tall.s < 0.2][:, 1].mean()
        < flat.verts[flat.s < 0.2][:, 1].mean() - 0.3
    )


def test_folds_are_repeatable_and_bounded():
    s, t = np.meshgrid(np.linspace(0, 5, 50), np.linspace(0, 6, 20))
    a = f.folds(6, 0.1, seed=3)(s, t)
    assert np.array_equal(a, f.folds(6, 0.1, seed=3)(s, t))
    assert np.abs(a).max() <= 0.1 and np.ptp(a) > 0.05


def test_lathe_is_closed():
    egg = f.lathe([(-1, 0), (0, 0.8), (1, 0)], steps=20, sides=12)
    assert set(edges(egg.faces).values()) == {2}
    assert egg.verts[:, 0].min() == pytest.approx(-1)


def test_fuzz_grows_out_of_the_form():
    felt = f.tube([(0, 0, 0, 0.5), (0, 0, 4, 0.5)], steps=20, sides=16)
    hair = f.fuzz(felt, count=300, length=0.1, seed=1)
    tips = hair.verts[2::3]
    tips = tips[(tips[:, 2] > 0.5) & (tips[:, 2] < 3.5)]
    reach = np.hypot(tips[:, 0], tips[:, 1])
    assert len(hair.faces) == 300
    assert reach.min() > 0.45 and 0.5 < reach.mean() < 0.62


def test_pebbles_lie_on_the_ground_inside_the_area():
    stones = f.pebbles(200, (-3, 3, -2, 5), (0.01, 0.05), seed=2)
    assert np.abs(stones.verts[:, 0]).max() < 3.1
    assert stones.verts[:, 1].min() > -2.1 and stones.verts[:, 1].max() < 5.1
    assert stones.verts[:, 2].max() < 0.1


def test_open_tube_is_hollow_at_its_end():
    pipe = f.tube(
        [(0, 0, 0, 0.5), (0, 0, 4, 0.5)], steps=41, sides=16, wall=0.2, depth=1.0
    )
    assert set(edges(pipe.faces).values()) == {2}
    assert pipe.verts[:, 2].max() == pytest.approx(4)
    bottom = pipe.verts[-16:]
    assert bottom[:, 2] == pytest.approx(3.0, abs=0.11)
    assert np.hypot(bottom[:, 0], bottom[:, 1]) == pytest.approx(0.4)


def volume(shape):
    """Positive when the faces look outwards."""
    v = shape.verts
    fans = [(face[0], b, c) for face in shape.faces for b, c in pairwise(face[1:])]
    a, b, c = (v[list(i)] for i in zip(*fans))
    return (np.cross(a, b) * c).sum() / 6


def test_faces_look_outwards():
    line = [(0, 0, 0, 0.5), (0, 0, 4, 0.5)]
    assert volume(f.tube(line)) > 0
    assert volume(f.tube(line, wall=0.2, depth=1)) > 0
    assert volume(f.lathe([(-1, 0), (0, 0.8), (1, 0)])) > 0
    for turn in (1, -1):
        assert volume(f.shell(1, turns=2, turn=turn)) > 0


def test_along_tells_the_place_on_a_limb():
    limb = [(0, 0, 0, 0.5), (0, 0, 2, 0.3), (0, 0, 4, 0.1)]
    place, near = f.along(
        np.array([[0, 0, 0], [0.3, 0, 2], [0, 0, 4], [5, 0, 2]]), limb
    )
    assert place[:3] == pytest.approx([0, 0.5, 1], abs=0.02)
    assert near[:3] == pytest.approx([1, 1, 1]) and near[3] == 0


def test_closed_tube_is_a_ring_without_ends():
    a = np.linspace(0, 2 * np.pi, 61)
    rim = f.tube(
        [(np.cos(t), 0, np.sin(t), 0.2) for t in a], steps=80, sides=12, closed=True
    )
    assert set(edges(rim.faces).values()) == {2}
    assert len(rim.verts) == 80 * 12 and all(len(face) == 4 for face in rim.faces)
    assert np.hypot(rim.verts[:, 0], rim.verts[:, 2]).max() == pytest.approx(
        1.2, abs=0.01
    )
    assert volume(rim) > 0


def test_place_on_a_limb_has_no_steps():
    z = np.linspace(0, 4, 1000)
    place, _ = f.along(
        np.stack([z * 0, z * 0, z], 1), [(0, 0, 0, 0.5), (0, 0, 2, 0.3), (0, 0, 4, 0.1)]
    )
    assert np.diff(place).max() < 0.003 and np.diff(place).min() > 0


# --- parts of the machines and of the landscape ---
def test_gather_keeps_every_part():
    a, b = f.box((1, 1, 1)), f.box((2, 2, 2), (5, 0, 0))
    both = f.gather([a, b])
    assert len(both.verts) == len(a.verts) + len(b.verts) == len(both.s)
    assert volume(both) == pytest.approx(9)


def test_upright_turns_the_axis_to_the_top():
    form = f.upright(f.lathe([(-1, 0), (0, 0.5), (3, 0)]))
    assert form.verts[:, 2].max() == pytest.approx(3, abs=0.01)
    assert volume(form) > 0


def test_plate_is_a_solid_sector():
    form = f.plate(1.0, 2.0, 0, 180, 0.2)
    assert volume(form) == pytest.approx(np.pi * 1.5 * 0.2, rel=0.01)
    assert form.verts[:, 2].min() > -0.01


def test_two_parts_of_the_egg_fit_together():
    low, cap = f.eggshell(1.0, 1.35, upper=False), f.eggshell(1.0, 1.35, upper=True)
    assert low.verts[:, 2].min() == pytest.approx(-1.35, abs=0.02)
    assert cap.verts[:, 2].max() == pytest.approx(1.35, abs=0.02)
    assert volume(low) > 0 and volume(cap) > 0
    gap = np.linalg.norm(
        low.verts[low.s > 0.999][:, None] - cap.verts[cap.s > 0.999][None], axis=-1
    )
    assert gap.min(1).max() < 1e-6


def test_wave_row_has_a_light_crest_and_sharp_peaks():
    row = f.wave_row(60, seed=1)
    top = row.c > 0.9
    assert row.verts[top][:, 2].min() > row.verts[row.c < 0.1][:, 2].max()
    crest = row.verts[top][:, 2]
    assert crest.max() - np.median(crest) > 2 * (np.median(crest) - crest.min())


def test_egg_is_round_at_its_ends():
    egg = f.egg(1.0, 1.35)
    z = egg.verts[:, 2]
    r = np.hypot(egg.verts[:, 0], egg.verts[:, 1])
    assert z.max() == pytest.approx(1.35, abs=0.01)
    assert r[z > 1.25].max() > 0.3  # a pointed egg is thin here
    assert volume(egg) > 0
