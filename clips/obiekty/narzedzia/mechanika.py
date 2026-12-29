# ABOUTME: Parts of machines: blocks, ribbed limbs, barrels, hands, grilles, springs, wheels, bolts and drips.
# ABOUTME: Each function gives a forma.Shape; front means the side to the viewer (-y).
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k


def moved(form, loc):
    return f.Shape(form.verts + np.asarray(loc, float), form.faces, form.s, form.c)


def block(
    wide,
    deep,
    high,
    loc=(0, 0, 0),
    top=1.0,
    edge=0.06,
    corner=0.12,
    lean=0.0,
    count=160,
):
    """Block with soft edges; loc is the middle of its lower side. top: width of the upper side, relative.

    lean: how far the upper side lies behind the lower one. count: points of the outline; 64 is good for one of many.
    """
    a, b, c = wide / 2, wide / 2 * top, corner
    line = [
        (-a + c, 0),
        (a - c, 0),
        (a, c),
        (b, high - c),
        (b - c, high),
        (c - b, high),
        (-b, high - c),
        (-a, c),
    ]
    form = d.board(
        d.outline(line, count, soft=False),
        -deep / 2,
        deep / 2,
        edge,
        (0, high / 2),
        inner=14 if count > 100 else 3,
    )
    form.verts[:, 1] += lean * form.verts[:, 2] / high
    return moved(form, loc)


def ribbed(points, rate=5.0, depth=0.1, sides=32, steps=None, sharp=0.7):
    """Hose or limb with rings. rate: rings per metre."""
    points = np.asarray(points, float)
    long = np.linalg.norm(np.diff(points[:, :3], axis=0), axis=1).sum()
    relief = lambda s, t: depth * (2 * np.abs(np.sin(np.pi * rate * s)) ** sharp - 1)
    return f.tube(points, steps or int(max(long * rate * 7, 24)), sides, relief=relief)


def barrel(r, long, planks=14, deep=0.07, seed=0):
    """Forearm or shin: a planked barrel that hangs from the origin down."""
    rng = np.random.default_rng(seed)
    phase = rng.uniform(0, 6, 3)
    groove = lambda s, t: -deep * (np.abs(np.sin(planks / 2 * t + 0.4 * np.sin(3 * s + phase[0]))) < 0.3) + 0.02 * np.sin(5 * s + 3 * t + phase[1])  # fmt: skip
    side = [
        (0, 0.02),
        (0.01, 0.75),
        (0.05, 0.92),
        (0.3, 1.0),
        (0.7, 0.98),
        (0.93, 0.85),
        (0.99, 0.6),
        (1, 0.02),
    ]
    form = f.lathe([(-x * long, q * r) for x, q in side], 70, 84, relief=groove)
    return f.turned(form, -90, 1)


def disc(r, deep, rings=3, seed=0):
    """Drum with a raised front, round the y axis; the origin is in its middle."""
    h = deep / 2
    side = [(-h, 0.02), (-h, 0.2 * r), (-1.12 * h, 0.24 * r)]
    for i in range(rings):
        q = r * (0.35 + 0.5 * i / max(rings - 1, 1))
        side += [(-h, q - 0.04 * r), (-1.15 * h, q), (-h, q + 0.04 * r)]
    side += [(-h, 0.95 * r), (-0.8 * h, r), (0.8 * h, r), (h, 0.95 * r), (h, 0.02)]
    return f.turned(f.lathe(side, 90, 56), 90, 2)


def hand(size=1.0, curl=0.5, seed=0, sides=10):
    """Hand that hangs down from the wrist at the origin; the palm looks at the viewer."""
    rng = np.random.default_rng(seed)
    out = [
        f.ball((0.3, 0.17, 0.36), (0, 0, -0.34)),
        f.tube([(0, 0, 0.1, 0.17), (0, 0, -0.2, 0.2)], 10, 16),
    ]
    for i, x in enumerate((-0.24, -0.08, 0.08, 0.23)):
        long = (0.42, 0.52, 0.5, 0.4)[i]
        c = curl * rng.uniform(0.7, 1.3)
        path = [(x, 0, -0.55, 0.085), (1.12 * x, -0.12 * c, -0.6 - 0.45 * long, 0.08),
                (1.15 * x, -0.42 * c, -0.6 - 0.85 * long, 0.07), (1.1 * x, -0.72 * c, -0.6 - 1.05 * long * (1 - 0.2 * c), 0.05)]  # fmt: skip
        out.append(ribbed(path, 7, 0.1, sides))
    out.append(ribbed([(0.24, -0.02, -0.2, 0.09), (0.42, -0.15, -0.42, 0.085), (0.42, -0.34 * curl - 0.1, -0.7, 0.06)], 6, 0.1, sides))  # fmt: skip
    form = f.gather(out)
    return f.Shape(form.verts * size, form.faces, form.s, form.c)


def grille(wide, high, bars, y=0.0, r=0.03, upright=0):
    """Bars inside a round frame, centred at the origin."""
    a, b = wide / 2, high / 2
    out = [
        f.tube([(-a, y, w, r), (a, y, w, r)], 4, 8)
        for w in np.linspace(-b, b, bars + 2)[1:-1]
    ]
    out += [
        f.tube([(x, y, -b, r), (x, y, b, r)], 4, 8)
        for x in np.linspace(-a, a, upright + 2)[1:-1]
    ]
    line = d.outline([(-a, -b * 0.8), (-a * 0.85, -b), (a * 0.85, -b), (a, -b * 0.8), (a, b * 0.8), (a * 0.85, b), (-a * 0.85, b), (-a, b * 0.8)], 60, soft=False)  # fmt: skip
    out.append(f.tube([(x, y - 0.01, w, 1.6 * r) for x, w in line] + [(line[0, 0], y - 0.01, line[0, 1], 1.6 * r)], 120, 10, closed=True, hint=(0, 1, 0)))  # fmt: skip
    return f.gather(out)


def bolts(places, r=0.05, way="y"):
    """Round bolt heads at the places."""
    flat = {"x": (0.5, 1, 1), "y": (1, 0.5, 1), "z": (1, 1, 0.5)}[way]
    return f.gather([f.ball(r * np.array(flat), q, 7, 10) for q in places])


def spring(a, b, r, thick, turns):
    """Coil from a to b."""
    a, b = np.array(a, float), np.array(b, float)
    way = f.unit(b - a)
    side = f.unit(np.cross(way, (0.3, 1, 0.2)))
    third = np.cross(way, side)
    t = np.linspace(0, 1, int(14 * turns))
    line = a + t[:, None] * (b - a) + r * (np.cos(t * turns * f.TAU)[:, None] * side + np.sin(t * turns * f.TAU)[:, None] * third)  # fmt: skip
    return f.tube(np.hstack([line, np.full((len(t), 1), thick)]), 2 * len(t), 7)


def drips(roots, low, high, thick=0.03, seed=0, wander=0.04):
    """Long thin drops that hang from the places. s = 0 at the root and 1 at the tip."""
    rng = np.random.default_rng(seed)
    n = len(roots)
    ways = np.stack(
        [rng.normal(0, wander, n), rng.normal(0, wander, n), -np.ones(n)], -1
    )
    long = low + (high - low) * rng.random(n) ** 2.5
    return czesci.hairs(np.asarray(roots, float), ways, long, thick * rng.uniform(0.6, 1.6, n), (0, 0, 0), 0.02, 9, 5, seed)  # fmt: skip


def rust(
    name,
    main=("#3A3E38", "#5E6C64", "#8A9A8C"),
    spots="#8A4420",
    amount=0.4,
    scale=1.0,
    **more,
):
    """Old painted metal with rust spots."""
    look = {"wrinkles": 0.7, "rough": 0.6, "patches": (spots, amount)}
    return k.paint(name, list(main), scale=scale, **{**look, **more})


def spires(places, seed=0, sides=10):
    """Thin towers with wide feet. places: (x, y, z of the foot, height, radius of the foot)."""
    out = []
    for i, (x, y, w, high, r) in enumerate(places):
        t = np.linspace(0, 1, 9)
        wide = r * (0.72 * (1 - t) ** 5 + 0.25 * (1 - t) + 0.03)
        path = np.stack([x + 0 * t, y + 0 * t, w + high * t, wide], -1)
        out.append(f.tube(path, 34, sides, relief=f.folds(6 / high, 0.18, seed + i)))
    return f.gather(out)


def loft(rows, count=120, steps=90, relief=None):
    """Upright body from rows of (height, half x, half y, power). power: 2 is an ellipse, 9 almost a box.

    relief(height, angle): change of the radius, relative.
    """
    t = np.arange(count) * f.TAU / count
    rows = f.curve(rows, steps)
    c, s = np.cos(t), np.sin(t)
    p = np.maximum(rows[:, 3:4], 1.5)
    q = (np.abs(c) ** p + np.abs(s) ** p) ** (-1 / p)
    q = q * (1 + (relief(rows[:, :1], t[None]) if relief else 0))
    a, b = (np.maximum(rows[:, i : i + 1], 1e-3) for i in (1, 2))
    v = np.stack([a * q * c, b * q * s, rows[:, :1] + 0 * q], -1).reshape(-1, 3)
    return f.Shape(
        v, f.skin(steps, count), np.repeat(rows[:, 0], count), np.zeros(len(v))
    )
