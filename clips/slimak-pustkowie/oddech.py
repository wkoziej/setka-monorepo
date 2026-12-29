# ABOUTME: Animation "oddech": the giant breathes, its shells rock one after another.
# ABOUTME: Muscle waves run along the foot and the feelers look for the way.
import bpy
import numpy as np

import kit as k
import ruch as r

FEELERS = (
    [
        (4.5, -0.1, 4.7, 0.42),
        (5.0, -0.15, 5.3, 0.2),
        (5.7, -0.2, 6.3, 0.1),
        (6.2, -0.2, 7.4, 0.05),
        (6.25, -0.2, 7.6, 0.075),
    ],
    [
        (4.4, -0.1, 4.6, 0.4),
        (5.4, -0.25, 4.6, 0.15),
        (6.4, -0.35, 4.3, 0.08),
        (6.9, -0.35, 4.0, 0.055),
        (7.0, -0.35, 3.95, 0.08),
    ],
    [
        (3.3, -0.2, 3.7, 0.5),
        (4.1, -0.3, 3.2, 0.26),
        (4.7, -0.4, 2.75, 0.1),
        (5.2, -0.45, 2.45, 0.06),
        (5.3, -0.45, 2.4, 0.09),
    ],
)
HORNS = (
    [
        (-0.95, 0, 0.75, 0.55),
        (-1.5, 0, 1.2, 0.27),
        (-2.3, 0, 1.9, 0.11),
        (-3.1, 0, 2.6, 0.05),
        (-3.2, 0, 2.7, 0.1),
    ],
    [
        (1.0, 0, 0.85, 0.55),
        (1.55, 0, 1.45, 0.27),
        (2.3, 0, 2.6, 0.12),
        (3.0, 0, 3.7, 0.055),
        (3.1, 0, 3.85, 0.11),
    ],
)
STEP = 1.7  # length of a muscle wave on the foot


def search(o, name, points, way, side, cycles, lag, still=(1, 0)):
    """A feeler swings slowly and its tip follows later. still: (first frame, length) of a stop."""

    def wave(i, cycles, lag, phase=0.0):
        return r.wave(r.pause(i, *still), cycles, lag, phase)

    k.limb(
        o,
        name,
        points,
        [
            (
                way,
                lambda i: wave(i, cycles, lag) + 0.35 * wave(i, cycles + 2, lag, 0.3),
                1.8,
            ),
            (np.multiply(way, -0.5), lambda i: wave(i, cycles, lag + 22), 5),
            (side, lambda i: wave(i, cycles + 1, lag, 0.15), 2),
        ],
    )


def animate():
    o = bpy.data.objects
    body = o["body"]
    p, n = k.places(body), k.normals(body)
    x, z = p[:, 0], p[:, 2]

    # breath: the chest swells, the ground side stays
    chest = np.exp(-(((x - 0.2) / 3.0) ** 2) - ((z - 2.3) / 1.6) ** 2) * k.ease(
        z, 0.3, 1.2
    )
    k.bend(body, "breath", 0.21 * chest[:, None] * n, r.breath)
    # the neck rises after the breath
    neck = k.ease(x, 1.3, 5.0) ** 1.3 * k.ease(z, 1.0, 2.4)
    k.bend(
        body,
        "neck",
        neck[:, None] * np.array((-0.12, 0, 0.42)),
        lambda i: r.wave(i, 1, 10) + 0.3 * r.breath(i, 14),
    )
    k.bend(
        body, "look", neck[:, None] * np.array((0, -0.5, 0)), lambda i: r.wave(i, 1, 70)
    )
    # muscle waves run to the head: sin(kx - wt) from two still shapes
    foot = (
        k.ease(z, 0.0, 0.35)
        * (1 - k.ease(z, 0.6, 1.7))
        * k.ease(x, -6.5, -4.0)
        * (1 - k.ease(x, 1.4, 2.4))
    )
    s, c = np.sin(r.TAU * x / STEP), np.cos(r.TAU * x / STEP)
    ahead = np.array((1.0, 0, 0))
    for name, up, along, part in (
        ("foot_a", s, c, lambda i: r.wave(i, 6, 0, 0.25)),
        ("foot_b", c, -s, lambda i: -r.wave(i, 6)),
    ):
        wave = 0.09 * up[:, None] * n + 0.06 * along[:, None] * ahead
        k.bend(body, name, foot[:, None] * wave, part)
    # the eye stops for a moment, as if it noticed something
    search(body, "eye", FEELERS[0], (0.7, 0, 0.1), (0, 0.5, 0), 1, 0, still=(130, 16))
    search(body, "nose", FEELERS[1], (0.1, 0, 0.7), (0, 0.4, 0), 2, 20)
    search(body, "chin", FEELERS[2], (0.35, 0, -0.35), (0, 0.4, 0), 2, 60)

    # the stack rocks from the bottom to the top, each shell later than the one below it
    k.sway(
        o["back"],
        loc=lambda i: (-0.02 * r.breath(i, 3), 0, 0.03 * r.breath(i, 3)),
        rot=lambda i: (0, 1.0 * r.breath(i, 5), 0),
    )
    k.sway(
        o["middle"],
        loc=lambda i: (0, 0, 0.14 * r.breath(i, 4)),
        rot=lambda i: (0.8 * r.wave(i, 1, 30), 2.4 * r.breath(i, 14), 0),
    )
    k.sway(
        o["top"],
        loc=lambda i: (0, 0, 0.05 * r.breath(i, 12)),
        rot=lambda i: (1.5 * r.wave(i, 1, 50), 3.5 * r.breath(i, 26), 0),
    )
    k.sway(o["loop"], rot=lambda i: (6 * r.wave(i, 2, 45), 4.0 * r.breath(i, 38), 0))
    search(o["horn_0"], "horn", HORNS[0], (-0.3, 0, 0.45), (0, 0.4, 0), 2, 12)
    search(o["horn_1"], "horn", HORNS[1], (0.45, 0, -0.2), (0, 0.4, 0), 1, 40)
