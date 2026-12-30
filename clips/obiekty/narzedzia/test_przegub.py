# ABOUTME: Tests of the leg joints: the foot goes where the film wants and the sole stays flat.
# ABOUTME: Pure geometry, without Blender. Run with: uv run python -m pytest narzedzia/test_przegub.py
import cmath

import pytest

import zaplecze  # noqa: F401
import przegub as p

STRAIGHT = p.Leg(("hip", "knee", "foot"), (0.0, -2.0), (0.0, -2.0))
BENT = p.Leg(("hip", "knee", "foot"), (-1.4, -0.3), (0.95, -2.3))


def foot(leg, hip, knee):
    """Place of the foot after the turns, from the hip."""
    turn = lambda v, a: complex(*v) * cmath.rect(1, cmath.pi * a / 180)
    return turn(leg.thigh, hip) + turn(leg.shin, hip + knee)


@pytest.mark.parametrize("leg", [STRAIGHT, BENT])
def test_leg_at_rest_does_not_turn(leg):
    for way in p.step(leg).values():
        assert way == pytest.approx((0, 0, 0), abs=1e-6)


@pytest.mark.parametrize("leg", [STRAIGHT, BENT])
@pytest.mark.parametrize("move", [(0, 0.5), (-0.6, 0.4), (0.5, 0.7)])
def test_foot_reaches_its_place_and_stays_flat(leg, move):
    turns = p.step(leg, *move)
    hip, knee, sole = (turns[q][0] for q in leg.parts)
    want = complex(*leg.thigh) + complex(*leg.shin) + complex(*move)
    assert foot(leg, hip, knee) == pytest.approx(want, abs=1e-6)
    assert hip + knee + sole == pytest.approx(0, abs=1e-6)


def test_knee_goes_to_the_front():
    hip = p.step(STRAIGHT, 0, 0.5)["hip"][0]
    knee = complex(*STRAIGHT.thigh) * cmath.rect(1, cmath.pi * hip / 180)
    assert knee.real < 0


def test_leg_that_is_too_short_stays_straight():
    turns = p.step(STRAIGHT, -3, 0)
    assert turns["knee"][0] == pytest.approx(0, abs=1e-6)
    assert foot(STRAIGHT, turns["hip"][0], 0).real < -2


def test_other_axis_base_and_missing_foot():
    leg = p.Leg(
        ("hip", "knee", None), (1, 0.5), (1, -3), front=1, axis=1, base=(5, 0, 7)
    )
    turns = p.step(leg, 0, 0.4)
    assert set(turns) == {"hip", "knee"}
    assert (turns["hip"][0], turns["hip"][2]) == (5, 7)
    assert (
        turns["knee"][1] > 0
    )  # around y a positive angle folds the leg under the body
