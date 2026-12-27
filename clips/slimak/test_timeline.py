"""Story invariants. They must hold at any tempo."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from timeline import BARS, CAMERA, HOME_DEG, LAP, SEASONS, Timeline, home_pass, width_at


@pytest.mark.parametrize("bpm", [72, 96, 140])
def test_frames_follow_tempo(bpm):
    t = Timeline(bpm=bpm, fps=24)
    assert t.frame(0) == 1
    assert t.frame(1) == 1 + round(4 * 60 / bpm * 24)
    assert t.end == t.frame(BARS) - 1


def test_each_cutaway_is_four_seconds_longer_than_its_story_time():
    from timeline import SHOTS

    t = Timeline(bpm=96, fps=24)
    for start, end in SHOTS.values():
        assert t.frame(end) - t.frame(start) == pytest.approx(
            (end - start) * 60 + 4 * 24, abs=1
        )
    assert t.end == 1500 + 5 * 4 * 24


def test_time_runs_forward_and_at_full_speed_outside_the_cutaways():
    from timeline import SHOTS

    t = Timeline()
    frames = [t.frame(b / 20) for b in range(BARS * 20 + 1)]
    assert all(b > a for a, b in zip(frames, frames[1:]))
    assert t.frame(SHOTS["waiting"][0]) == 1 + round(SHOTS["waiting"][0] * 60)
    assert t.frame(12) - t.frame(11) == 60


def test_film_length_is_a_whole_number_of_bars():
    from timeline import film_bar

    assert film_bar(BARS) == pytest.approx(round(film_bar(BARS)))


def test_clip_is_a_seamless_loop():
    assert BARS % LAP == 0
    assert CAMERA[0][0] == 0 and CAMERA[-1][0] == BARS
    assert CAMERA[0][1] == CAMERA[-1][1]
    assert SEASONS[0][1] == SEASONS[-1][1]


def test_viewer_sees_each_stage_of_life_from_close_range():
    for lap in range(4):
        assert width_at(home_pass(lap)) <= 18


def test_home_is_out_of_view_at_the_start():
    assert 60 < HOME_DEG < 300


def test_whole_planet_is_visible_in_winter():
    assert max(w for b, w in CAMERA if 3 * LAP < b < 4.5 * LAP) >= 45


def test_each_lap_has_an_adventure():
    from timeline import ADVENTURES

    assert {int(start // LAP) for start, _ in ADVENTURES.values()} >= {0, 1, 2, 3}
    assert all(0 < start < end < BARS for start, end in ADVENTURES.values())


def test_adventures_do_not_cover_the_visits_at_home():
    from timeline import ADVENTURES

    for start, end in ADVENTURES.values():
        for lap in range(4):
            assert end <= home_pass(lap) - 0.25 or start >= home_pass(lap) + 0.25


def test_trail_grows_with_the_distance_and_closes_the_loop():
    from timeline import TRAIL, TRAIL_COLOUR_CYCLES

    assert TRAIL[0][1] == TRAIL[-1][1]
    (b0, l0), (b1, l1) = TRAIL[:2]
    assert (l1 - l0) == pytest.approx((b1 - b0) / LAP)
    assert isinstance(TRAIL_COLOUR_CYCLES, int)


def test_cutaways_are_short_ordered_and_leave_the_loop_seam_alone():
    from timeline import SHOTS

    spans = list(SHOTS.values())
    assert len(spans) == 5
    assert all(0.3 <= end - start <= 1.2 for start, end in spans)
    assert all(a[1] < b[0] for a, b in zip(spans, spans[1:]))
    assert spans[0][0] > 1.5 and spans[-1][1] < 22


def test_cutaways_contain_the_moment_they_are_made_for():
    from timeline import ADVENTURES, SHOTS, STRIKE

    assert SHOTS["eye"][0] < STRIKE < SHOTS["eye"][1]
    assert SHOTS["empty_shell"][0] < home_pass(3) < SHOTS["empty_shell"][1]
    assert SHOTS["waiting"][0] < home_pass(0) + 0.12 < SHOTS["waiting"][1]
    for shot, event in (("train_window", "train"), ("porthole", "rocket")):
        assert (
            ADVENTURES[event][0] < SHOTS[shot][0]
            and SHOTS[shot][1] < ADVENTURES[event][1]
        )


def test_cutaways_do_not_hide_the_jokes():
    from timeline import ADVENTURES, SHOTS

    for name in ("frog", "crow", "snowball"):
        start, end = ADVENTURES[name]
        assert all(end <= s or start >= e for s, e in SHOTS.values())
