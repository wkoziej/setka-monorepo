# ABOUTME: Unit tests of the plans: lengths, loops, the frames in the glasses and the camera way.
# ABOUTME: End-to-end tests with Blender are in test_zdjecia.py.
from itertools import pairwise

import numpy as np
import pytest

import filmy


@pytest.mark.parametrize("film", filmy.FILMS)
def test_each_film_has_the_length_of_the_song(film):
    assert filmy.end(film) == 1920
    spans = list(filmy.spans(film).values())
    assert spans[0][0] == 1
    assert all(b[0] == a[1] + 1 for a, b in pairwise(spans))


def test_last_shot_leads_to_the_first():
    assert filmy.after("okulary", "maszyna") == "twarz"


@pytest.mark.parametrize("shot", filmy.FILMS["okulary"])
def test_world_in_the_glass_goes_on_after_the_cut(shot):
    """The picture that fills the glass in the last frame is just before the first frame of the next shot."""
    _, inner, *_ = filmy.layers(shot, filmy.rendered("okulary", shot))
    assert inner == (filmy.after("okulary", shot), filmy.MELT)


def test_world_in_the_glass_waits():
    assert filmy.layers("twarz", 100, 3) == [
        ("twarz", 100),
        ("deszcz", 1),
        ("koral", 1),
    ]


def test_zoom_ends_in_the_glass_and_keeps_its_speed():
    way = filmy.zoom(420, 0, 12)
    rate = -np.diff(np.log(way))
    assert way[-1] == pytest.approx(1)
    assert np.all(np.diff(way) < 0)
    assert rate[0] == pytest.approx(rate[-1], rel=0.05)
    assert rate.min() < 0.1 * rate[0]


def test_too_short_shot_is_an_error():
    with pytest.raises(ValueError, match="too short"):
        filmy.zoom(200, 0, 12)
