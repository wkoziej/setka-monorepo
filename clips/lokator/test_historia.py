"""Rules of the story. Pure Python, no Blender."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import dom
import historia
from czas import BARS, Clock, track
from papier import RED, SUN

CLOCK = Clock(96)


@pytest.mark.parametrize("name", ["TENANT", "ROOM", "HOUSE", "CAMERA", "LIGHT"])
def test_moves_of_a_track_do_not_overlap(name):
    track(getattr(historia, name), 0)


def test_the_tenant_stays_inside_the_house_until_the_end():
    for i in range(CLOCK.drawing(38)):
        s = historia.tenant_at(CLOCK.bar(i))
        assert -1.9 < s["x"] < 1.9, CLOCK.bar(i)
        assert 0.35 < s["y"] < dom.FLOOR + 0.3, CLOCK.bar(i)


def test_the_sweater_only_gets_shorter():
    gone = [
        track(historia.TENANT, b / 10).get("unravel", 0.0) for b in range(BARS * 10)
    ]
    assert gone == sorted(gone)
    assert gone[-1] > 0.8


def test_the_house_only_goes_forward_and_stops_at_the_edge():
    way = [track(historia.HOUSE, b / 10)["x"] for b in range(BARS * 10)]
    assert way == sorted(way)
    assert way[-1] == 0.0


@pytest.mark.parametrize("bar", [*range(BARS), 40.9])
def test_every_bar_can_be_drawn_and_shows_the_red_tenant(bar):
    paper, (_, _, width) = historia.draw(bar, CLOCK.drawing(bar))
    assert width > 1
    assert RED in paper.colors


def test_the_kitchen_flame_is_the_only_light_at_night():
    for bar in (28, 30, 32):
        paper, _ = historia.draw(bar, CLOCK.drawing(bar))
        yellow = [f for f, c in zip(paper.faces, paper.colors, strict=True) if c == SUN]
        assert all(paper.verts[i][1] < 1.5 for f in yellow for i in f)


@pytest.mark.parametrize("bpm", [83, 96, 121])
def test_no_old_pose_after_a_cut(bpm, monkeypatch):
    seen = []
    real = historia.tenant_at
    monkeypatch.setattr(historia, "tenant_at", lambda t: seen.append(t) or real(t))
    clock = Clock(bpm)
    for cut in historia.CUTS:
        i = next(i for i in range(clock.drawings) if clock.bar(i) >= cut)
        historia.draw(clock.bar(i), i)
        assert seen[-1] >= cut
