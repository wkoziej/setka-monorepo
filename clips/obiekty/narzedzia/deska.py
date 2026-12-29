# ABOUTME: Boards with any outline, carved ornament and strings, for instruments and machine plates.
# ABOUTME: A board lies in the plane x-z and faces the viewer; s = 0 in its middle and 1 at its edge.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import zielnik as z


def outline(points, count=160, soft=True):
    """Closed line through (x, z) points with even steps. soft: a curve, else straight sides."""
    p = np.array([*points, points[0]], float)
    if soft:
        p = f.curve(np.vstack([p[-2], p, p[1]]), 40 * len(p))
        n = 40 * len(points)
        start = np.argmin(np.linalg.norm(p[: len(p) // 3] - points[0], axis=1))
        p = np.vstack([p[start : start + n + 60]])
        end = 60 + np.argmin(np.linalg.norm(p[60:] - p[0], axis=1))
        p = np.vstack([p[:end], p[0]])
    way = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    at = np.linspace(0, way[-1], count, endpoint=False)
    return np.stack([np.interp(at, way, p[:, i]) for i in (0, 1)], -1)


def board(line, front, back, edge=0.06, centre=None, bulge=0.0, inner=14):
    """Solid board between y = front and y = back. bulge: how far the middle comes to the viewer."""
    line = np.asarray(line, float)
    centre = line.mean(0) if centre is None else np.array(centre, float)
    size = np.linalg.norm(line - centre, axis=1).mean()
    e = edge / size
    q = np.linspace(0.02, 1 - e, inner)
    rows = [(a, front - bulge * (1 - a**2)) for a in q]
    rows += [(1 - 0.3 * e, front + 0.3 * edge), (1, front + edge)]
    rows += [(1, y) for y in np.linspace(front + edge, back - edge, 8)[1:]]
    rows += [(1 - 0.3 * e, back - 0.3 * edge), (1 - e, back), (0.5, back), (0.02, back)]
    n = len(line)
    verts, s = [], []
    for a, y in rows:
        ring = centre + a * (line - centre)
        verts.append(np.stack([ring[:, 0], np.full(n, y), ring[:, 1]], -1))
        s.append(np.full(n, a))
    v = np.vstack(verts)
    faces = f.skin(len(rows), n)
    turn = np.cross(line - centre, np.roll(line, -1, 0) - centre).sum()
    if turn > 0:
        faces = f.flipped(faces)
    return f.Shape(v, faces, np.concatenate(s), np.zeros(len(v)))


def beads(line, y, r, step):
    """Small balls along a closed line of (x, z): a beaded or stitched edge."""
    way = np.linalg.norm(np.diff(np.vstack([line, line[:1]]), axis=0), axis=1).sum()
    spots = outline(line, int(way / step), soft=False)
    return f.gather([f.ball(r, (a, y, b), 6, 8) for a, b in spots])


def coil(r, thick, turns, steps=20):
    """Flat spiral in the plane x-z, from the middle to radius r."""
    a = np.linspace(0.6, turns * f.TAU, int(turns * steps))
    q = r * a / a[-1]
    return f.tube(
        np.stack([q * np.cos(a), 0 * a, q * np.sin(a), 0 * a + thick], -1),
        len(a) * 2,
        8,
    )


def dial(r, seed=0):
    """Round boss with raised rings, towards the viewer."""
    rng = np.random.default_rng(seed)
    h = 0.18 * r
    side = [
        (-h, 0.02),
        (-0.2 * h, 0.25),
        (-1.1 * h, 0.42),
        (-0.3 * h, 0.55),
        (-1.3 * h, 0.75),
        (-0.8 * h, 0.95),
        (h, 1.0),
    ]
    side = [(x * rng.uniform(0.8, 1.2), q * r) for x, q in side]
    return f.turned(f.lathe(side, 40, 32, hollow=True), 90, 2)


def strings(low, high, count, r):
    """Straight strings from the bar low = (a, b) to the bar high = (a, b); a and b are points."""
    out = []
    for t in np.linspace(0, 1, count):
        a, b = (np.array(q[0]) * (1 - t) + np.array(q[1]) * t for q in (low, high))
        out.append(f.tube([(*a, r), (*b, r)], 4, 6))
    return f.gather(out)


def swirls(line, count, sizes, y, r, seed=0, clear=None):
    """Raised spirals spread inside a line of (x, z). clear(x, z): True where none may be."""
    rng = np.random.default_rng(seed)
    low, high = line.min(0), line.max(0)
    done, out = [], []
    for _ in range(count * 60):
        a, b = rng.uniform(low, high)
        q = rng.uniform(*sizes)
        way = np.arctan2(line[:, 1] - b, line[:, 0] - a)
        inside = abs(np.diff(np.unwrap(np.append(way, way[0]))).sum()) > 3
        if not inside or np.linalg.norm(line - (a, b), axis=1).min() < q * 1.15:
            continue
        if clear and clear(a, b):
            continue
        if any(np.hypot(a - c, b - d) < 1.08 * (q + e) for c, d, e in done):
            continue
        done.append((a, b, q))
        form = f.turned(
            coil(q, r, rng.uniform(1.8, 2.8)), rng.uniform(0, 360), 1, (a, y, b)
        )
        if rng.random() < 0.5:
            form.verts[:, 0] = 2 * a - form.verts[:, 0]
        out.append(form)
        if len(out) == count:
            break
    return f.gather(out)


def carved(
    name,
    colors,
    ridge,
    dark="#160E0A",
    scale=2.0,
    rings=0.0,
    depth=0.06,
    rough=0.65,
    metal=0.0,
    wear=None,
):
    """Surface with carved circles. scale: circles per metre. rings: number of round lines from s = 0 to 1.

    wear: a second color in large spots.
    """
    n = k.shader(name)
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    s = n("ShaderNodeAttribute", out=2, attribute_name="s")
    noise = lambda rate, detail=6.0: n(
        "ShaderNodeTexNoise", {0: place, 2: rate, 3: detail, 4: 0.65}
    )
    big, fine = noise(0.8), noise(9.0)
    height = None
    for rate, lines, share in ((scale, 26.0, 0.6), (2.7 * scale, 13.0, 0.4)):
        cell = n("ShaderNodeTexVoronoi", {0: place, 2: rate}, out=0)
        wave = n(
            "ShaderNodeMath", {0: n.math("MULTIPLY", cell, lines)}, operation="SINE"
        )
        layer = n.math("MULTIPLY", n.span(wave, -0.5, 0.6), share)
        height = n.math("ADD", height, layer) if height else layer
    if rings:
        wave = n(
            "ShaderNodeMath",
            {0: n.math("MULTIPLY", s, rings * f.TAU)},
            operation="SINE",
        )
        height = n.math(
            "ADD",
            n.math("MULTIPLY", height, 0.6),
            n.math("MULTIPLY", n.span(wave, -0.5, 0.6), 0.45),
        )
    m = len(colors)
    tone = n.math("ADD", n.math("MULTIPLY", big, 0.65), n.math("MULTIPLY", fine, 0.35))
    color = n.ramp(tone, [(0.36 + 0.3 * i / (m - 1), h) for i, h in enumerate(colors)])
    if wear:
        color = n.mix(n.span(noise(1.7, 9.0), 0.5, 0.6), color, k.rgba(wear))
    color = n.mix(
        n.math("MULTIPLY", n.span(height, 0.45, 0.1), 0.85), color, k.rgba(dark)
    )
    color = n.mix(
        n.math("MULTIPLY", n.span(height, 0.62, 0.95), 0.6), color, k.rgba(ridge)
    )
    full = n.math("ADD", height, n.math("MULTIPLY", fine, 0.35))
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": rough,
            "Metallic": metal,
            "Specular IOR Level": 0.35,
            "Normal": n("ShaderNodeBump", {0: 0.9, 1: depth, 3: full}),
        },
    )
    return z.finish(n, skin)
