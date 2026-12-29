# ABOUTME: Unit tests of the film plan: the shots fill the song without gaps.
# ABOUTME: They also check that the script in scenariusz.md names the same shots.
import itertools
from pathlib import Path

import pytest

import plan
import ruch


def test_shots_fill_the_song():
    assert sum(plan.BARS.values()) == 32
    assert plan.END == 1920
    spans = list(plan.SPANS.values())
    assert spans[0][0] == 1 and spans[-1][1] == plan.END
    assert all(b[0] == a[1] + 1 for a, b in itertools.pairwise(spans))


def test_each_shot_starts_on_a_beat():
    assert all((start - 1) % ruch.BEAT == 0 for start, _ in plan.SPANS.values())


@pytest.mark.parametrize("name", plan.BARS)
def test_length_and_script(name):
    start, end = plan.SPANS[name]
    assert end - start + 1 == plan.length(name) == plan.BARS[name] * ruch.BAR
    assert f"`{name}`" in (Path(__file__).parent / "scenariusz.md").read_text()
