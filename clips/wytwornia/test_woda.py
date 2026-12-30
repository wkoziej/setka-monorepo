# ABOUTME: Tests of the rain and of the drops that a blow throws up: pure numpy, without Blender.
# ABOUTME: Run with pytest.
import numpy as np
import woda


def roof(frame):
    return (0.0, 0.0), 5.0, 3.0, 10.0, 0.0  # place, half long, half wide, height, turn


def test_drops_fall_and_the_same_frame_gives_the_same_rain():
    rain = woda.Rain(500, (0, 0), 20, 30, power=lambda i: 1.0)
    a, b = rain.drops(10), rain.drops(11)
    same = a[:, 2] > b[:, 2]
    assert same.mean() > 0.9
    assert np.array_equal(rain.drops(10), a)


def test_power_sets_the_number_of_drops():
    rain = woda.Rain(1000, (0, 0), 20, 30, power=lambda i: 0.25)
    assert 200 < len(rain.drops(5)) < 300
    assert len(woda.Rain(1000, (0, 0), 20, 30, power=lambda i: 0.0).drops(5)) == 0


def test_no_drop_and_no_ring_below_the_roof():
    rain = woda.Rain(4000, (0, 0), 20, 30, power=lambda i: 1.0, roof=roof)
    for place in (rain.drops(7), rain.rings(7)[:, :3]):
        below = (np.abs(place[:, 0]) < 5) & (np.abs(place[:, 1]) < 3) & (place[:, 2] < 10)  # fmt: skip
        assert not below.any()
    assert len(rain.rings(7)) > 50


def test_splash_starts_with_the_blow_rises_and_comes_down():
    splash = woda.Splash(300, at=100, place=(0, 0), half=(5, 4), push=(1, 0), speed=12)
    assert len(splash.drops(99)[0]) == 0
    early, late = splash.drops(104)[0], splash.drops(118)[0]
    assert early[:, 2].mean() > 0.5
    assert late[:, 0].mean() > early[:, 0].mean() + 2
    assert len(splash.drops(400)[0]) == 0
