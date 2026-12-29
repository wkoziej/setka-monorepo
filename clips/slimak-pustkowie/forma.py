# ABOUTME: Pure geometry of the wasteland snail clip: curves, tubes, shells and lathes.
# ABOUTME: Needs only numpy, so the tests run without Blender.
"""Local axes: x = ahead, -y = to the viewer, z = up. A shell faces the viewer."""

import itertools
from dataclasses import dataclass

import numpy as np

TAU = 2 * np.pi


@dataclass
class Shape:
    verts: np.ndarray
    faces: list
    s: np.ndarray  # position along the form: metres in a tube, whorls in a shell
    c: np.ndarray  # position around the form: 1 = outer side, -1 = inner side


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def curve(points, n):
    """Catmull-Rom curve through the points. Each point can have any number of values."""
    p = np.asarray(points, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    x = np.linspace(0, len(p) - 3, n)
    i = np.minimum(x.astype(int), len(p) - 4)
    t = (x - i)[:, None]
    a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]
    return 0.5 * (
        2 * b
        + (c - a) * t
        + (2 * a - 5 * b + 4 * c - d) * t**2
        + (3 * b - a - 3 * c + d) * t**3
    )


def folds(rate, depth, seed=0, sharp=0.6):
    """Irregular rings: skin, cloth or growth lines. `rate` is the number of rings per unit."""
    rng = np.random.default_rng(seed)
    p = rng.uniform(0, TAU, 6)

    def f(s, t):
        drift = 0.9 * np.sin(t + p[0]) + 0.6 * np.sin(2 * t + p[1] + s * rate * 0.7)
        drift = drift + 1.1 * np.sin(s * rate * 1.3 + p[2])
        wave = np.abs(np.sin(np.pi * rate * s + drift + p[3])) ** sharp
        swell = 0.65 + 0.35 * np.sin(3 * t + p[4] + s * rate * 1.9)
        return depth * (2 * wave - 1) * swell

    return f


def cloth(rate, depth, seed=0):
    """Folds of cloth: sharp ridges, deep soft valleys and small creases on them."""
    big, small = (
        folds(rate, depth, seed, 0.8),
        folds(rate * 2.7, depth * 0.4, seed + 100, 0.5),
    )
    return lambda s, t: -big(s, t) - small(s, t)


def flipped(faces):
    """The same faces, looking the other way."""
    return [tuple(reversed(face)) for face in faces]


def skin(rings, sides, closed=False):
    """Faces between the rings. Closed: a ring of rings. Else each end gets one face."""
    faces = []
    for i in range(rings if closed else rings - 1):
        for j in range(sides):
            k = (j + 1) % sides
            a, b = i * sides, (i + 1) % rings * sides
            faces.append((a + j, a + k, b + k, b + j))
    if not closed:
        faces.append(tuple(reversed(range(sides))))
        faces.append(tuple(range((rings - 1) * sides, rings * sides)))
    return faces


ROUND = 8  # rings in a round end


def round_ends(path, steps=ROUND):
    """Adds half balls at the two ends of a path of (x, y, z, radius)."""
    a = np.linspace(np.pi / 2, 0, steps, endpoint=False)[:, None]
    a[0] -= 0.02
    parts = []
    for end, near in ((path[0], path[1]), (path[-1], path[-2])):
        out = unit(end[:3] - near[:3])
        parts.append(
            np.hstack([end[:3] + out * end[3] * np.sin(a), end[3] * np.cos(a)])
        )
    return np.vstack([parts[0], path, parts[1][::-1]])


def tube(
    points,
    steps=80,
    sides=40,
    wide=1.0,
    relief=None,
    hint=(0, 0, 1),
    wall=0.0,
    depth=0.0,
    closed=False,
):
    """Tube through points of (x, y, z, radius). `wide` scales it across `hint`.

    With a `wall` (part of the radius) the last end is open and hollow down to `depth`.
    `closed`: a ring; its last point is its first point.
    """
    path = curve(points, steps + 1)[:-1] if closed else round_ends(curve(points, steps))
    if wall:
        path = path[:-ROUND]
    path[:, 3] = np.maximum(path[:, 3], 1e-4)
    centre = path[:, :3]
    if closed:
        tangent = unit(np.roll(centre, -1, 0) - np.roll(centre, 1, 0))
    else:
        tangent = unit(np.gradient(centre, axis=0))
    normal = np.empty_like(tangent)
    last = np.asarray(hint, float)
    if abs(last @ tangent[0]) > 0.95:
        last = np.array([1.0, 0, 0])
    for i, t in enumerate(tangent):
        last = last - t * (last @ t)
        last = last / np.linalg.norm(last)
        normal[i] = last
    side = np.cross(tangent, normal)
    along = np.concatenate(
        [[0], np.cumsum(np.linalg.norm(np.diff(centre, axis=0), axis=1))]
    )
    s, t = np.meshgrid(along, np.arange(sides) * TAU / sides, indexing="ij")
    r = path[:, 3:4] * (1 + (relief(s, t) if relief else 0))
    if wall:
        inside = np.flatnonzero(along >= along[-1] - depth)[::-1]
        order = np.concatenate([np.arange(len(path)), inside])
        r = np.vstack([r, r[inside] * (1 - wall)])
        centre, normal, side, s, t = (a[order] for a in (centre, normal, side, s, t))
    verts = (
        centre[:, None]
        + (r * np.cos(t))[..., None] * normal[:, None]
        + (r * np.sin(t) * wide)[..., None] * side[:, None]
    )
    return Shape(
        verts.reshape(-1, 3), skin(len(r), sides, closed), s.ravel(), np.cos(t).ravel()
    )


def whorl(growth):
    """Tube radius, relative to the spiral radius, at which neighbour whorls touch."""
    return (growth - 1) / (growth + 1)


def shell(
    radius,
    turns=4,
    growth=2.5,
    spire=0.0,
    deep=1.0,
    end=0.0,
    relief=None,
    turn=1,
    steps=90,
    sides=48,
):
    """Spiral shell round the y axis. `end` is the angle of the opening, `turn` the direction."""
    k = whorl(growth)
    s1 = np.linspace(0, turns, int(turns * steps) + 1)
    big = radius / (1 + k)
    s, t = np.meshgrid(s1, np.arange(sides) * TAU / sides, indexing="ij")
    ring = big * growth ** (s - turns)
    a = end + turn * TAU * (s - turns)
    r = k * ring * (1 + (relief(s, t) if relief else 0))
    out = ring + r * np.cos(t)
    y = -spire * (big - ring) + r * deep * np.sin(t)
    verts = np.stack([out * np.cos(a), y, out * np.sin(a)], -1)
    faces = skin(len(s1), sides)
    return Shape(
        verts.reshape(-1, 3),
        faces if turn > 0 else flipped(faces),
        s.ravel(),
        np.cos(t).ravel(),
    )


def lathe(profile, steps=80, sides=64, relief=None, hollow=False):
    """Body turned round the x axis from a profile of (x, radius). `hollow` has no end faces."""
    p = curve(profile, steps)
    p[:, 1] = np.maximum(p[:, 1], 1e-4)
    s, t = np.meshgrid(p[:, 0], np.arange(sides) * TAU / sides, indexing="ij")
    r = p[:, 1:2] * (1 + (relief(s, t) if relief else 0))
    verts = np.stack([s, r * np.sin(t), r * np.cos(t)], -1)
    faces = skin(len(p), sides)
    if hollow:
        faces = faces[:-2]
    return Shape(verts.reshape(-1, 3), flipped(faces), s.ravel(), np.cos(t).ravel())


def fuzz(shape, count, length, seed=0):
    """Short felt hairs on a form. Each hair is one thin triangle."""
    rng = np.random.default_rng(seed)
    quads = np.array([q for q in shape.faces if len(q) == 4])
    a, b, c, d = (shape.verts[quads[:, i]] for i in range(4))
    normal = np.cross(c - a, d - b)
    area = np.linalg.norm(normal, axis=1)
    pick = rng.choice(len(quads), count, p=area / area.sum())
    u, v = rng.random((2, count, 1))
    root = (a[pick] * (1 - u) + b[pick] * u) * (1 - v) + (
        d[pick] * (1 - u) + c[pick] * u
    ) * v
    way = unit(unit(normal[pick]) + rng.normal(0, 0.45, (count, 3)))
    side = unit(np.cross(way, rng.normal(0, 1, (count, 3)))) * length * 0.05
    tip = root + way * length * rng.uniform(0.4, 1.3, (count, 1))
    verts = np.stack([root - side, root + side, tip], 1).reshape(-1, 3)
    faces = np.arange(count * 3).reshape(-1, 3).tolist()
    return Shape(
        verts, faces, np.repeat(shape.s[quads[pick, 0]], 3), np.ones(count * 3)
    )


def pebbles(count, area, sizes, seed=0):
    """Small stones on the ground, in the area (x0, x1, y0, y1)."""
    rng = np.random.default_rng(seed)
    corners = np.array(
        [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float
    )
    sides = [
        (0, 2, 4),
        (2, 1, 4),
        (1, 3, 4),
        (3, 0, 4),
        (2, 0, 5),
        (1, 2, 5),
        (3, 1, 5),
        (0, 3, 5),
    ]
    size = sizes[0] * (sizes[1] / sizes[0]) ** (rng.random((count, 1, 1)) ** 3)
    a = rng.uniform(0, TAU, count)
    turn = np.stack([np.cos(a), -np.sin(a), np.sin(a), np.cos(a)], -1).reshape(-1, 2, 2)
    verts = corners * rng.uniform(0.6, 1.2, (count, 6, 1)) * size
    verts[..., :2] = np.einsum("nij,nkj->nki", turn, verts[..., :2])
    verts[..., 0] += rng.uniform(area[0], area[1], (count, 1))
    verts[..., 1] += rng.uniform(area[2], area[3], (count, 1))
    faces = (
        (np.array(sides)[None] + 6 * np.arange(count)[:, None, None])
        .reshape(-1, 3)
        .tolist()
    )
    return Shape(
        verts.reshape(-1, 3),
        faces,
        np.repeat(rng.random(count), 6),
        np.zeros(count * 6),
    )


def along(verts, points):
    """Where the points lie on a limb: (place from root 0 to tip 1, nearness from 0 to 1)."""
    path = curve(points, 60)
    best = np.full(len(verts), np.inf)
    place, near = np.zeros(len(verts)), np.zeros(len(verts))
    for i, (a, b) in enumerate(itertools.pairwise(path)):
        way = b[:3] - a[:3]
        t = np.clip((verts - a[:3]) @ way / (way @ way), 0, 1)
        gap = np.linalg.norm(verts - a[:3] - t[:, None] * way, axis=1)
        closer = gap < best
        best[closer] = gap[closer]
        place[closer] = (i + t[closer]) / (len(path) - 1)
        radius = a[3] + t[closer] * (b[3] - a[3])
        near[closer] = gap[closer] / (radius + 0.1)
    x = np.clip(2.2 - near, 0, 1)
    return place, x * x * (3 - 2 * x)


# --- parts of machines and landscape ---
def ring(rx, rz, r, start=0.0, stop=360.0, n=40):
    """Points of an arc in the plane of a wheel, for tube()."""
    a = np.radians(np.linspace(start, stop, n))
    return [(rx * np.cos(t), 0, rz * np.sin(t), r) for t in a]


def mirrored(points):
    return [(x, -y, z, *rest) for x, y, z, *rest in points]


def gather(shapes):
    """One shape from many."""
    first = np.cumsum([0] + [len(p.verts) for p in shapes])
    return Shape(
        np.vstack([p.verts for p in shapes]),
        [tuple(int(v + n) for v in q) for n, p in zip(first, shapes) for q in p.faces],
        np.concatenate([p.s for p in shapes]),
        np.concatenate([p.c for p in shapes]),
    )


def turned(shape, degrees, axis, loc=(0, 0, 0)):
    """Turned round an axis (0, 1, 2 = x, y, z), then moved to `loc`."""
    a = np.radians(degrees)
    i, j = (axis + 1) % 3, (axis + 2) % 3
    v = shape.verts.copy()
    v[:, i] = shape.verts[:, i] * np.cos(a) - shape.verts[:, j] * np.sin(a)
    v[:, j] = shape.verts[:, i] * np.sin(a) + shape.verts[:, j] * np.cos(a)
    return Shape(v + loc, shape.faces, shape.s, shape.c)


def upright(shape, loc=(0, 0, 0)):
    """The x axis of the form points to the sky."""
    return turned(shape, -90, 1, loc)


def box(size, loc=(0, 0, 0)):
    corners = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)])
    faces = [
        (0, 1, 3, 2),
        (4, 6, 7, 5),
        (0, 4, 5, 1),
        (2, 3, 7, 6),
        (0, 2, 6, 4),
        (1, 5, 7, 3),
    ]
    return Shape(corners * np.array(size) / 2 + loc, faces, np.zeros(8), np.zeros(8))


def ball(size=1.0, loc=(0, 0, 0), steps=24, sides=24):
    """Ellipsoid; `size` is one radius or three."""
    a = np.linspace(-np.pi / 2, np.pi / 2, 13)
    p = lathe(np.stack([np.sin(a), np.cos(a)], -1), steps, sides)
    return Shape(p.verts * size + loc, p.faces, p.s, p.c)


def egg(radius, half, steps=90, sides=80):
    """Whole egg with a thinner top. It has the same outside as eggshell()."""
    a = np.linspace(-np.pi / 2, np.pi / 2, 25)
    profile = np.stack(
        [half * np.sin(a), radius * np.cos(a) * (1 - 0.13 * np.sin(a))], -1
    )
    return upright(lathe(profile, steps, sides))


def plate(r0, r1, start, stop, thick, n=60):
    """Flat sector in the plane of a wheel."""
    a = np.radians(np.linspace(start, stop, n))
    way = np.stack([np.cos(a), np.zeros(n), np.sin(a)], -1)
    h = np.array([0, thick / 2, 0])
    rings = np.stack([way * r0 - h, way * r0 + h, way * r1 + h, way * r1 - h], 1)
    return Shape(
        rings.reshape(-1, 3),
        flipped(skin(n, 4)),
        np.repeat(a, 4),
        np.tile([0, 0, 1, 1], n),
    )


def eggshell(radius, half, upper, wall=0.06, steps=40, sides=96, crack=0.18):
    """The lower or the upper part of an open egg. s = 1 at the zigzag of the crack."""
    t = np.arange(sides) * TAU / sides
    zig = np.abs((t * 9 / TAU * 2) % 2 - 1) + 0.35 * np.abs((t * 23 / TAU * 2) % 2 - 1)
    edge = 0.22 + crack * (zig - 0.6)  # height of the crack, in half heights
    end = np.arcsin(edge)  # latitude
    u = np.linspace(0, 1, steps)[:, None]
    pole = np.pi / 2 if upper else -np.pi / 2
    lat = pole * 0.999 * (1 - u) + end * u
    narrow = 1 - 0.13 * np.sin(lat)  # the top of an egg is thinner
    layers = []
    for scale in (1.0, 1 - wall):
        x = radius * scale * np.cos(lat) * narrow
        z = half * np.sin(lat) * (1 if scale == 1 else 1 - wall * (1 - u))
        layers.append(np.stack([x * np.cos(t), x * np.sin(t), z], -1))
    verts = np.vstack([layers[0], layers[1][::-1]])
    faces = skin(2 * steps, sides)
    s = np.vstack([np.repeat(u, sides, 1), np.repeat(u[::-1], sides, 1)])
    c = np.repeat([[1.0], [-1.0]], steps, 0) * np.ones(sides)
    return Shape(
        verts.reshape(-1, 3), flipped(faces) if upper else faces, s.ravel(), c.ravel()
    )


def wave_row(length, height=1.0, depth=3.0, seed=0, step=0.25):
    """One wave of the painted sea: a long ridge with sharp peaks. c = 1 at the crest."""
    rng = np.random.default_rng(seed)
    x = np.arange(-length / 2, length / 2 + step, step)
    crest = 0.35 + 0.05 * np.sin(x * 0.9 + rng.uniform(0, TAU))
    for at in np.arange(-length / 2, length / 2, 9.0) + rng.uniform(0, 7):
        at += rng.uniform(-2.5, 2.5)
        crest += rng.uniform(0.35, 0.75) * np.exp(-np.abs(x - at) / rng.uniform(1, 2))
    across = np.array(
        [
            (-1, 0),
            (-0.55, 0.22),
            (-0.2, 0.62),
            (-0.05, 0.93),
            (0, 1),
            (0.05, 0.93),
            (0.25, 0.5),
            (0.6, 0.15),
            (1, 0),
        ]
    )
    z = crest[:, None] * across[:, 1] * height
    y = np.broadcast_to(across[:, 0] * depth, z.shape)
    verts = np.stack([np.repeat(x[:, None], len(across), 1), y, z], -1).reshape(-1, 3)
    n, m = z.shape
    i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel()
    faces = np.stack([i, i + m, i + m + 1, i + 1], -1).tolist()
    return Shape(verts, faces, np.repeat(x, m), np.tile(across[:, 1], n))
