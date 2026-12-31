# ABOUTME: The right arm of the snail with a red kerchief: it goes up from the handlebar and waves.
# ABOUTME: Tracks of the film say how high the arm is and how strong it waves.
import scena as z  # noqa: F401  opens the way to the library
import bpy
import numpy as np
from mathutils import Vector

import kit as k
import powieka

SHOULDER = (-0.35, -1.0, 4.95)  # in the machine of the hero


def kerchief(last, now, raised, waved, aside=lambda i: 0.0, size=None):
    """The right arm turns in its shoulder and waves a red kerchief. The cloth is out only while the arm is up.

    raised: 0 on the handlebar, 1 up in the air; waved: 0 to 1; aside: turn of the cloth in degrees.
    size: how much of the cloth is out, when it is not the same as `raised`.
    """
    size = size or raised
    bpy.context.view_layer.update()
    machine = k.obj("machine")
    swing = k.empty("film_swing", machine, SHOULDER)
    lift = k.empty("film_lift", swing)
    for name in ("arm_0", "finger", "finger.001", "finger.002", "finger.003"):
        part = k.obj(name)
        part.parent = lift
        part.location = Vector(part.location) - Vector(SHOULDER)
    wag = now(lambda i: waved(i) * np.sin(2 * np.pi * (i - 1) / 15))
    k.act(lift, last, rot=now(lambda i: (0, -118 * raised(i), 0)))
    k.act(swing, last, rot=lambda i: (0, 26 * wag(i), 0))
    k.move(lift, "scale", now(lambda i: (1 + 0.45 * raised(i),) * 3), None, last)
    hand = k.empty("film_hand", lift, tuple(np.subtract((1.4, -0.45, 4.05), SHOULDER)))
    k.act(hand, last, rot=now(lambda i: (0, 118 * raised(i), aside(i))))
    u, v = np.meshgrid(np.linspace(0, 1, 30), np.linspace(-1, 1, 16))
    points = np.stack([-2.6 * u, 0.28 * u * np.sin(7 * u + v), 1.0 * v * np.sqrt(u + 0.02) - 0.5 * u], -1)  # fmt: skip
    red = k.paint("film_kerchief", ["#A01810", "#E02A1C", "#FF5A40"], scale=0.8, rough=0.8)  # fmt: skip
    cloth = k.add("film_cloth", powieka.sheet(points), red, hand)
    k.act(cloth, last, rot=now(lambda i: (0, 34 * waved(i) * np.sin(2 * np.pi * (i - 5) / 15), 12 * np.sin(i / 5))))  # fmt: skip
    k.move(
        cloth,
        "scale",
        now(
            lambda i: (
                float(np.clip(1.5 * size(i), 0.001, 1)) * (1 + 0.7 * aside(i) / 90),
            )
            * 3
        ),
        None,
        last,
    )
