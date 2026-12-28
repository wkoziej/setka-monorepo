"""Story invariants of the 3D clip."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import story as s


def frames(name):
    a, b = s.SHOTS[name]
    return range(s.frame(a), s.frame(b))


def test_shots_cover_the_clip_without_gaps():
    spans = list(s.SHOTS.values())
    assert spans[0][0] == 0 and spans[-1][1] == s.BARS
    assert all(a[1] == b[0] for a, b in zip(spans, spans[1:]))
    assert s.END == 1920


@pytest.mark.parametrize("name", s.ANCHORS)
def test_runner_never_stops_and_never_changes_speed(name):
    us = [s.runner_u(f, name) for f in frames(name) if f < s.frame(s.GONE)]
    steps = [math.dist(s.at(a), s.at(b)) for a, b in zip(us, us[1:])]
    assert min(steps) == pytest.approx(s.SPEED, rel=0.02)
    assert max(steps) == pytest.approx(s.SPEED, rel=0.02)


def test_runner_only_moves_forward_through_cuts():
    us = [s.runner_u(f) for f in range(s.frame(3), s.frame(s.GONE))]
    assert all(b > a for a, b in zip(us, us[1:]))


def test_runner_passes_each_home_in_its_shot():
    for name, home in [("station", 1), ("eye", 2), ("winter", 3)]:
        us = [s.runner_u(f) for f in frames(name)]
        assert us[0] < home < us[-1], name


def test_runner_never_reaches_the_summit():
    assert s.runner_u(s.frame(28)) < 4.1  # about a lap is still missing in the top view
    assert s.runner_u(s.frame(s.GONE)) < s.TOP - 0.3


def test_train_overtakes_then_stops_and_is_passed():
    def lead(f):
        return s.arc(1) + s.train_s(f) - s.arc(s.runner_u(f))

    assert lead(s.frame(6)) < 0 < lead(s.frame(7.5))
    assert s.train_s(s.frame(9.6)) == s.train_s(s.frame(10))
    for a, b in ((6, 7.6), (7.6, 9), (9, 10)):  # the cuts skip a part of the road
        ss = [s.train_s(f) for f in range(s.frame(a), s.frame(b))]
        assert all(-1e-9 <= q - p < 0.2 for p, q in zip(ss, ss[1:]))
    assert lead(s.frame(10) - 1) < 0


def test_runner_falls_behind_during_the_whole_window_shot():
    gap = [s.train_s(f) - s.arc(s.runner_u(f)) for f in frames("window")]
    assert all(b > a for a, b in zip(gap, gap[1:]))


def test_stairs_are_much_shorter_than_the_lap():
    for u in range(4):
        assert (s.arc(u + 1) - s.arc(u)) / math.dist(s.at(u), s.at(u + 1)) > 8


def test_giant_has_the_same_speed_and_joins_the_ends_of_the_loop():
    assert s.giant_x(s.END + 1) == pytest.approx(s.giant_x(1))
    assert s.giant_x(2) - s.giant_x(1) == pytest.approx(s.SPEED)
    assert s.giant_x(s.END) == pytest.approx(s.giant_x(1) - s.SPEED)


def test_road_is_one_continuous_spiral():
    pts = [s.at(i / 200 - 1) for i in range(1200)]
    assert max(math.dist(a, b) for a, b in zip(pts, pts[1:])) < 0.8
    assert s.lap(s.arc(2.345)) == pytest.approx(2.345, abs=1e-6)
