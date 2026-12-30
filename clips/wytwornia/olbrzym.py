# ABOUTME: Giants that walk: the film gives tracks of the body and of the feet, the feet stay on their places on the ground.
# ABOUTME: shots() makes the functions of all shots of a film from one stage and one table of cameras.
import scena as z  # opens the way to the library
import bpy
import numpy as np

import ciag
import kit as k
import przegub
import rozklad

# front: direction of the face in degrees at turn 0; legs: the range that the library has proved
GAIT = {
    "piechur": (-90, ciag.Range(1.3, 0.9, 1.4)),
    "miotlarz": (224, ciag.Range(0.9, 0.8, 1.0)),
    "nosiciel": (-90, ciag.Range(0.6, 0.4, 0.6)),
    "kolos": (-90, ciag.Range(0.7, 0.7, 0.7)),
    "blaszak": (-90, ciag.Range(0.5, 0.5, 0.6)),
}
# the part that carries the legs too, its height, and the sign of its turn round y that bends it to the front
CARRIER = {"miotlarz": ("miotlarz_korpus", 4.5, -1)}


def giant(module, last, place, heading, size, body=lambda i: 0.0, feet=None, down=lambda i: 0.0, bend=None, legal=None):  # fmt: skip
    """The giant looks to `heading` (degrees, 90 = +y). All motions are functions of the frame of the shot.

    body(i): way to the front in metres. feet: {leg: fn(i) -> (way to the front, height)}, a missing leg stands.
    down(i): how much lower the body is. bend(i): degrees to the front, for a body that carries its legs.
    legal: another ciag.Range, when the film has looked at the pictures itself.
    """
    front, proved = GAIT[module.__name__]
    legal = legal or proved
    turn = heading - front
    root = z.put(module, place, size, turn)
    bpy.context.view_layer.update()
    way = np.array((np.cos(np.radians(heading)), np.sin(np.radians(heading)), 0))
    k.act(root, last, loc=lambda i: tuple(np.array(place) + way * body(i) - (0, 0, down(i))))  # fmt: skip
    if bend:
        carrier, pivot, sign = CARRIER[module.__name__]
        ankles = {leg.parts[2]: rest_in(k.obj(carrier).parent, leg.parts[2]) for leg in each(module)}  # fmt: skip
        z.move_part(carrier, last, rot=lambda i: (0, sign * bend(i), 0))
    legs = module.LEGS if isinstance(module.LEGS, dict) else dict(enumerate(module.LEGS))  # fmt: skip
    for name, leg in legs.items():
        foot = (feet or {}).get(name, lambda i: (0.0, 0.0))
        rows = []
        for i in range(1, last + 1):
            ahead, high = foot(i)
            goal = ciag.reach(ahead, high, body(i), down(i), size)
            if bend:
                goal = ciag.unbend(goal, sign * bend(i), ankles[leg.parts[2]], pivot)
            legal.check(goal, f"{module.__name__} {name} frame {i}")
            to, long = np.hypot(leg.thigh[0] + leg.shin[0] + goal[0], leg.thigh[1] + leg.shin[1] + goal[1]), np.hypot(*leg.thigh) + np.hypot(*leg.shin)  # fmt: skip
            if to > long + 0.03:
                raise ValueError(f"{module.__name__} {name} frame {i}: the leg is {to - long:.2f} too short, lower the body")  # fmt: skip
            row = przegub.step(leg, *goal)
            if bend:  # the sole stays flat
                row[leg.parts[2]] = tuple(np.subtract(row[leg.parts[2]], (0, sign * bend(i), 0)))  # fmt: skip
            rows.append(row)
        for part in rows[0]:
            z.move_part(part, last, rot=lambda i, part=part: rows[i - 1][part])
    return root


def each(module):
    return module.LEGS.values() if isinstance(module.LEGS, dict) else module.LEGS


def rest_in(frame, name):
    """Rest place of a joint in the plane of the steps: (x, height) in the frame of its stand."""
    place = frame.matrix_world.inverted() @ k.obj(name).matrix_world.translation
    return place.x, place.z


def camera(last, keys, shake=None):
    """keys: (beat of the shot, place, aim, lens), ... One key is a camera that stands. shake(i): metres."""
    points = [(beat, (*loc, *aim, lens)) for beat, loc, aim, lens in keys]
    row = lambda i: np.array(z.beats(i, *points), float)
    move = shake or (lambda i: (0, 0, 0))
    cam = k.camera(tuple(row(1)[:3]), tuple(row(1)[3:6]), float(row(1)[6]))
    k.film(cam, last, lambda i: tuple(row(i)[:3] + move(i)), lambda i: tuple(row(i)[3:6]), lambda i: float(row(i)[6]))  # fmt: skip
    cam.data.clip_end = 3000
    cam.data.clip_start = 0.05
    return cam


def shots(plan, stage, cameras, shake=None, jumps=None):
    """{shot: function(last)} for kadry.py. stage(last, now, shot) builds the world and the actors.

    now(fn) turns a track of the film into a motion of this shot. shake(frame of the film): metres.
    jumps = {shot: bar}: the tracks of this shot and of the next ones go on from that bar of the story.
    """
    if set(plan) != set(cameras):
        raise ValueError(f"shots without a camera or a plan: {set(plan) ^ set(cameras)}")  # fmt: skip

    def one(shot, first):
        def build(last):
            now = lambda fn: ciag.clock(fn, first)
            look = stage(last, now, shot)
            camera(last, cameras[shot], now(shake) if shake else None)
            return look or z.LOOK

        return build

    return {name: one(name, first) for name, first in rozklad.story(plan, jumps).items()}  # fmt: skip


def joint(name):
    """Place of a part in the world on the present frame."""
    bpy.context.view_layer.update()
    return np.array(k.obj(name).matrix_world.translation)
