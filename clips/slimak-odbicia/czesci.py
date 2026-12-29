# ABOUTME: Small parts of the reflection clips: hair, machine crust, stones in the air, wire, chain.
# ABOUTME: Pure geometry on top of rzezba.py and forma.py of the wasteland clip.
import numpy as np

import rzezba  # noqa: F401  it opens the way to the wasteland modules
import forma as f

TAU = 2 * np.pi


def sow(shape, count, where=None, seed=0):
    """Random places on a form: (places, normals). where(places, normals) says which are allowed."""
    rng = np.random.default_rng(seed)
    quads = np.array([q for q in shape.faces if len(q) == 4])
    a, b, c, d = (shape.verts[quads[:, i]] for i in range(4))
    normal = np.cross(c - a, d - b)
    area = np.linalg.norm(normal, axis=1)
    normal /= np.maximum(area, 1e-12)[:, None]
    middle = (a + b + c + d) / 4
    if where is not None:
        area = area * where(middle, normal)
    pick = rng.choice(len(quads), count, p=area / area.sum())
    u, v = rng.random((2, count, 1))
    place = (a[pick] * (1 - u) + b[pick] * u) * (1 - v) + (
        d[pick] * (1 - u) + c[pick] * u
    ) * v
    return place, normal[pick]


def hairs(
    roots, ways, lengths, thick, bend=(0, 0, 0), curl=0.0, steps=6, sides=3, seed=0
):
    """Thin horns from the roots. bend: where the tips fall to. curl: waves, in parts of the length.

    s = 0 at the root and 1 at the tip.
    """
    rng = np.random.default_rng(seed)
    n = len(roots)
    long = (np.ones(n) * lengths)[:, None, None]
    t = np.linspace(0, 1, steps)[None, :, None]
    ways = f.unit(np.asarray(ways, float))
    side = f.unit(np.cross(ways, rng.normal(0, 1, (n, 3))))
    third = np.cross(ways, side)
    phase = rng.uniform(0, TAU, (n, 1, 1))
    turns = rng.uniform(0.8, 1.8, (n, 1, 1))
    line = roots[:, None] + long * (t * ways[:, None] + t**2 * np.asarray(bend, float))
    if curl:
        a = phase + TAU * turns * t
        line = line + long * curl * t * (
            np.sin(a) * side[:, None] + np.cos(1.3 * a) * third[:, None]
        )
    r = (np.ones(n) * thick)[:, None, None] * (1 - 0.96 * t**1.3)
    angles = np.arange(sides) * TAU / sides
    ring = (
        np.cos(angles)[None, None, :, None] * side[:, None, None]
        + np.sin(angles)[None, None, :, None] * third[:, None, None]
    )
    verts = line[:, :, None] + r[:, :, None] * ring
    first = (
        np.arange(n)[:, None, None] * steps + np.arange(steps - 1)[None, :, None]
    ) * sides
    j = np.arange(sides)[None, None]
    j1 = (np.arange(sides)[None, None] + 1) % sides
    faces = np.stack(
        [first + j, first + j1, first + sides + j1, first + sides + j], -1
    ).reshape(-1, 4)
    return f.Shape(verts.reshape(-1, 3), faces.tolist(),
                   np.tile(np.repeat(np.linspace(0, 1, steps), sides), n), np.repeat(rng.random(n), steps * sides))  # fmt: skip


def _parts():
    """Small machine parts that stand on the plane z = 0."""
    up = f.upright
    ribbed = lambda s, t: 0.16 * np.sign(np.sin(s * 26))
    return [
        f.box((1.0, 0.6, 0.5), (0, 0, 0.2)),
        f.box((1.5, 0.35, 0.4), (0, 0, 0.15)),
        f.gather(
            [f.box((0.8, 0.8, 0.3), (0, 0, 0.1)), f.box((0.4, 0.4, 0.4), (0, 0, 0.3))]
        ),
        up(
            f.lathe(
                [(0, 0), (0, 0.5), (0.25, 0.5), (0.3, 0.32), (0.55, 0.3), (0.6, 0)],
                26,
                14,
            )
        ),
        up(
            f.lathe(
                [(0, 0.55), (0.3, 0.55), (0.32, 0.4), (0.1, 0.36), (0.08, 0)], 24, 16
            )
        ),
        f.tube([(-0.9, 0, 0.18, 0.2), (0.9, 0, 0.18, 0.2)], 40, 10, relief=ribbed),
        f.tube(
            [
                (-0.7, 0, 0, 0.12),
                (-0.55, 0, 0.45, 0.12),
                (0.4, 0, 0.5, 0.12),
                (0.7, 0.2, 0, 0.12),
            ],
            16,
            8,
        ),
        f.ball((0.4, 0.4, 0.3), (0, 0, 0.12), 9, 10),
    ]


def crust(places, normals, sizes, seed=0, along=None):
    """A crust of machine parts on a surface. along: the direction in which long parts lie."""
    rng = np.random.default_rng(seed)
    parts, out = _parts(), []
    sizes = np.ones(len(places)) * sizes
    for p, n, q in zip(places, normals, sizes, strict=True):
        form = parts[rng.integers(len(parts))]
        way = (
            rng.normal(0, 1, 3)
            if along is None or rng.random() < 0.35
            else np.asarray(along, float)
        )
        x = f.unit(np.cross(np.cross(n, way), n) + 1e-9)
        y = np.cross(n, x)
        verts = form.verts * q * rng.uniform(0.7, 1.3, 3)
        out.append(f.Shape(p + verts @ np.stack([x, y, n]), form.faces, form.s, form.c))
    return f.gather(out)


def stones(count, low, high, sizes, seed=0, clear=None, power=4.0):
    """Balls in the air between two corners. clear(places): True where no ball may be."""
    rng = np.random.default_rng(seed)
    low, high = np.array(low, float), np.array(high, float)
    place = rng.uniform(low, high, (count, 3))
    if clear is not None:
        place = place[~clear(place)]
    out = []
    for i, p in enumerate(place):
        q = sizes[0] * (sizes[1] / sizes[0]) ** (rng.random() ** power)
        big = q > 0.3 * sizes[1]
        form = f.ball(
            q * rng.uniform(0.85, 1.1, 3), p, 24 if big else 9, 24 if big else 9
        )
        form.s[:] = i
        out.append(form)
    return f.gather(out)


def streaks(count, low, high, way, long, thick, seed=0):
    """Thin lines of rain, all in the direction `way`."""
    rng = np.random.default_rng(seed)
    place = rng.uniform(low, high, (count, 3))
    return hairs(
        place,
        np.tile(way, (count, 1)),
        rng.uniform(0.3, 1, count) * long,
        thick,
        steps=3,
        seed=seed,
    )


def wire(points, r, steps=60, sides=10, **more):
    return f.tube([(*p, r) for p in points], steps, sides, **more)


def chain(links, size):
    """A chain that hangs down from the origin."""
    out = []
    for i in range(links):
        link = f.tube(
            f.ring(0.5 * size, 0.85 * size, 0.16 * size, n=25),
            40,
            8,
            closed=True,
            hint=(0, 1, 0),
        )
        out.append(
            f.turned(
                link, 90 * (i % 2) + 11 * np.sin(i), 2, (0, 0, -1.25 * size * (i + 0.5))
            )
        )
    return f.gather(out)


def spread(count, seed=0):
    """Even directions on a ball."""
    i = np.arange(count) + 0.5
    z, a = 1 - 2 * i / count, i * np.pi * (1 + 5**0.5) + seed
    q = np.sqrt(1 - z * z)
    return np.stack([q * np.cos(a), q * np.sin(a), z], -1)
