# ABOUTME: Wheels for vehicles: a tyre with lugs and a hub with rings, both round the y axis with the origin in the middle.
# ABOUTME: Give both forms to one empty in the middle of the wheel, so a film can turn it round y.
import zaplecze  # noqa: F401
import numpy as np

import forma as f


def tyre(r, wide, lugs=36, deep=0.06, slant=0.0, hole=0.6, steps=70, sides=None):
    """Tyre of radius r. lugs: blocks round it. deep: height of a lug, relative. slant: turn of the lugs in lug steps.

    hole: radius of the opening for the hub, relative.
    """
    h = wide / 2
    side = [
        (-0.7 * h, hole * r),
        (-0.95 * h, 0.72 * r),
        (-h, 0.86 * r),
        (-0.8 * h, 0.97 * r),
        (-0.4 * h, r),
        (0.4 * h, r),
        (0.8 * h, 0.97 * r),
        (h, 0.86 * r),
        (0.95 * h, 0.72 * r),
        (0.7 * h, hole * r),
    ]

    def relief(s, t):
        s = (s / h + 1) / 2
        on = np.clip((s - 0.2) / 0.06, 0, 1) * np.clip((0.8 - s) / 0.06, 0, 1)
        wave = np.sin(lugs * t + f.TAU * slant * np.abs(2 * s - 1))
        return deep * on * (np.clip(4 * wave, -1, 1) - 1) / 2

    return f.turned(f.lathe(side, steps, sides or 6 * lugs, relief=relief), 90, 2)


def hub(r, deep, rings=3, nose=0.25, sides=64):
    """Hub that fills the opening of a tyre, with rings and a round nose on both sides."""
    h = deep / 2
    half = [(h + nose * r, 0.02), (h + 0.9 * nose * r, 0.12 * r), (h, 0.2 * r)]
    for i in range(rings):
        q = r * (0.35 + 0.5 * i / max(rings - 1, 1))
        half += [(0.86 * h, q - 0.05 * r), (h, q), (0.86 * h, q + 0.05 * r)]
    half += [(0.8 * h, r)]
    side = [(-x, q) for x, q in half] + half[::-1]
    return f.turned(f.lathe(side, 30 * rings + 40, sides), 90, 2)
