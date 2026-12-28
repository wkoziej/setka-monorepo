"""Cardboard engine: the scissors and the brush of the 2D clip, with depth.

`Theatre` takes the same calls as `Paper`. A cut becomes a piece of cardboard with a chamfer.
A brush stays paint on the surface. The order of the calls moves each piece a little towards
the camera. `stage` puts an object at its place in the depth. The camera looks along -z.
"""

import math
import random
from contextlib import contextmanager

from papier import Paper, curve, rad

PAINT = 0.0007  # paint is this much above the surface


def turned(v, yaw, pivot):
    """Turn a point around the vertical axis at pivot (x, z)."""
    c, s = math.cos(rad(yaw)), math.sin(rad(yaw))
    x, z = v[0] - pivot[0], v[2] - pivot[1]
    return (pivot[0] + x * c + z * s, v[1], pivot[1] - x * s + z * c)


def area(pts):
    return (
        sum(
            a[0] * b[1] - b[0] * a[1]
            for a, b in zip(pts, [*pts[1:], pts[0]], strict=True)
        )
        / 2
    )


def inset(pts, c):
    """Move the edges of a counter-clockwise polygon inside by c."""
    out = []
    n = len(pts)
    for i in range(n):
        a, b, d = pts[i - 1], pts[i], pts[(i + 1) % n]
        ux, uy = b[0] - a[0], b[1] - a[1]
        vx, vy = d[0] - b[0], d[1] - b[1]
        lu, lv = math.hypot(ux, uy) or 1e-9, math.hypot(vx, vy) or 1e-9
        nx, ny = -uy / lu - vy / lv, ux / lu + vx / lv
        k = max(0.5, (nx * nx + ny * ny) / 2)
        out.append((b[0] + nx * c / k, b[1] + ny * c / k))
    return out


class Theatre(Paper):
    def __init__(self, boil=0):
        super().__init__(boil)
        self.z = 0.0
        self.card = 0.04  # thickness in the units of the object

    @contextmanager
    def stage(self, z, card=None, yaw=0.0, pivot=None, seed=None):
        """An object at depth z. All that is drawn inside is its relief."""
        old, rng = (self.z, self.card), self.rng
        self.z = z
        if card is not None:
            self.card = card
        if seed is not None:
            self.rng = random.Random(str(seed))
        start = len(self.verts)
        try:
            yield
        finally:
            if yaw:
                x, pz = pivot
                self.verts[start:] = [
                    turned(v, yaw, (x, pz)) for v in self.verts[start:]
                ]
            (self.z, self.card), self.rng = old, rng

    # The pieces.

    def add(self, verts, uvs, faces, color):
        start = len(self.verts)
        self.verts += verts
        self.uvs += uvs
        self.faces += [[start + i for i in f] for f in faces]
        self.colors += [color] * len(faces)

    def mesh(self, pts, faces, color):
        """One polygon is cardboard. The bristles of a brush are paint."""
        if len(faces) == 1:
            self.slab(pts, color)
            return
        self.z += PAINT
        s = self.frame.size
        self.add(
            [(*self.frame.out(p), self.z) for p in pts],
            [(p[0] * s, p[1] * s) for p in pts],
            faces,
            color,
        )

    def slab(self, pts, color, z0=None, z1=None, chamfer=None, side=None):
        """Cardboard between z0 and z1. Without them: the next layer of the relief."""
        s = self.frame.size
        world = [self.frame.out(p) for p in pts]
        if area(world) < 0:
            world, pts = world[::-1], pts[::-1]
        layer = z1 is None
        if layer:
            xs, ys = [p[0] for p in world], [p[1] for p in world]
            small = min(max(xs) - min(xs), max(ys) - min(ys))
            t = min(self.card * s, 0.3 * small)
            z0, z1 = self.z - t, self.z + t
            self.z = z1
        c = min((z1 - z0) * 0.15, 0.02) if chamfer is None else chamfer
        top = inset(world, c)
        n = len(pts)
        uv = [(p[0] * s, p[1] * s) for p in pts]
        self.add([(*p, z1) for p in top], uv, [range(n)], color)
        run = [0.0]
        for i in range(n):
            run.append(run[-1] + math.dist(world[i], world[(i + 1) % n]))
        verts, uvs = [], []
        for i in range(n + 1):
            a, b = world[i % n], top[i % n]
            verts += [(*a, z0), (*a, z1 - c), (*b, z1)]
            uvs += [(run[i], z0), (run[i], z1 - c), (run[i], z1)]
        edge, bevel = [], []
        for i in range(n):
            q = 3 * i
            edge.append((q, q + 3, q + 4, q + 1))
            bevel.append((q + 1, q + 4, q + 5, q + 2))
        self.add(verts, uvs, edge, side or color)
        self.add(verts, uvs, bevel, color)

    def solid(self, pts, color, z0, z1, k=1, rough=0.012, side=None, chamfer=None):
        """Scissor cut with its own place in the depth."""
        if k > 1:
            pts = curve(pts, k, True)
        u = self.rng.uniform
        pts = [(x + u(-rough, rough), y + u(-rough, rough)) for x, y in pts]
        self.slab(pts, color, z0, z1, chamfer, side)

    def block(self, x0, y0, x1, y1, z0, z1, color, rough=0.012, side=None):
        self.solid(
            [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, z0, z1, 1, rough, side
        )

    def plate(self, outer, holes, color, z0, z1, side=None, edge=None):
        """A wall with rectangular holes (x0, y0, x1, y1). `edge`: the colour in the holes."""
        if area(outer) < 0:
            outer = outer[::-1]
        ring = list(outer)
        for x0, y0, x1, y1 in holes:  # a bridge joins each hole with the outside
            hole = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
            i, j = min(
                ((i, j) for i in range(len(outer)) for j in range(4)),
                key=lambda q: math.dist(outer[q[0]], hole[q[1]]),
            )
            at = ring.index(outer[i])
            ring[at : at + 1] = [
                outer[i],
                *hole[j:],
                *hole[: j + 1],
                outer[i],
            ]
        s = self.frame.size
        self.add(
            [(*self.frame.out(p), z1) for p in ring],
            [(p[0] * s, p[1] * s) for p in ring],
            [range(len(ring))],
            color,
        )
        loops = [(outer, side or color)] + [
            ([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], edge or color)
            for x0, y0, x1, y1 in holes
        ]
        for loop, paint in loops:
            for a, b in zip(loop, [*loop[1:], loop[0]], strict=True):
                self.quad([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], paint)

    def quad(self, pts, color):
        """A flat piece with corners (x, y, z). x and y are in the units of the object."""
        world = [(*self.frame.out(p[:2]), p[2]) for p in pts]
        a, b, d = world[0], world[1], world[-1]
        w, h = math.dist(a, b), math.dist(a, d)
        u = self.rng.uniform(0, 3)
        self.add(
            world,
            [(u, 0), (u + w, 0), (u + w, h), (u, h)][: len(pts)],
            [range(len(pts))],
            color,
        )

    def tube(self, pts, r, color, sides=6, tip=1.0, flat=1.0):
        """A stick or a wire through the points (x, y, z). `tip`: the thickness at the end."""
        way = [(*self.frame.out(p[:2]), p[2]) for p in pts]
        r *= self.frame.size
        n = len(way)
        verts, uvs = [], []
        run = 0.0
        for i, w in enumerate(way):
            a, b = way[max(0, i - 1)], way[min(n - 1, i + 1)]
            d = [b[m] - a[m] for m in range(3)]
            size = math.sqrt(sum(v * v for v in d)) or 1e-9
            d = [v / size for v in d]
            up = (0, 0, 1) if abs(d[2]) < 0.9 else (0, 1, 0)
            u = (
                d[1] * up[2] - d[2] * up[1],
                d[2] * up[0] - d[0] * up[2],
                d[0] * up[1] - d[1] * up[0],
            )
            size = math.sqrt(sum(v * v for v in u))
            u = [v / size for v in u]
            v = (
                u[1] * d[2] - u[2] * d[1],
                u[2] * d[0] - u[0] * d[2],
                u[0] * d[1] - u[1] * d[0],
            )
            q = r * (1 + (tip - 1) * i / max(1, n - 1))
            if i:
                run += math.dist(way[i - 1], w)
            for k in range(sides):
                a = 2 * math.pi * k / sides
                c, e = math.cos(a) * q, math.sin(a) * q * flat
                verts.append(tuple(w[m] + u[m] * c + v[m] * e for m in range(3)))
                uvs.append((q * a, run))
        faces = [range(sides)[::-1], range((n - 1) * sides, n * sides)]
        for i in range(n - 1):
            for k in range(sides):
                m = (k + 1) % sides
                faces.append(
                    (
                        i * sides + k,
                        i * sides + m,
                        (i + 1) * sides + m,
                        (i + 1) * sides + k,
                    )
                )
        self.add(verts, uvs, faces, color)

    def lathe(self, profile, x, y, z, color, n=9, turn=0.3):
        """A round thing. `profile`: (radius, height) from the bottom to the top."""
        s = self.frame.size
        verts, uvs = [], []
        for r, h in profile:
            for k in range(n):
                a = turn + 2 * math.pi * k / n
                verts.append(
                    (
                        *self.frame.out((x + r * math.cos(a), y + h)),
                        z + r * s * math.sin(a),
                    )
                )
                uvs.append((r * s * a, h * s))
        faces = [range(n), range((len(profile) - 1) * n, len(profile) * n)[::-1]]
        for i in range(len(profile) - 1):
            for k in range(n):
                m = (k + 1) % n
                faces.append((i * n + k, (i + 1) * n + k, (i + 1) * n + m, i * n + m))
        self.add(verts, uvs, faces, color)

    def ball(self, x, y, z, r, color, n=8, rows=5):
        profile = [
            (
                max(0.001, r * math.sin(math.pi * i / rows)),
                -r * math.cos(math.pi * i / rows),
            )
            for i in range(rows + 1)
        ]
        self.lathe(profile, x, y, z, color, n)

    def brush(self, pts, width, color, dry=0.2, k=10, upto=1.0):
        """Wide strokes without dry ends were pieces of paper: here they are cardboard."""
        if dry or width * self.frame.size < 0.03 or upto < 1:
            super().brush(pts, width, color, dry, k, upto)
            return
        line = curve(pts, 5) if len(pts) > 2 else list(pts)
        n = len(line) - 1
        left, right = [], []
        for i, (x, y) in enumerate(line):
            (ax, ay), (bx, by) = line[max(0, i - 1)], line[min(n, i + 1)]
            d = math.hypot(bx - ax, by - ay) or 1
            w = width / 2 * self.rng.uniform(0.9, 1.05)
            left.append((x - (by - ay) / d * w, y + (bx - ax) / d * w))
            right.append((x + (by - ay) / d * w, y - (bx - ax) / d * w))
        self.slab(right + left[::-1], color)
