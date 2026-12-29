# ABOUTME: Trees and roads for worlds: trunks with bark and wide roots, bare crowns, ribbons and paving stones.
# ABOUTME: Each function gives a forma.Shape in metres; a road is a line of (x, y, z) points through its middle.
import zaplecze  # noqa: F401
import numpy as np

import forma as f


def trunk(
    foot,
    high,
    r,
    lean=(0, 0),
    foot_wide=2.2,
    bark=0.12,
    rate=0.5,
    seed=0,
    steps=40,
    sides=24,
    tip=0.55,
):
    """Trunk from the ground up. lean: how far the top moves in x and y. tip: radius at the top, relative.

    foot_wide: radius on the ground, relative. bark: depth of the furrows, relative.
    """
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, 9)
    bend = rng.normal(0, 0.12 * r, (9, 2)) * (t[:, None] > 0)
    x = foot[0] + lean[0] * t**1.4 + bend[:, 0]
    y = foot[1] + lean[1] * t**1.4 + bend[:, 1]
    wide = r * ((foot_wide - 1) * np.exp(-14 * t) + 1 - (1 - tip) * t)
    path = np.stack([x, y, foot[2] + high * t, wide], -1)
    p = rng.uniform(0, 6, 4)
    n = int(sides / 3.2)
    relief = lambda s, a: (
        bark * (np.abs(np.sin(n / 2 * a + 0.9 * np.sin(rate * s + p[0]) + p[1])) - 0.6)
        + 0.2 * np.exp(-12 * s / high) * np.sin(5 * a + p[2])
    )
    return f.tube(path, steps, sides, relief=relief)


def crown(
    root, way, long, r, levels=4, forks=3, spread=0.55, up=0.1, seed=0, bend=0.12
):
    """Bare branches from a point: each branch divides into `forks` until `levels` is used.

    spread: angle of a fork. up: pull to the sky. Returns the shape and the tips (place, direction).
    """
    rng = np.random.default_rng(seed)
    out, tips = [], []

    def grow(a, way, long, r, level):
        way = f.unit(np.asarray(way, float))
        side = rng.normal(0, bend * long, 3)
        b = a + way * long
        path = np.array(
            [[*a, r], [*(a + 0.5 * way * long + side), 0.82 * r], [*b, 0.6 * r]]
        )
        out.append(f.tube(path, 5 if level else 7, max(4, 9 - 2 * level)))
        if level + 1 >= levels:
            tips.append((b, way))
            return
        for _ in range(forks):
            turn = f.unit(way + rng.normal(0, spread, 3) + (0, 0, up))
            grow(b, turn, long * rng.uniform(0.6, 0.85), 0.58 * r, level + 1)

    grow(np.asarray(root, float), way, long, r, 0)
    return f.gather(out), tips


def side_of(line):
    """Unit vectors to the right of a road, in the ground plane, one for each point."""
    way = np.gradient(np.asarray(line, float)[:, :2], axis=0)
    way = way / np.linalg.norm(way, axis=1, keepdims=True)
    return np.stack([way[:, 1], -way[:, 0], 0 * way[:, 0]], -1)


def ribbon(line, section, steps=200):
    """Surface along a road. section: points (distance to the right, height) across it, from left to right."""
    line = f.curve(np.asarray(line, float), steps)
    right, across = side_of(line), np.asarray(section, float)
    m = len(across)
    v = line[:, None] + across[None, :, :1] * right[:, None]
    v[:, :, 2] += across[None, :, 1]
    i = (np.arange(steps - 1)[:, None] * m + np.arange(m - 1)).ravel()
    faces = np.stack([i, i + 1, i + m + 1, i + m], -1).tolist()
    return f.Shape(v.reshape(-1, 3), faces, np.repeat(np.linspace(0, 1, steps), m), np.tile(np.linspace(-1, 1, m), steps))  # fmt: skip


def paving(line, half, size, seed=0, flat=0.45, gap=0.9, steps=400, square=0.8):
    """Flat stones that fill a road in uneven rows. size: length of a stone along the road, in metres.

    square: 1 gives round stones, 0.3 almost bricks.
    """
    rng = np.random.default_rng(seed)
    line = f.curve(np.asarray(line, float), steps)
    right = side_of(line)
    way = np.concatenate(
        [[0], np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))]
    )
    out, at = [], 0.0
    while at < way[-1]:
        deep, x = size * rng.uniform(0.7, 1.3), -half
        i = min(np.searchsorted(way, at), steps - 1)
        ahead = np.array([-right[i, 1], right[i, 0], 0])
        while x < half:
            wide = min(size * rng.uniform(0.8, 2.6), half - x + 0.01)
            form = f.ball(
                (gap * wide / 2, gap * deep / 2, flat * size / 2), steps=7, sides=10
            )
            v = (
                np.sign(form.verts)
                * np.abs(form.verts) ** square
                * np.abs(form.verts).max(0) ** (1 - square)
            )
            place = (
                line[i] + right[i] * (x + wide / 2) + ahead * rng.normal(0, 0.12 * deep)
            )
            place[2] += rng.uniform(-0.26, 0.26) * flat * size
            v = (
                v[:, :1] * right[i]
                + v[:, 1:2] * ahead
                + v[:, 2:] * np.array((0, 0, 1.0))
                + place
            )
            out.append(f.Shape(v, form.faces, np.full(len(v), rng.random()), form.c))
            x += wide
        at += deep
    return f.gather(out)
