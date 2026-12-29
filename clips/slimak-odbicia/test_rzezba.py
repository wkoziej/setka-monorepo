# ABOUTME: Unit tests of the clay tool: its distances, its joints and its cuts.
# ABOUTME: Pure numpy; the meshing itself needs Blender and is tested in test_filmy.py.
import numpy as np
import pytest

import rzezba as z


def clay(n=41):
    return z.Clay((-1, -1, -1), (1, 1, 1), 2 / (n - 1))


def test_ball_has_its_radius():
    c = clay().add(z.ball((0, 0, 0), 0.5))
    assert c.at((0, 0, 0)) == pytest.approx(-0.5, abs=0.02)
    assert c.at((0.5, 0, 0)) == pytest.approx(0, abs=0.02)
    assert c.at((0.8, 0, 0)) > 0.2


def test_ellipsoid_surface_is_zero():
    c = clay().add(z.ball((0, 0, 0), (0.8, 0.4, 0.6)))
    for p in ((0.8, 0, 0), (0, 0.4, 0), (0, 0, 0.6)):
        assert abs(c.at(p)) < 0.03


def test_limb_goes_through_its_points():
    c = clay().add(z.limb([(-0.5, 0, 0, 0.1), (0, 0, 0.4, 0.2), (0.5, 0, 0, 0.1)]))
    assert c.at((0, 0, 0.4)) == pytest.approx(-0.2, abs=0.03)
    assert c.at((0, 0, -0.3)) > 0.1


def test_soft_joint_fills_the_corner():
    hard, soft = (
        clay().add(z.ball((-0.3, 0, 0), 0.32)).add(z.ball((0.3, 0, 0), 0.32), k)
        for k in (0, 0.2)
    )
    assert soft.at((0, 0, 0.2)) < hard.at((0, 0, 0.2))


def test_cut_makes_a_hole():
    c = clay().add(z.ball((0, 0, 0), 0.7)).cut(z.ball((0, -0.7, 0), 0.3))
    assert c.at((0, -0.6, 0)) > 0
    assert c.at((0, 0.3, 0)) < 0


def test_both_sides_are_mirrored():
    left, right = z.both(lambda s: z.ball((0.5 * s, 0, 0), 0.2))
    p = np.array([[0.5, 0, 0]])
    assert left[0](p * -1) == pytest.approx(right[0](p))
