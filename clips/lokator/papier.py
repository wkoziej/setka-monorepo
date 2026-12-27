"""Paper engine: crooked cuts and dry brush. Pure Python geometry, drawn in layers.

One drawing is one mesh. The order of the calls is the order of the layers.
"""

import math
import random
from contextlib import contextmanager

PAPER = "#DDD0B6"
WHITE = "#F3EAD7"
BLACK = "#22201F"
RED = "#B23A26"  # only the tenant and the heart
DARK_RED = "#7E2619"
BLUE = "#7C8F92"
NIGHT = "#3A4B52"
SKIN = "#DB9A7E"  # only the nose
SUN = "#EDB51F"  # only light

rad = math.radians


def bend(a, b, l1, l2, side):
    """The joint between a and b. A limb that is too short stretches."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy) or 1e-6
    along = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    if d >= l1 + l2 or d <= abs(l1 - l2):
        along, off = d * l1 / (l1 + l2), 0.0
    else:
        off = math.sqrt(max(0.0, l1 * l1 - along * along)) * side
    return (a[0] + (dx * along - dy * off) / d, a[1] + (dy * along + dx * off) / d)


def curve(pts, k, closed=False):
    """Catmull-Rom points, `k` for each segment."""
    n = len(pts)
    out = []
    for i in range(n if closed else n - 1):
        a, b, c, d = (
            pts[(i + j) % n] if closed else pts[max(0, min(n - 1, i + j))]
            for j in (-1, 0, 1, 2)
        )
        for s in range(k):
            t = s / k
            out.append(
                tuple(
                    0.5
                    * (
                        2 * b[m]
                        + (c[m] - a[m]) * t
                        + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t * t
                        + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t**3
                    )
                    for m in (0, 1)
                )
            )
    return out if closed else [*out, pts[-1]]


class Frame:
    """Affine map from the local paper to the table."""

    def __init__(self, m=(1, 0, 0, 1, 0, 0), size=1.0):
        self.m, self.size = m, size

    def child(self, x, y, rot, scale, flip):
        a, b, c, d, tx, ty = self.m
        co, si = math.cos(rad(rot)) * scale, math.sin(rad(rot)) * scale
        f = -1 if flip else 1
        return Frame(
            (
                a * co * f + c * si * f,
                b * co * f + d * si * f,
                -a * si + c * co,
                -b * si + d * co,
                a * x + c * y + tx,
                b * x + d * y + ty,
            ),
            self.size * scale,
        )

    def out(self, p):
        a, b, c, d, tx, ty = self.m
        return (a * p[0] + c * p[1] + tx, b * p[0] + d * p[1] + ty)

    def back(self, p):
        a, b, c, d, tx, ty = self.m
        det = a * d - b * c
        x, y = p[0] - tx, p[1] - ty
        return ((d * x - c * y) / det, (a * y - b * x) / det)


class Paper:
    def __init__(self, boil=0):
        self.verts, self.uvs, self.faces, self.colors = [], [], [], []
        self.frame = Frame()
        self.rng = random.Random(0)
        self.boil = boil
        self.layer = 0

    @contextmanager
    def at(self, x=0.0, y=0.0, rot=0.0, scale=1.0, flip=False, seed=None):
        """`seed`: the errors of the scissors stay the same for the same seed."""
        frame, rng = self.frame, self.rng
        self.frame = frame.child(x, y, rot, scale, flip)
        if seed is not None:
            self.rng = random.Random(str(seed))
        try:
            yield self.frame
        finally:
            self.frame, self.rng = frame, rng

    def mesh(self, pts, faces, color):
        self.layer += 1
        start = len(self.verts)
        s = self.frame.size
        self.verts += [(*self.frame.out(p), self.layer * 0.004) for p in pts]
        self.uvs += [(p[0] * s, p[1] * s) for p in pts]
        self.faces += [[start + i for i in f] for f in faces]
        self.colors += [color] * len(faces)

    def cut(self, pts, color, k=2, rough=0.012, shift=(0, 0)):
        """Scissor cut: flat facets with small errors. k=1 keeps the corners sharp."""
        if k > 1:
            pts = curve(pts, k, True)
        u = self.rng.uniform
        pts = [
            (x + shift[0] + u(-rough, rough), y + shift[1] + u(-rough, rough))
            for x, y in pts
        ]
        self.mesh(pts, [range(len(pts))], color)

    def box(self, x0, y0, x1, y1, color, rough=0.02):
        self.cut([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color, 1, rough)

    def spot(self, x, y, r, color, squash=1.0, n=11):
        a = [2 * math.pi * i / n for i in range(n)]
        self.cut(
            [(x + r * math.cos(t), y + r * squash * math.sin(t)) for t in a],
            color,
            1,
            r * 0.07,
        )

    def brush(self, pts, width, color, dry=0.2, k=10, upto=1.0):
        """Dry brush: bristles that run out of paint. `upto` < 1 draws only the first part."""
        u = self.rng.uniform
        if len(pts) > 2:
            line = curve(pts, k)
        else:
            (ax, ay), (bx, by) = pts
            line = [
                (ax + (bx - ax) * i / k, ay + (by - ay) * i / k) for i in range(k + 1)
            ]
        n = len(line) - 1
        bristles = max(2, min(9, round(width / 0.022)))
        verts, faces = [], []
        for b in range(bristles):
            side = (b + 0.5) / bristles * 2 - 1
            first = int(u(0, 0.05) * n)
            last = max(first + 1, n - int(u(0, dry) * n))
            w = width / bristles * u(0.55, 0.72)
            last = min(last, round(n * upto))
            if last <= first:
                continue
            start = len(verts)
            for i in range(first, last + 1):
                (ax, ay), (bx, by) = line[max(0, i - 1)], line[min(n, i + 1)]
                d = math.hypot(bx - ax, by - ay) or 1
                nx, ny = -(by - ay) / d, (bx - ax) / d
                press = 0.6 + 0.4 * math.sin(math.pi * min(1, i / n * 1.25 + 0.1))
                c = side * width / 2 * press
                verts += [
                    (line[i][0] + nx * (c + e), line[i][1] + ny * (c + e))
                    for e in (-w, w)
                ]
            faces += [
                (start + 2 * i, start + 2 * i + 1, start + 2 * i + 3, start + 2 * i + 2)
                for i in range(last - first)
            ]
        if faces:
            self.mesh(verts, faces, color)
