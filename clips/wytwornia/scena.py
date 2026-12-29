# ABOUTME: Tools for the shots of all films: worlds and objects of the library, riders, lights, gestures.
# ABOUTME: A film imports it first: it opens the way to the library and to the older film folders.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "obiekty"))
import zaplecze  # noqa: F401
import bpy
import numpy as np

import kit as k
import rozklad
import ruch as r
import wspolne as w

LOOK = {"brush": 3, "grain": 0.02}
beat = rozklad.beat


def beats(i, *keys):
    """Smooth way through (beat, value or tuple); it stops at each key."""
    return r.between(i, [(beat(n), value) for n, value in keys])


def go(i, a, b):
    """0 before the beat a, 1 after the beat b."""
    return r.ease(i, beat(a), beat(b))


def bump(i, a, b, c, d):
    """0, then 1 between the beats b and c, then 0 again."""
    return go(i, a, b) * (1 - go(i, c, d))


def put(module, loc, size=1.0, turn=0.0, **options):
    """An object of the library in the scene."""
    root = module.figure(**options)
    root.location, root.scale, root.rotation_euler = loc, (size,) * 3, (0, 0, np.radians(turn))  # fmt: skip
    k.shrink(root, size)
    return root


def rename(root, tag):
    """New names below the root, so the same figure can be built once more."""
    for o in [root, *root.children_recursive]:
        o.name = f"{o.name}{tag}"
    return root


def move_part(name, last, rot=None, loc=None):
    """Moves a part from its rest place. rot(frame) and loc(frame) are added to the rest."""
    o = k.obj(name)
    turn, place = np.degrees(o.rotation_euler), np.array(o.location)
    k.act(
        o,
        last,
        rot=(lambda i: tuple(turn + np.array(rot(i)))) if rot else None,
        loc=(lambda i: tuple(place + np.array(loc(i)))) if loc else None,
    )


def look_back(last, turn):
    """The rider turns his head back. turn(frame): 0 = to the front, 1 = to the back."""
    k.act(k.obj("gaze"), last, rot=lambda i: (0, 8 * turn(i), -150 * turn(i)))


def bow(root, last, power, angle=16.0):
    """The whole figure bows to the camera. power(frame): 0 = upright, 1 = deepest."""
    turn = np.degrees(root.rotation_euler[2])
    root.rotation_mode = "ZYX"  # first the turn round z, then the bow to -y
    k.act(root, last, rot=lambda i: (angle * power(i), 0, turn))


def only(light, things):
    """The light falls on these things and on nothing else."""
    group = bpy.data.collections.new(f"{light.name}_receivers")
    for o in things:
        group.objects.link(o)
    light.light_linking.receiver_collection = group


def driver(last, place, heading=None, name="hero"):
    """The hero on a curved way: place(frame) = (x, y), heading(frame) in degrees, 0 = to +x."""
    trip = [0.0]
    for i in range(2, last + 1):
        a, b = np.array(place(i - 1)), np.array(place(i))
        turn = np.radians(heading(i) if heading else 0)
        trip.append(trip[-1] + float((b - a) @ (np.cos(turn), np.sin(turn))))
    root = w.rider(last, lambda i: trip[min(max(int(i), 1), last) - 1], 0, name)
    root.animation_data_clear()
    k.act(root, last, loc=lambda i: (*place(i), 0), rot=lambda i: (0, 0, heading(i) if heading else 0))  # fmt: skip
    return root


def camera(last, place, aim, lens=36, end=3000):
    """place(frame), aim(frame)"""
    cam = k.camera(tuple(place(1)), tuple(aim(1)), lens)
    k.film(cam, last, place, aim)
    cam.data.clip_end = end
    return cam
