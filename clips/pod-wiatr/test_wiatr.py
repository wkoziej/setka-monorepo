# ABOUTME: Tests of the air of "Pod wiatr": the quiet strip behind the slab and the soft edge of a gust.
# ABOUTME: Run with pytest; pure numpy, without Blender.
import sys
from pathlib import Path

import numpy as np

CLIPS = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(CLIPS / "wytwornia"), str(CLIPS / "obiekty" / "swiaty"), str(CLIPS / "obiekty")]  # fmt: skip

import wiatr  # noqa: E402


def test_the_air_is_calm_only_behind_the_slab():
    places = np.array([(5.0, 18, 1), (-8.0, 18, 1), (5.0, 60, 1), (1.5, -40, 1)])
    assert list(wiatr.calm(places)) == [True, False, False, False]


def test_a_gust_is_dense_in_the_middle_and_thin_at_the_edge():
    size = np.array((10.0, 4.0, 6.0))
    places = np.random.default_rng(1).uniform(-1, 1, (4000, 3)) * size
    share = wiatr.density(places, size)
    r = np.linalg.norm(places / size, axis=1)
    assert share[r < 0.3].min() > 0.8
    assert share[r > 1].max() == 0
