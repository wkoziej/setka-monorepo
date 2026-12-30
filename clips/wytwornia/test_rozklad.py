# ABOUTME: Tests of the time of a film and of the plans of all films made in this studio.
# ABOUTME: Run with pytest, without Blender.
import itertools
import runpy
from pathlib import Path

import rozklad

PLANS = sorted(Path(__file__).resolve().parent.parent.glob("*/fabula.py"))


def test_beats_and_spans():
    assert [rozklad.beat(n) for n in (0, 1, 4)] == [1, 16, 61]
    assert rozklad.spans({"a": 1, "b": 2}) == {"a": (1, 60), "b": (61, 180)}
    assert rozklad.frames({"a": 1, "b": 2}) == 180


def test_each_film_has_about_two_minutes_and_no_gap():
    assert PLANS
    for path in PLANS:
        shots = runpy.run_path(str(path))["SHOTS"]
        spans = list(rozklad.spans(shots).values())
        assert 2400 <= spans[-1][1] == rozklad.frames(shots) <= 2880, path
        assert all(a[1] + 1 == b[0] for a, b in itertools.pairwise(spans)), path


def test_story_time_can_jump_over_a_boring_part():
    shots = {"a": 2, "b": 1, "c": 1}
    assert rozklad.story(shots) == {"a": 1, "b": 121, "c": 181}
    assert rozklad.story(shots, {"b": 5}) == {"a": 1, "b": 241, "c": 301}
