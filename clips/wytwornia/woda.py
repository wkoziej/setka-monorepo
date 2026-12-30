# ABOUTME: Rain with rings on the ground and a dry place below a roof, and the drops that a blow throws out of a puddle.
# ABOUTME: Pure numpy; show() draws it in Blender: a mesh that is written again for each frame. All frames are frames of the film.
from dataclasses import dataclass, field
from typing import Callable

import numpy as np

FPS, G = 24, 9.81


def inside(places, roof):
    """True for the places below the roof: (centre, half long, half wide, height, turn in degrees)."""
    (x, y), long, wide, high, turn = roof
    a = np.radians(turn)
    dx, dy = places[:, 0] - x, places[:, 1] - y
    along, across = dx * np.cos(a) + dy * np.sin(a), dy * np.cos(a) - dx * np.sin(a)
    return (np.abs(along) < long) & (np.abs(across) < wide) & (places[:, 2] < high)


@dataclass
class Rain:
    """Drops in a square of 2 * half metres round the centre, from `high` metres down to the ground."""

    count: int
    centre: tuple
    half: float
    high: float
    power: Callable
    roof: Callable | None = None
    speed: float = 1.1  # metres per frame
    level: float = 0.24

    def state(self, frame):
        """Place in the fall (0 = top, 1 = ground), x and y of all drops; each fall has another place."""
        rng = np.random.default_rng(5)
        phase, need = rng.random(self.count), rng.random(self.count)
        way = phase + frame * self.speed / self.high
        turn = np.floor(way)
        # the places of the falls: a hash of the drop and of the number of its fall
        q = np.arange(self.count) * 12.9898 + turn * 78.233
        x, y = (np.modf(np.abs(np.sin(q + s) * 43758.5453))[0] * 2 - 1 for s in (0.0, 4.7))  # fmt: skip
        return way - turn, x * self.half + self.centre[0], y * self.half + self.centre[1], need < self.power(frame)  # fmt: skip

    def drops(self, frame):
        t, x, y, on = self.state(frame)
        out = np.stack([x, y, self.high * (1 - t)], -1)[on]
        return out[~inside(out, self.roof(frame))] if self.roof else out

    def rings(self, frame, life=7):
        """Rings of the drops that have just hit the ground: x, y, z, age from 0 to 1."""
        parts = []
        for age in range(life):
            t, x, y, on = self.state(frame - age)
            hit = on & (t > 1 - self.speed / self.high)
            parts.append(np.stack([x, y, np.full(len(x), self.level), np.full(len(x), age / life)], -1)[hit])  # fmt: skip
        out = np.concatenate(parts)
        return out[~inside(out, self.roof(frame))] if self.roof else out


@dataclass
class Splash:
    """Water that a sole throws out of a puddle at the frame `at`. push: main way (x, y), half: half sizes of the sole."""

    count: int
    at: int
    place: tuple
    half: tuple
    push: tuple
    speed: float
    seed: int = 3
    start: np.ndarray = field(init=False)

    def __post_init__(self):
        rng = np.random.default_rng(self.seed)
        a = rng.uniform(0, 2 * np.pi, self.count)
        edge = np.stack([np.cos(a) * self.half[0], np.sin(a) * self.half[1], np.zeros(self.count)], -1)  # fmt: skip
        self.start = edge + (*self.place, 0.2)
        out = np.stack([np.cos(a), np.sin(a)], -1)
        along = np.clip(out @ np.array(self.push), 0, 1)[:, None]
        power = self.speed * rng.uniform(0.35, 1.0, (self.count, 1)) * (0.45 + 0.75 * along)  # fmt: skip
        flat = out * 0.6 + np.array(self.push) * along * 0.7
        self.velocity = np.concatenate([flat * power, power * rng.uniform(0.45, 1.1, (self.count, 1))], -1)  # fmt: skip
        self.size = 0.03 + 0.17 * rng.random(self.count) ** 3

    def drops(self, frame):
        """Places, velocities and sizes of the drops that are in the air."""
        t = (frame - self.at) / FPS
        if t < 0:
            return np.empty((0, 3)), np.empty((0, 3)), np.empty(0)
        place = self.start + self.velocity * t - np.array((0, 0, G / 2)) * t * t
        speed = self.velocity - np.array((0, 0, G)) * t
        up = place[:, 2] > 0
        return place[up], speed[up], self.size[up]


def needles(places, ways, wide):
    """Vertices of thin double pyramids: `ways` is the half of the long axis, `wide` the radius."""
    n = len(places)
    long = np.linalg.norm(ways, axis=1, keepdims=True)
    unit = ways / np.maximum(long, 1e-6)
    help_ = np.where(np.abs(unit[:, 2:]) < 0.9, (0, 0, 1.0), (1.0, 0, 0))
    a = np.cross(unit, help_)
    a /= np.linalg.norm(a, axis=1, keepdims=True)
    b = np.cross(unit, a)
    w = np.broadcast_to(np.asarray(wide, float).reshape(-1, 1), (n, 1))
    return np.stack([places - ways, places + a * w, places + b * w, places - a * w, places - b * w, places + ways], 1).reshape(-1, 3)  # fmt: skip


NEEDLE = np.array([(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (5, 1, 2), (5, 2, 3), (5, 3, 4), (5, 4, 1)])  # fmt: skip
SIDES = 10


def hoops(rings, wide=0.45, line=0.05):
    """Vertices of flat rings that grow and get thin."""
    a = np.arange(SIDES) / SIDES * 2 * np.pi
    way = np.stack([np.cos(a), np.sin(a), np.zeros(SIDES)], -1)
    r = wide * (0.25 + 0.75 * rings[:, 3])[:, None, None]
    thin = (line * (1 - rings[:, 3]))[:, None, None]
    mid = rings[:, None, :3]
    return np.stack([mid + way * r, mid + way * (r + thin)], 2).reshape(-1, 3)


HOOP = np.array([(2 * i, 2 * i + 1, (2 * i + 3) % (2 * SIDES), (2 * i + 2) % (2 * SIDES)) for i in range(SIDES)])  # fmt: skip


def show(name, most, unit, cell, make, first, material):
    """Mesh object with place for `most` copies of `unit` vertices. make(frame of the film) gives the vertices."""
    import bpy

    mesh = bpy.data.meshes.new(name)
    faces = (np.arange(most)[:, None, None] * unit + cell[None]).reshape(-1, cell.shape[1])  # fmt: skip
    mesh.from_pydata(np.zeros((most * unit, 3)).tolist(), [], faces.tolist())
    mesh.materials.append(material)
    o = bpy.data.objects.new(name, mesh)
    o.visible_shadow = False
    bpy.context.scene.collection.objects.link(o)

    def write(scene, *_):
        verts = make(first + scene.frame_current - 1)[: most * unit]
        room = np.zeros((most * unit, 3))
        room[:, 2] = -50  # copies that are not used wait below the ground
        room[: len(verts)] = verts
        mesh.vertices.foreach_set("co", room.ravel())
        mesh.update()

    bpy.app.handlers.frame_change_pre.append(write)
    return o


def far(places, near):
    """True for the places that are more than `near` metres from the camera: close drops would be big bars."""
    import bpy

    cam = bpy.context.scene.camera
    return np.linalg.norm(places - np.array(cam.location), axis=1) > near


def show_rain(rain, first, streak, ring, wide=0.03, long=0.9, near=9.0):
    most = rain.count
    way = np.array((0, 0, long))

    def make(i):
        q = rain.drops(i)
        q = q[far(q, near)]
        return needles(q, np.broadcast_to(way, q.shape), wide)

    show("rain", most, 6, NEEDLE, make, first, streak)
    show("rain_rings", most, 2 * SIDES, HOOP, lambda i: hoops(rain.rings(i)), first, ring)  # fmt: skip


def show_splash(splash, first, material, name="splash", near=5.0):
    def make(i):
        place, speed, size = splash.drops(i)
        on = far(place, near)
        place, speed, size = place[on], speed[on], size[on]
        return needles(place, speed * 0.05 + (0, 0, 0.001), size)

    return show(name, splash.count, 6, NEEDLE, make, first, material)
