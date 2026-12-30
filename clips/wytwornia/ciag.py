# ABOUTME: One timeline for a whole film: tracks run through all shots, so nobody jumps at a cut.
# ABOUTME: Steps of a giant: the film says where the feet and the body are, reach() gives it in the metres of the model.
import math
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "obiekty"))
import zaplecze  # noqa: F401

import numpy as np
import rozklad
import ruch as r


def tick(bar, beat=1):
    """Beat of the film from the notation of the scripts: tick(5, 3) is the third beat of the fifth bar."""
    return (bar - 1) * 4 + beat - 1


def track(*keys):
    """Smooth way through (beat of the film, value or tuple). It stops at each key. The result is fn(frame of the film)."""
    points = [(rozklad.beat(n), value) for n, value in keys]
    return lambda frame: r.between(frame, points)


def steady(*keys):
    """Way through (beat of the film, value) with an even speed between the keys, for a march."""
    beats, values = zip(*keys, strict=True)
    return lambda frame: float(np.interp((frame - 1) / 15, beats, values))


def steps(start, *moves, high):
    """The way of one foot: moves are (beat of the lift, beat of the landing, place). fn(frame) -> (place, height)."""

    def foot(frame):
        n, place = (frame - 1) / 15, start
        for lift, land, to in moves:
            if n >= land:
                place = to
            elif n > lift:
                s = (n - lift) / (land - lift)
                return place + (to - place) * s * s * (3 - 2 * s), high * math.sin(math.pi * s)  # fmt: skip
        return place, 0.0

    return foot


def clock(fn, first):
    """fn(frame of the film) as a function of the frame of the shot that starts at `first`."""
    return lambda i: fn(first + i - 1)


def reach(foot, height, body, down, size):
    """Place of a foot for przegub.step: (along, up) in the metres of the model.

    foot and body: way to the front from the rest, height: foot over the ground, down: how much lower the body is.
    """
    return -(foot - body) / size, (height + down) / size


def unbend(goal, angle, foot, pivot):
    """The goal of a foot in the frame of a body that is turned by `angle` degrees round y at the height `pivot`.

    foot: rest place (along, up) of the ankle. The foot stays where the goal is in the world.
    """
    a = math.radians(angle)
    x, h = foot[0] + goal[0], foot[1] + goal[1] - pivot
    return (x * math.cos(a) - h * math.sin(a) - foot[0], x * math.sin(a) + h * math.cos(a) + pivot - foot[1])  # fmt: skip


@dataclass(frozen=True)
class Range:
    """The range of the feet that the preview of the model has proved, in the metres of the model."""

    front: float
    back: float
    up: float

    def check(self, place, where=""):
        along, up = place
        slack = 1e-6
        if not (-self.front - slack <= along <= self.back + slack and up <= self.up + slack):  # fmt: skip
            raise ValueError(f"foot out of range {where}: along {along:.2f}, up {up:.2f}, allowed {self}")  # fmt: skip
        return place
