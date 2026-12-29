# ABOUTME: Unit tests of the melting of two worlds: places, mirrors, masks and the full glass.
# ABOUTME: Run with: uv run --with opencv-python-headless python -m pytest
import numpy as np
import pytest

import skladanie


def ramp(h=90, w=160):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return np.stack([x / w, y / h, 0.5 * np.ones_like(x)], -1)


def test_full_glass_shows_the_next_world_without_change():
    outer, inner = np.zeros((90, 160, 3), np.float32), ramp()
    out = skladanie.melt(
        outer, np.ones_like(outer), inner, [[(0, 0), (1, 0), (1, 1), (0, 1)]]
    )
    assert np.abs(out - inner).max() < 0.01


def test_nothing_changes_beside_the_glass():
    outer, inner = np.full((90, 160, 3), 0.3, np.float32), ramp()
    out = skladanie.melt(
        outer, np.zeros_like(outer), inner, [[(0, 0), (1, 0), (1, 1), (0, 1)]]
    )
    assert np.array_equal(out, outer)


def test_picture_lies_between_its_corners():
    seen = skladanie.into(ramp(), [(40, 20), (120, 20), (120, 65), (40, 65)], (160, 90))
    assert seen[42, 80] == pytest.approx((0.5, 0.5, 0.5), abs=0.03)
    assert seen[42, 42][0] < 0.06


def test_second_glass_uses_the_green_mask():
    outer, inner = np.zeros((90, 160, 3), np.float32), np.ones((90, 160, 3), np.float32)
    mask = np.zeros_like(outer)
    mask[:, :80, 1] = 1
    q = [(0, 0), (0.1, 0), (0.1, 0.1), (0, 0.1)]
    out = skladanie.melt(outer, mask, inner, [q, q])
    assert out[45, 20].min() > 0.9 and out[45, 120].max() == 0


def test_small_picture_covers_its_glass_and_the_full_one_keeps_its_place():
    small = [(0.4, 0.4), (0.5, 0.4), (0.5, 0.5), (0.4, 0.5)]
    full = [(0, 0), (1, 0), (1, 1), (0, 1)]
    assert np.ptp(skladanie.cover(small), axis=0) == pytest.approx(
        (0.1 * skladanie.COVER,) * 2
    )
    assert np.mean(skladanie.cover(small), axis=0) == pytest.approx((0.45, 0.45))
    assert np.allclose(skladanie.cover(full), full)
