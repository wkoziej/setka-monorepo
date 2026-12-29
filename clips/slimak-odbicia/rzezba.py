# ABOUTME: Clay: forms that are added, cut and melted together as distance fields.
# ABOUTME: OpenVDB, which comes with Blender, turns the clay into one skin.
import sys
from itertools import pairwise
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).resolve().parent.parent / "slimak-pustkowie"))
import forma as f


# --- forms: (distance function of points, lower corner, upper corner) ---
def ball(centre, size):
    """Ball or ellipsoid; `size` is one radius or three."""
    centre, size = np.array(centre, float), np.ones(3) * size

    def distance(p):
        q = p - centre
        a = np.linalg.norm(q / size, axis=-1)
        b = np.linalg.norm(q / size**2, axis=-1)
        return np.where(a < 1e-4, -size.min(), a * (a - 1) / np.maximum(b, 1e-9))

    return distance, centre - size, centre + size


def limb(points, steps=24):
    """Round limb along a smooth curve of (x, y, z, radius)."""
    path = f.curve(points, steps) if len(points) > 2 else np.array(points, float)

    def distance(p):
        best = np.full(p.shape[:-1], np.inf)
        for a, b in pairwise(path):
            way = b[:3] - a[:3]
            t = np.clip((p - a[:3]) @ way / max(way @ way, 1e-12), 0, 1)
            gap = np.linalg.norm(p - a[:3] - t[..., None] * way, axis=-1)
            best = np.minimum(best, gap - a[3] - t * (b[3] - a[3]))
        return best

    r = path[:, 3:4]
    return distance, (path[:, :3] - r).min(0), (path[:, :3] + r).max(0)


def slab(centre, size, round_=0.03):
    """Box with round edges."""
    centre, half = np.array(centre, float), np.ones(3) * size / 2

    def distance(p):
        q = np.abs(p - centre) - half + round_
        out = np.linalg.norm(np.maximum(q, 0), axis=-1)
        return out + np.minimum(q.max(-1), 0) - round_

    return distance, centre - half, centre + half


def both(form):
    """The left and the right copy: form(-1) and form(1)."""
    return form(-1), form(1)


class Clay:
    """A block of space with the distance to the surface: negative inside."""

    def __init__(self, low, high, voxel):
        self.low, self.voxel = np.array(low, float), voxel
        n = np.ceil((np.array(high) - self.low) / voxel).astype(int) + 1
        self.d = np.full(n, 10 * voxel + 0.3)

    def _part(self, form, k):
        """The part of the block near a form: far away nothing changes."""
        distance, low, high = form
        edge = k + 4 * self.voxel
        a = np.floor((low - edge - self.low) / self.voxel).astype(int)
        b = np.ceil((high + edge - self.low) / self.voxel).astype(int) + 1
        part = tuple(
            slice(max(i, 0), max(min(j, n), 0))
            for i, j, n in zip(a, b, self.d.shape, strict=True)
        )
        axes = [
            self.low[i] + self.voxel * np.arange(p.start, max(p.stop, p.start))
            for i, p in enumerate(part)
        ]
        return part, distance(np.stack(np.meshgrid(*axes, indexing="ij"), -1))

    @staticmethod
    def _melt(a, b, k):
        if not k:
            return np.minimum(a, b)
        h = np.maximum(k - np.abs(a - b), 0) / k
        return np.minimum(a, b) - h * h * k / 4

    def add(self, form, k=0.0):
        part, d = self._part(form, k)
        self.d[part] = self._melt(self.d[part], d, k)
        return self

    def cut(self, form, k=0.0):
        part, d = self._part(form, k)
        self.d[part] = -self._melt(-self.d[part], d, k)
        return self

    def carve(self, fn, low=None, high=None):
        """Moves the surface: fn(points) is the height of the relief, in metres."""
        near = np.abs(self.d) < 6 * self.voxel
        p = self.low + self.voxel * np.argwhere(near)
        self.d[near] -= fn(p)
        return self

    def at(self, p):
        i = np.rint((np.array(p) - self.low) / self.voxel).astype(int)
        return self.d[tuple(i)]

    def shape(self):
        """The skin as a forma.Shape. s = height, c = 0."""
        import openvdb

        grid = openvdb.FloatGrid(background=float(self.d.max()))
        grid.copyFromArray(self.d.astype(np.float32))
        verts, quads = grid.convertToQuads(0.0)
        verts = self.low + verts.astype(float) * self.voxel
        faces = quads.tolist()
        return f.Shape(verts, faces, verts[:, 2].copy(), np.zeros(len(verts)))
