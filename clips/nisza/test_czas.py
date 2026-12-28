import czas
import paleta


def test_length_is_two_and_a_half_minutes():
    assert czas.FRAMES == 3600
    assert czas.bar(czas.FRAMES) == czas.BARS


def test_shots_cover_the_song_without_gaps():
    starts = [s[0] for s in czas.SHOTS]
    assert starts[0] == 0 and starts == sorted(set(starts)) and starts[-1] < czas.BARS
    assert czas.shot(0)[1] == czas.SHOTS[0][1]
    assert czas.shot(czas.BARS)[1] == czas.SHOTS[-1][1]


def test_second_chorus_starts_with_the_same_picture():
    assert czas.shot(czas.CHORUS_1 + 1)[1:] == ("city", "wide")
    assert czas.shot(czas.CHORUS_2)[1:] == ("city", "wide")


def test_ramp_and_track():
    assert czas.ramp(0, 1, 2) == 0 and czas.ramp(3, 1, 2) == 1
    assert czas.track([(0, (0, 0)), (2, (4, 8))], 1) == (2, 4)
    assert czas.track([(0, 1), (2, 5)], 9) == 5


def test_city_moves_on_twos():
    assert len({czas.twos(czas.bar(i)) for i in range(24)}) == 12


def test_palette_is_one_family_and_one_opposite_accent():
    cool = [h for _, _, h in paleta.COOL.values()]
    warm = [h for _, _, h in paleta.WARM.values()]
    assert max(cool) - min(cool) <= 70
    opposite = (sum(cool) / len(cool) + 180) % 360
    assert all(abs(h - opposite) <= 45 for h in warm)


def test_colours_are_hex():
    assert paleta.oklch(1, 0, 0) == "#FFFFFF"
    assert paleta.oklch(0, 0, 0) == "#000000"
