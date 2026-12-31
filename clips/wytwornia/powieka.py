# ABOUTME: An eyelid for the eyes of giants: a thin sheet that comes down in front of the ball.
# ABOUTME: sheet() makes a surface from rows of points, lid() hangs it at the upper edge of an eye and moves it.
import scena as z  # noqa: F401  opens the way to the library
import numpy as np

import forma as f
import kit as k


def sheet(points):
    """A thin surface through rows of points."""
    n, m = points.shape[:2]
    i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel()
    faces = np.stack([i, i + 1, i + m + 1, i + m], -1).tolist()
    return f.Shape(points.reshape(-1, 3), faces, np.zeros(n * m), np.zeros(n * m))


def lid(name, parent, size, paint, last, close, high=0.0):
    """A lid in front of an eye with half sizes `size`. It comes down from the upper edge: close(frame) from 0 to 1."""
    a, b = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 25))  # across, up
    wide = np.sqrt(np.clip(1 - b**2, 0, 1))
    points = np.stack([size[0] * a * wide, -size[1] * wide * np.sqrt(1 - a**2), size[2] * (b - 1)], -1)  # fmt: skip
    o = k.add(name, sheet(points), paint, parent, (0, 0, size[2] + high))
    k.move(
        o,
        "scale",
        lambda i: (1, 0.3 + 0.7 * close(i), 0.04 + 0.96 * close(i)),
        None,
        last,
    )
