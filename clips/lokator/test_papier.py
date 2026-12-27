"""Rules of the paper engine and the story clock. Pure Python, no Blender."""

import math
import sys
from itertools import pairwise
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from czas import BARS, PARTS, Clock, track
from papier import Paper, bend


def test_parts_cover_the_whole_clip_without_gaps():
    spans = list(PARTS.values())
    assert spans[0][0] == 0
    assert spans[-1][1] == BARS
    assert all(a[1] == b[0] for a, b in pairwise(spans))


@pytest.mark.parametrize("bpm", [72, 96, 140])
def test_clock_follows_the_tempo(bpm):
    c = Clock(bpm)
    assert c.drawings == math.ceil(BARS * 4 * 60 / bpm * 12)
    assert c.bar(0) == 0
    assert c.bar(12) == pytest.approx(bpm / 240)


def test_track_holds_then_moves_and_keeps_old_values():
    keys = [(0, {"x": 0.0, "face": 1, "rag": "B"}), (2, {"x": 1.0, "face": -1}, 0.5)]
    assert track(keys, 1.4) == {"x": 0.0, "face": 1, "rag": "B"}
    assert track(keys, 1.75)["x"] == pytest.approx(0.5)
    assert track(keys, 1.75)["face"] == -1  # not a float: no values in between
    assert track(keys, 9) == {"x": 1.0, "face": -1, "rag": "B"}


def test_track_rejects_moves_that_overlap():
    with pytest.raises(ValueError):
        track([(0, {"x": 0.0}), (1, {"x": 1.0}), (1.2, {"x": 2.0}, 0.5)], 0.5)


@pytest.mark.parametrize("side", [-1, 1])
def test_bend_keeps_the_length_of_both_bones(side):
    k = bend((0, 0), (0.5, -0.4), 0.4, 0.5, side)
    assert math.dist((0, 0), k) == pytest.approx(0.4)
    assert math.dist(k, (0.5, -0.4)) == pytest.approx(0.5)


def test_the_same_seed_gives_the_same_cut():
    def draw(seed):
        p = Paper()
        with p.at(1, 2, 30, 2, seed=seed):
            p.cut([(0, 0), (1, 0), (1, 1)], "#000000")
        return p.verts

    assert draw("a") == draw("a")
    assert draw("a") != draw("b")


def test_group_moves_turns_and_mirrors():
    p = Paper()
    with p.at(1, 2, 90, 2, flip=True) as g:
        x, y = g.out((1, 0))
    assert (x, y) == pytest.approx((1, 0))
