# ABOUTME: Unit tests of the motion functions of the wasteland snail clip.
# ABOUTME: They run without Blender: loops, rolling without slip, delays and dust.
import itertools
import math

import pytest

import ruch as r

MOTIONS = [r.thump, r.breath, r.heave, r.pitch, r.tremor, r.drag, r.road]


@pytest.mark.parametrize("motion", [m for m in MOTIONS if m is not r.road])
def test_motion_loops(motion):
    for frame in (1, 8, 100):
        assert motion(frame) == pytest.approx(motion(frame + r.LOOP))


def test_loop_is_a_whole_number_of_bars():
    assert r.LOOP % r.BAR == 0 and r.BAR == 4 * r.BEAT


@pytest.mark.parametrize(
    ("radius", "turns"), [(r.REAR, r.REAR_TURNS), (r.FRONT, r.FRONT_TURNS)]
)
def test_wheels_roll_without_slip_and_loop(radius, turns):
    assert turns == int(turns)
    assert 2 * math.pi * radius * turns == pytest.approx(r.ROAD)
    assert r.road(1 + r.LOOP) - r.road(1) == pytest.approx(r.ROAD)


def test_tread_is_slow_enough_to_be_seen():
    """A knob must move less than half of its spacing in a frame, or the wheel seems to turn back."""
    for turns, knobs in ((r.REAR_TURNS, r.REAR_KNOBS), (r.FRONT_TURNS, r.FRONT_KNOBS)):
        assert turns * knobs / r.LOOP < 0.5


def test_thump_hits_on_the_beat():
    first = [r.thump(f) for f in range(1, 1 + r.BEAT)]
    assert first.index(max(first)) <= 2
    assert first[-1] < 0.1 * max(first)


def test_delay_moves_the_motion_later():
    assert r.breath(50, lag=10) == pytest.approx(r.breath(40))


def test_puff_is_invisible_when_it_starts_again():
    for i in range(24):
        age = [r.puff_age(f, i, 24) for f in range(1, r.LOOP + 1)]
        assert all(0 <= a < 1 for a in age)
        restarts = [f for f in range(1, r.LOOP) if age[f] < age[f - 1]]
        assert restarts
        for f in restarts:
            assert r.puff_alpha(age[f]) < 0.25 and r.puff_alpha(age[f - 1]) < 0.25


def test_pause_holds_still_then_catches_up():
    held = [r.pause(f, 60, 15) for f in range(1, r.LOOP + 2)]
    assert held[59] == pytest.approx(held[74], abs=0.01)
    assert all(b >= a - 1e-9 for a, b in itertools.pairwise(held))
    assert held[0] == 1 and held[-1] == 1 + r.LOOP


# --- single events ---
def test_between_stops_at_the_keys():
    keys = [(10, (0.0, 1.0)), (20, (2.0, 3.0)), (30, (2.0, 0.0))]
    assert r.between(5, keys) == (0.0, 1.0)
    assert r.between(20, keys) == (2.0, 3.0)
    assert r.between(99, keys) == (2.0, 0.0)


def test_pop_starts_goes_too_far_and_settles():
    way = [r.pop(i, 10) for i in range(80)]
    assert way[10] == 0 and max(way) > 1.1
    assert way[-1] == pytest.approx(1, abs=0.01)


def test_egg_falls_bounces_and_rests():
    height = r.fall(3.0, 20)
    way = [height(i) for i in range(1, 121)]
    assert way[0] == 3.0 and max(way) > 3.0 and min(way) >= 0
    first = next(i for i, z in enumerate(way) if z < 0.1)
    assert max(way[first:]) > 0.2 and way[-1] == 0
    assert all(abs(b - a) < 0.6 for a, b in itertools.pairwise(way))


def test_disc_on_the_screen():
    place, size = r.on_screen((0, -10, 5), (0, 0, 5), 36, 0.1, 0.2, 0.25, 100)
    assert place == pytest.approx((10, 90, 25))
    assert size == pytest.approx(25)
