# ABOUTME: Inside of a huge tent: two walls and a ceiling of woven cloth, and a bright gap in the seam.
# ABOUTME: swiat_namiot_luka is the glowing gap high on the right; everything else is still.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import pogoda
import zielnik as z

PATTERN = "organic inside light buble_2.jpg: ściany i sufit z marszczonej tkaniny, narożnik, jasny punkt w szwie"
SIZE = (105.00, 94.74, 53.10)  # metres: x, y, z
PARTS = ("swiat_namiot_luka",)
CAMERA = ((2, -40, 9), (2, 20, 14), 32)  # place, aim, lens
CORNERS = np.array(
    [(-34, -30, 25), (-13, 62, 24), (62, 26, 44)], float
)  # x, y and height of the seam
BEND = 0.45  # the part of the seam that is the left wall


def seam(u):
    """Place (x, y) and height of the seam, u from 0 (left, near) to 1 (right)."""
    return [np.interp(u, (0, BEND, 1), CORNERS[:, i]) for i in range(3)]


def waves(u, v, seed, rate):
    """Folds that run along v and wander."""
    p = np.random.default_rng(seed).uniform(0, f.TAU, 6)
    way = u + 0.006 * np.sin(3 * v + p[0]) + 0.003 * np.sin(7 * v + p[1])
    big = (
        np.abs(np.sin(rate * way + p[2] + 0.6 * np.sin(0.37 * rate * way + p[3])))
        ** 0.6
    )
    small = np.sin(2.7 * rate * way + p[4] + v)
    return big + 0.25 * small + 0.15 * np.sin(6.1 * rate * way + p[5])


def wall(u, v):
    x, y, high = seam(u)
    inward = np.stack([4 - x, 0 * x, 0 * x]) / 40 + np.stack(
        [0 * x, -np.ones_like(x), 0 * x]
    )
    inward = inward / np.linalg.norm(inward, axis=0)
    deep = (
        waves(u, v, 1, 26) * (0.5 + 0.5 * (1 - v))
        + 3 * np.maximum(0.12 - v, 0) ** 2 / 0.0144
    )
    return x + inward[0] * deep, y + inward[1] * deep, high * v - 0.1


def ceiling(u, v):
    x, y, _ = wall(u, np.ones_like(v))  # it starts where the wall ends
    high = seam(u)[2]
    a, b = -40 + 105 * u, -22.0
    sag = np.sin(np.pi * v) * (3.6 + 2.2 * np.sin(9 * u + 1))
    fold = (
        waves(0.5 * v + 0.25 * u, u, 5, 22)
        * 0.8
        * np.sin(np.pi * np.clip(v * 1.1, 0, 1))
    )
    return x * (1 - v) + a * v, y * (1 - v) + b * v, high + 9 * v - sag - fold


def slit(size):
    """Long ball in the seam, from the origin of swiat_namiot_luka."""
    form = f.ball(size)
    x, y = CORNERS[2, :2] - CORNERS[1, :2]
    a = np.arctan2(y, x)
    turn = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
    form.verts = form.verts @ turn.T + (0.4, 5.6, 3.0)
    return form


def figure():
    root = k.empty("swiat_namiot")
    cloth = k.paint("swiat_namiot_tkanina", ["#958B7D", "#A99F90", "#BDB3A3"], scale=3.0, wrinkles=0.5, rough=0.95, sheen=0.3)  # fmt: skip
    k.add("swiat_namiot_sciany", z.sheet(wall, 700, 70), cloth, root)
    k.add("swiat_namiot_sufit", z.sheet(ceiling, 260, 160), cloth, root)
    x, y, high = (float(q) for q in seam(0.74))
    gap = k.empty("swiat_namiot_luka", root, (x - 1, y - 7, high - 4.2))
    k.add(
        "swiat_namiot_luka_jadro",
        slit((3.2, 0.3, 0.22)),
        z.light("swiat_namiot_luka_jadro", "#FFF2D0", 2.0),
        gap,
    )
    k.add(
        "swiat_namiot_luka_blask",
        slit((4.6, 1.0, 0.9)),
        z.halo("swiat_namiot_luka_blask", "#FFD8A0", 0.25),
        gap,
    )
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, "#5A4C3A"), (0.3, "#3C3226"), (0.7, "#1E1812")],
        "#8A7C68", 0.3, ["#7A6A52", "#A49274", "#C6B492"], scroll, light,
        near=70, end=260, dunes=0.5, bump=0.04,
    )  # fmt: skip
    x, y, high = (float(q) for q in seam(0.74))
    k.lamp("gap", (x - 4, y - 12, high - 6), (12, 30, 4), 16000 * light, "#FFC890", 4)
    k.lamp(
        "gap_wall", (x - 2, y - 7, high - 4), (x + 4, y, 6), 6000 * light, "#FFBC7C", 2
    )
    k.lamp("left", (-14, -34, 22), (-22, 30, 12), 12000 * light, "#B8B0B8", 14)
    k.lamp("floor", (20, 0, 26), (0, 10, 0), 9000 * light, "#FFD8A0", 10)
