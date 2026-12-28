"""Story and mechanics invariants of the 3D zen clip. No Blender needed."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
sys.modules.pop("story", None)
from story import (  # noqa: E402
    BARS,
    DREAM,
    EVENTS,
    EXHALES,
    HOLD,
    PEG_X,
    SHOTS,
    Timeline,
    duck,
    dust_time,
    peg_gap,
    peg_height,
    pose,
    shot_at,
    tilt,
)

STEPS = [i / 24 for i in range(BARS * 24)]


def test_frames_follow_tempo():
    t = Timeline(bpm=70, fps=24)
    assert t.frame(0) == 1
    assert t.end == t.frame(BARS) - 1
    assert t.bar(t.frame(33)) == pytest.approx(33, abs=0.01)


def test_shots_cover_the_film_without_gaps():
    assert SHOTS[0].start == 0 and SHOTS[-1].end == BARS
    assert all(a.end == b.start for a, b in zip(SHOTS, SHOTS[1:]))
    assert shot_at(10).start == 10  # the cut from the dream to the day


def test_the_same_question_has_the_same_picture():
    asks = [shot_at(b) for b in (14.5, 30.5, 46.5, 62.3)]
    assert len({(s.pos, s.at) for s in asks}) == 1
    hands = {tuple(pose(b)["hand_near"][1]) for b in (15, 31, 47)}
    assert len(hands) == 1


@pytest.mark.parametrize("side", [0, 1])
def test_pegs_never_go_through_the_table(side):
    for b in STEPS:
        if DREAM[0] <= b < DREAM[1] or peg_height(side, b) > 1:
            continue
        assert peg_gap(side, b) > -0.03, b


def test_pegs_lock_the_rocker_only_in_the_third_chorus():
    assert PEG_X[0] == -PEG_X[1]
    assert max(abs(tilt(b)) for b in STEPS if 49.6 < b < 62.9) < 0.01
    assert max(abs(tilt(b)) for b in STEPS if 26 < b < 34) > 2
    assert max(abs(tilt(b)) for b in STEPS if 63.5 < b < 68) > 5


def test_everything_stops_when_he_holds_the_breath():
    a, b = HOLD
    assert dust_time(a) == dust_time((a + b) / 2) == dust_time(b)
    assert dust_time(b + 0.5) > dust_time(b) + 1  # the breath bursts out
    assert b == 58


def test_the_duck_comes_out_of_the_head_and_lands_on_the_chorus():
    assert EVENTS["lid_opens"] < EVENTS["duck_jumps"] < EVENTS["duck_lands"]
    assert EVENTS["duck_lands"] == pytest.approx(42, abs=0.1)


def test_only_the_last_question_ends_with_pulling_the_pegs():
    left = [peg_height(0, b) for b in (15, 18, 34, 50, 62)]
    assert left == sorted(left, reverse=True) and left[-1] == 0
    assert peg_height(0, 64) > 1 and peg_height(1, 64) > 1


def test_motion_has_no_jumps_inside_a_shot():
    t = Timeline()
    for f in range(1, t.end):
        a, b = t.bar(f), t.bar(f + 1)
        if shot_at(a) is not shot_at(b):
            continue
        assert abs(tilt(a) - tilt(b)) < 9, a
        assert math.dist((pose(a)["x"],), (pose(b)["x"],)) < 0.2, a


def test_the_head_is_inside_the_picture():
    details = {0, 6, 6.5, 8, 24, 38, 40}  # close-ups, the dream and the open head
    for s in SHOTS:
        if s.start in details:
            continue
        for pos, at in ((s.pos, s.at), (s.pos2 or s.pos, s.at2 or s.at)):
            top = at[2] + math.dist(pos, at) * 0.1557  # 65 mm lens
            assert top > 4.8, s.start


def test_the_duck_gets_out_of_the_way_of_the_forehead():
    assert duck(st_hit := EVENTS["peg_3"][1])["x"] > 2.3, st_hit
    assert duck(50.5)["x"] < 2.1


def test_every_chorus_starts_with_a_breath():
    starts = [b for b, _ in EXHALES]
    assert {10, 26, 42, 58} <= set(starts)
    assert max(EXHALES, key=lambda e: e[1])[0] == 58
    assert not [b for b in starts if HOLD[0] < b < HOLD[1]]
