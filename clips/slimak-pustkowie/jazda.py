# ABOUTME: Animation "jazda": the hero rides on the spot while the road moves under the wheels.
# ABOUTME: Holds the shapes of the soft parts too, because the motion bends them along these lines.
import bpy
import numpy as np

import forma as f
import kit as k
import ruch as r

HEADING = -36  # degrees; the machine rides to the right and towards the viewer
PACKS = (
    [
        (-0.95, -0.3, 4.95, 0.22),
        (-1.15, -0.35, 5.35, 0.07),
        (-1.35, -0.4, 5.95, 0.04),
        (-1.38, -0.4, 6.1, 0.13),
    ],
    [
        (-1.15, -0.2, 4.5, 0.45),
        (-1.8, -0.3, 4.75, 0.3),
        (-2.25, -0.3, 4.65, 0.09),
        (-2.6, -0.3, 5.0, 0.03),
        (-2.7, -0.3, 5.25, 0.012),
    ],
    [
        (-1.2, -0.3, 4.0, 0.42),
        (-1.85, -0.4, 3.95, 0.24),
        (-2.3, -0.45, 4.1, 0.06),
        (-2.8, -0.5, 4.05, 0.015),
    ],
)
TAIL = [
    (-1.5, 0, 3.0, 0.5),
    (-2.3, 0, 3.05, 0.6),
    (-3.2, 0, 3.15, 0.42),
    (-3.9, 0, 3.4, 0.12),
    (-4.5, 0, 3.6, 0.02),
]
HORNS = (
    [
        (0.0, 0, 0.35, 0.68),
        (0.1, 0, 1.1, 0.42),
        (0.45, 0, 1.8, 0.16),
        (0.95, 0, 2.35, 0.06),
        (1.35, 0, 2.5, 0.015),
    ],
    [
        (0.5, 0, 0.05, 0.6),
        (1.15, 0, 0.2, 0.3),
        (1.8, 0, 0.5, 0.09),
        (2.4, 0, 0.6, 0.04),
        (2.9, 0, 0.8, 0.012),
    ],
)
ANTENNA = [
    (-0.1, 0, 1.0, 0.09),
    (0.0, 0, 1.25, 0.03),
    (0.3, 0, 1.75, 0.02),
    (0.4, 0, 2.2, 0.02),
]


def scroll(heading=HEADING):
    """How far the ground moves in a loop: against the ride."""
    a = np.radians(heading)
    return (-r.ROAD * np.cos(a), -r.ROAD * np.sin(a))


def soft(o, name, points, back, side, lag):
    """A soft limb in the wind: the whole limb first, then its tip."""
    k.limb(
        o,
        name,
        points,
        [
            (back, lambda i: r.drag(i, lag), 2),
            (np.multiply(back, 0.5), lambda i: r.drag(i, lag + 5) - 0.5, 5),
            (side, lambda i: r.wave(i, 5, lag) + 0.4 * r.wave(i, 13, lag), 3),
        ],
    )


def dust(name, frame, count, start, drift, size, strength, seed, color):
    """Puffs that start at one place and stay behind. `drift` is their way in one life."""
    rng = np.random.default_rng(seed)
    ball = f.lathe(
        [(-1, 0), (-0.7, 0.7), (0, 1), (0.7, 0.7), (1, 0)], steps=24, sides=24
    )
    air = k.haze(name, color)
    for i in range(count):
        o = k.add(f"{name}_{i}", ball, air, frame, rot=rng.uniform(0, 360, 3))
        o.visible_shadow = False
        spread = rng.normal(0, 0.25, 3) * (1, 1.2, 0.5)
        grow = rng.uniform(0.7, 1.3)

        def place(j, i=i, spread=spread):
            age = r.puff_age(j, i, count)
            return (
                np.add(start, np.multiply(drift, (age, age, age**0.7)))
                + spread * age * 2
            )

        def swell(j, i=i, grow=grow):
            return (
                size[0] + (size[1] - size[0]) * r.puff_age(j, i, count) ** 0.6 * grow,
            ) * 3

        k.move(o, "location", place)
        k.move(o, "scale", swell)
        k.move(
            o,
            "color",
            lambda j, i=i: (1, 1, 1, strength * r.puff_alpha(r.puff_age(j, i, count))),
        )


def animate():
    o = bpy.data.objects
    for name, turns in (("wheel_rear", r.REAR_TURNS), ("wheel_front", r.FRONT_TURNS)):
        k.sway(
            o[name + "_root"],
            rot=lambda i, turns=turns: (0, 360 * turns * (i - 1) / r.LOOP, 0),
            cycle="REPEAT_OFFSET",
        )

    # the machine on its springs, then the parts that answer it
    k.sway(
        o["machine"],
        loc=lambda i: (0, 0.004 * r.tremor(i + 2), r.heave(i) + 0.006 * r.tremor(i)),
        rot=lambda i: (0.7 * r.wave(i, 4, 3), r.pitch(i), 0.5 * r.wave(i, 2)),
    )
    k.sway(
        o["head"],
        loc=lambda i: (r.lean(i), 0, -0.5 * r.heave(i, 2) - 0.3 * r.lean(i)),
        rot=lambda i: (
            1.5 * r.wave(i, 3, 8),
            -1.2 * r.pitch(i, 4) + 1.5 * r.wave(i, 2, 5),
            3 * r.wave(i, 1),
        ),
    )
    k.sway(
        o["nose_root"], rot=lambda i: (1.2 * r.wave(i, 6, 4), -1.5 * r.thump(i, 2), 0)
    )

    soft(o["horned"], "high", HORNS[0], (-1.05, 0, 0.1), (0, 0.16, 0), 3)
    soft(o["horned"], "low", HORNS[1], (-0.6, 0, 0.75), (0, 0.2, 0), 5)
    soft(o["tail"], "tail", TAIL, (-0.1, 0, 0.55), (0, 0.4, 0.05), 6)
    for i, pack in enumerate(PACKS):
        soft(
            o[f"pack_{i}"],
            "pack",
            pack,
            (-0.35, 0, 0.1 if i else -0.08),
            (0, 0.15, 0),
            4 + 2 * i,
        )

    # the rider bends from the hips; the hands stay on the bar and the elbows give way
    for name in ("coat", "collar", "arm_0", "arm_1", "pack_0", "pack_1", "pack_2"):
        p = k.places(o[name])
        hold = k.ease(p[:, 2], 3.1, 5.0)
        if name.startswith("arm"):
            hold = hold * (1 - k.ease(p[:, 0], 0.2, 1.1))
            elbow = np.exp(-(((p[:, 0] - 0.35) / 0.4) ** 2))
            out = np.sign(p[:, 1:2].mean())
            k.bend(
                o[name],
                "elbow",
                elbow[:, None] * np.array((0, 0.6 * out, -1)),
                lambda i: 1.3 * r.lean(i),
            )
        k.bend(o[name], "lean", hold[:, None] * np.array((1, 0, -0.3)), r.lean)

    # the antenna and the small shell on its tip
    back, side = np.array((-0.6, 0, -0.12)), np.array((0, 0.2, 0))
    lean, swing = lambda i: r.drag(i, 7), lambda i: r.wave(i, 5, 7)
    k.limb(o["antenna"], "antenna", ANTENNA, [(back, lean, 2), (side, swing, 2)])
    k.sway(o["antenna_ball"], loc=lambda i: back * lean(i) + side * swing(i))


def road(colors=("#5A4B38", "#8C7650", "#C4AE7C"), air="#D8C490", stones=True):
    """Stones that pass under the wheels, dust behind them and smoke of the exhaust."""
    frame = bpy.data.objects["frame"]
    if stones:
        gravel(frame, colors)
    clouds(frame, air)


def gravel(frame, colors):
    # three equal tiles of stones, so the end of the loop fits its start
    tile = f.pebbles(2600, (-r.ROAD / 2, r.ROAD / 2, -16, 30), (0.012, 0.09), seed=11)
    tiles = f.Shape(
        np.vstack([tile.verts + (r.ROAD * j, 0, 0) for j in (-1, 0, 1)]),
        [
            tuple(v + len(tile.verts) * j for v in face)
            for j in range(3)
            for face in tile.faces
        ],
        np.tile(tile.s, 3),
        np.tile(tile.c, 3),
    )
    grit = k.paint("grit", list(colors), scale=3)
    stones = k.add("pebbles", tiles, grit, frame)
    k.pin(stones.data, np.tile(tile.verts, (3, 1)))  # each tile has the same colors
    k.sway(stones, loc=lambda i: (-r.road(i), 0, 0))


def clouds(frame, air):
    dust(
        "dust",
        frame,
        26,
        (-2.5, -1.25, 0.12),
        (-6.0, 0.3, 1.3),
        (0.15, 1.4),
        0.6,
        seed=1,
        color=air,
    )
    dust(
        "dust",
        frame,
        12,
        (0.6, -0.1, 0.08),
        (-4.0, -0.4, 0.5),
        (0.1, 0.6),
        0.35,
        seed=2,
        color=air,
    )
    # a low, fast layer that stays with the road
    dust(
        "dust",
        frame,
        14,
        (-2.4, -1.25, 0.05),
        (-12.5, 0.2, 0.25),
        (0.12, 0.6),
        0.45,
        seed=4,
        color=air,
    )
    dust(
        "smoke",
        frame,
        16,
        (-3.5, -0.7, 2.75),
        (-4.5, 0.1, 1.6),
        (0.16, 1.0),
        0.5,
        seed=3,
        color="#6F6A60",
    )
