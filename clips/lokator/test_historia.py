"""Rules of the story. Pure Python, no Blender."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import dom
import historia
from czas import BARS, Clock, track
from papier import RED

CLOCK = Clock(96)


@pytest.mark.parametrize(
    "name", ["TENANT", "ROOM", "HOUSE", "CAMERA", "BIRD", "FEATHER"]
)
def test_moves_of_a_track_do_not_overlap(name):
    track(getattr(historia, name), 0)


def test_the_tenant_stays_inside_the_house_until_the_end():
    for i in range(CLOCK.drawing(38)):
        if historia.outside(CLOCK.bar(i)):  # he repairs the knee
            continue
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


def test_no_light_comes_through_the_window_at_night():
    for bar in (28, 30, 32, 35, 36.8):
        assert track(historia.ROOM, bar)["blinds"] == 0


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


@pytest.mark.parametrize("bar", [7.8, 8.1, 8.45, 8.8, 9.15, 9.6, 9.95])
def test_the_picture_and_the_room_are_never_straight_together(bar):
    picture = track(historia.ROOM, bar)["frame"][2]
    room = track(historia.HOUSE, bar)["tilt"]
    assert (abs(picture) > 6) != (abs(room) > 6)


def test_at_the_end_of_verse_1_the_tenant_is_as_crooked_as_the_picture():
    picture = track(historia.ROOM, 9.9)["frame"][2]
    assert historia.tenant_at(9.9)["rot"] == pytest.approx(picture)
    assert historia.tenant_at(10.0)["rot"] == 0


def knee_angle(t):
    hips, soles = historia.legs(historia.house_at(t), t)
    return math.dist(hips[1], (soles[1][0], soles[1][1] + 0.5)) / 1.72


def test_the_tightened_knee_does_not_bend_until_the_end_of_verse_2():
    for i in range(CLOCK.drawing(14.6), CLOCK.drawing(18)):
        t = CLOCK.bar(i)
        if not 15.3 < t < 15.9:  # the house sits down
            assert knee_angle(t) > 0.93, t
    assert knee_angle(38.1) > 0.93  # only the tenant can loosen it
    assert knee_angle(39) < 0.9


def test_the_tenant_reaches_the_wrench():
    for i in range(CLOCK.drawing(13.7) + 1, CLOCK.drawing(14.6)):
        t = CLOCK.bar(i)
        h = historia.house_at(t)
        s = historia.with_wrench(historia.tenant_at(t), h, t)
        shoulder = (
            s["hem"][0] + (s["neck"][0] - s["hem"][0]) * 0.86,
            s["hem"][1] + (s["neck"][1] - s["hem"][1]) * 0.86,
        )
        assert math.dist(shoulder, s["hf"]) < 1.0, t


def test_the_bird_sits_on_his_hand_before_the_cage():
    s = historia.tenant_at(19.7)
    x, y = historia.bird_at(19.7, s)["at"]
    assert math.dist((x, y), historia.hand_of(s)) < 0.15


def test_every_new_bar_makes_the_bird_paler_until_it_escapes():
    bars = [track(historia.ROOM, b / 20)["bars"] for b in range(18 * 20, 26 * 20)]
    fade = [track(historia.BIRD, b / 20)["fade"] for b in range(18 * 20, 23 * 20)]
    assert bars == sorted(bars) and bars[-1] >= 5
    assert fade == sorted(fade) and fade[-1] == 1.0


def test_he_guards_an_empty_cage_and_the_bird_is_yellow_when_it_is_free():
    for bar in (24.2, 25, 28, 33, 37.9):
        assert track(historia.BIRD, bar)["size"] == 0
    assert track(historia.BIRD, 23.9)["fade"] == 0


def test_the_bird_comes_back_and_nobody_catches_it():
    for bar in (39.6, 40.2, 40.9):
        s = historia.tenant_at(bar)
        bird = historia.bird_at(bar, s)
        assert bird["size"] > 0 and bird["fade"] == 0
        assert math.dist(bird["at"], historia.hand_of(s)) > 0.12


def test_he_stays_down_when_happiness_is_gone():
    for bar in (25.8, 26.2, 26.6):
        assert historia.tenant_at(bar)["hem"][1] < 0.4  # he sits under the cage


def test_the_feather_goes_from_the_floor_to_the_picture_and_falls():
    places = [
        historia.feather_at(b, historia.tenant_at(b))["at"] for b in (27, 28.2, 29)
    ]
    assert [y > 2.6 for _, y in places] == [False, True, False]


def test_the_house_lights_the_fire_before_the_steam_wakes_him():
    fire = next(b for b in range(260, 380) if track(historia.HOUSE, b / 10)["boil"] > 0)
    x, y = track(historia.HOUSE, fire / 10)["hand"]
    assert 1.0 < x < 2.0 and 0.6 < y < 1.2
    assert track(historia.HOUSE, 32.4)["steam"] == 1
    assert historia.tenant_at(32.2)["lids"] == (1.0, 1.0)
    assert historia.tenant_at(33.3)["lids"] == (0.0, 0.0)


def test_he_opens_the_cage_and_the_window_before_the_bird_comes_back():
    assert track(historia.ROOM, 37.95)["bars"] == 0
    assert track(historia.ROOM, 37.95)["blinds"] == 1
    assert track(historia.BIRD, 38.5)["size"] == 0


def test_he_takes_his_hand_back_and_then_the_bird_comes_closer():
    def gap(t):
        s = historia.tenant_at(t)
        return abs(historia.bird_at(t, s)["at"][0] - s["x"])

    assert historia.hand_of(historia.tenant_at(39.6))[0] > 2.7
    assert historia.hand_of(historia.tenant_at(39.95))[0] < 2.6
    assert gap(40.4) < gap(39.95)


@pytest.mark.parametrize("bar", [12.7, 14, 38.2, 38.6, 39.5])
def test_the_leg_is_visible_when_he_is_on_it(bar, monkeypatch):
    seen = []
    real = dom.leg
    monkeypatch.setattr(dom, "leg", lambda *a: seen.append(1) or real(*a))
    historia.draw(bar, CLOCK.drawing(bar))
    assert len(seen) == 2


def test_he_is_never_in_the_room_and_at_the_knee():
    """He goes down once, rides on the shoe and climbs up once."""
    way = [historia.outside(b / 100) for b in range(1000, 1800)]
    assert sum(a != b for a, b in zip(way, way[1:], strict=False)) == 2


def test_the_house_sits_down_in_a_wide_shot():
    for bar in (15.5, 15.65, 15.8):
        assert track(historia.CAMERA, bar)["at"][2] > 10


def test_the_patch_stays_on_the_heart():
    assert track(historia.HOUSE, 36)["patch"] == 0
    assert (
        track(historia.HOUSE, 36.8)["patch"]
        == track(historia.HOUSE, 40.9)["patch"]
        == 1
    )


def test_there_is_time_to_open_the_cage_and_the_window():
    bars = [track(historia.ROOM, b / 100) for b in range(3600, 3800)]
    cage = next(i for i, r in enumerate(bars) if r["bars"] == 0)
    light = next(i for i, r in enumerate(bars) if r["blinds"] == 1)
    assert light - cage >= 40  # one second
    assert 200 - light >= 16


def test_the_house_pours_the_tea_into_his_cup():
    for bar in (35.0, 35.1, 35.2):
        h, s = track(historia.HOUSE, bar), historia.tenant_at(bar)
        spout, x, y = historia.spout_of(h["pour"]), *historia.hand_of(s)
        assert s["prop"] == "cup"
        assert abs(spout[0] - x) < 0.12 and 0.12 < spout[1] - y < 0.5


def test_he_takes_the_bars_away_one_after_another():
    bars = {int(track(historia.ROOM, b / 100)["bars"]) for b in range(3685, 3750)}
    assert len(bars) >= 4 and 0 in bars


def test_he_falls_only_once():
    assert abs(historia.tenant_at(25.8)["rot"]) < 1
    assert abs(historia.tenant_at(30.4)["rot"]) > 80


def test_the_zebra_stays_in_the_close_shot():
    faded = next(
        b for b in range(2100, 2300) if track(historia.BIRD, b / 100)["fade"] == 1
    )
    assert track(historia.CAMERA, faded / 100 + 0.3)["at"][2] < 1.5
