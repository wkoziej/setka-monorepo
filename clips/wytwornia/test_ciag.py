# ABOUTME: Tests of the common timeline of a film: ticks, tracks, the clock of a shot, the steps of a giant.
# ABOUTME: Run with pytest, without Blender.
import ciag
import pytest


def test_tick_counts_beats_of_the_film():
    assert [ciag.tick(*q) for q in ((1,), (1, 4), (2, 1), (39, 3))] == [0, 3, 4, 154]


def test_track_stops_at_each_key():
    x = ciag.track((0, 1.0), (4, 3.0), (6, 3.0))
    assert x(1) == 1.0
    assert x(31) == pytest.approx(2.0)
    assert x(61) == x(80) == x(500) == 3.0


def test_clock_joins_two_shots_without_a_jump():
    x = ciag.track((0, 0.0), (8, 1.0))
    first, second = ciag.clock(x, 1), ciag.clock(x, 61)
    assert first(61) == second(1)


def test_foot_that_stands_while_the_body_goes_moves_back():
    assert ciag.reach(foot=0, height=0, body=5, down=0, size=5) == (1.0, 0.0)
    assert ciag.reach(foot=10, height=5, body=5, down=0, size=5) == (-1.0, 1.0)
    assert ciag.reach(foot=0, height=0, body=0, down=2, size=4) == (0.0, 0.5)


def test_reach_beyond_the_tested_range_is_an_error():
    legs = ciag.Range(front=1.3, back=0.9, up=1.4)
    legs.check((-1.3, 1.4))
    for bad in ((-1.4, 0), (1.0, 0), (0, 1.5)):
        with pytest.raises(ValueError):
            legs.check(bad)


def test_body_that_bends_keeps_the_foot_on_its_place():
    # the body turns round (0, 4); a foot that hangs straight down must go the other way in the frame of the body
    assert ciag.unbend((0.0, 0.0), 0, foot=(0, 1), pivot=4) == pytest.approx((0, 0))
    along, up = ciag.unbend((0.0, 0.0), 90, foot=(0, 1), pivot=4)
    assert (along, up) == pytest.approx((3, 3))


def test_steady_way_keeps_its_speed_at_a_key():
    x = ciag.steady((0, 0.0), (4, 4.0), (8, 8.0))
    assert [x(1), x(31), x(61), x(91), x(999)] == pytest.approx([0, 2, 4, 6, 8])


def test_steps_move_the_foot_only_in_the_air():
    x = ciag.steps(0.0, (2, 4, 10.0), (6, 8, 20.0), high=3.0)
    assert x(1) == x(31) == (0.0, 0.0)
    assert x(46) == pytest.approx((5.0, 3.0))
    assert x(61) == x(91) == pytest.approx((10.0, 0.0))
    assert x(500) == pytest.approx((20.0, 0.0))
