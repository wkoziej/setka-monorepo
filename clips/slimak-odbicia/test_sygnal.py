# ABOUTME: Unit tests of the message: two short red flashes and a long one.
# ABOUTME: The Python side of the rhythm; the shader side uses the same numbers.
import numpy as np

import sygnal


def test_message_is_short_short_long():
    u = np.linspace(-1, 5, 6001)
    on = np.array([sygnal.lit(x) for x in u]) > 0.5
    starts = u[1:][on[1:] & ~on[:-1]]
    ends = u[1:][~on[1:] & on[:-1]]
    long = ends - starts
    assert len(starts) == 3
    assert long[2] > 2 * long[0]
    assert abs(long[0] - long[1]) < 0.01


def test_message_starts_on_beats():
    for start, _ in sygnal.FLASHES:
        assert start == int(start)


def test_dark_before_and_after():
    assert sygnal.lit(-0.1) == 0
    assert sygnal.lit(sygnal.FLASHES[-1][1] + 0.5) == 0
