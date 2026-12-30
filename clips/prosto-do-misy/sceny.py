# ABOUTME: The shots of the film "Prosto do misy": a boiler throws stones at a bowl and the hero helps with his helmet.
# ABOUTME: All stones fly in the plane y = 0 with the same gravity. Each function builds one shot.
import bpy
import numpy as np

import rozklad
import scena as z  # opens the way to the library
import kamienie
import kit as k
import kociol
import misa
import muchomor
import nosiciel
import petla
import ruch as r
import swiat_szosa

beat = z.beat
G = 0.014  # metres in a frame, squared
BALL = 1.1  # radius of a stone
BOILER = np.array((-13.0, 0.0, 0.0))
MOUTH = np.array((-12.9, 0.0, 8.3 + BALL))
BOWL = np.array((17.0, 0.0, 0.0))
DECK = np.array((17.0, 0.0, 8.9 + BALL))
SHORT = np.array((8.0, 0.0, 0.2 + BALL))  # here the first stone falls
EDGE = np.array((11.85, 0.0, 8.4))  # and here the second one touches the bowl
FALL = np.array((9.4, 0.0, 0.2 + BALL))
REST = (
    np.array((12.0, -5.0, 0.3 + BALL)),
    np.array((8.6, -10.5, 0.2 + BALL)),
)  # the stones that missed


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def length(a, b, high):
    """Frames of a flight from a to b with the top at the height `high`, and frames of its way up."""
    up = np.sqrt(2 * (high - a[2]) / G)
    return up + np.sqrt(2 * (high - b[2]) / G), up


def arc(t, a, b, high):
    """Place of the stone t frames after the start."""
    long, up = length(a, b, high)
    x, y, _ = np.array(a) + (np.array(b) - a) * t / long
    return np.array((x, y, high - G * (t - up) ** 2 / 2))


def fly(i, start, *legs):
    """A chain of flights (a, b, height) from the beat `start`. Before and after it the stone rests."""
    t = i - beat(start)
    for a, b, high in legs:
        long = length(a, b, high)[0]
        if t < long:
            return arc(max(t, 0), a, b, high)
        t -= long
    return np.array(legs[-1][1])


# the first flight goes through the place where the helmet will wait
_up = length(MOUTH, SHORT, 19)[1]
_t = _up + np.sqrt(2 * (19 - 7.0 - BALL) / G)
HIT = arc(_t, MOUTH, SHORT, 19)
STAND = HIT[0] - 0.6  # x of the hero under the arc


def arena(last, judge=(-0.5, 9, 0.1)):
    swiat_szosa.figure()
    swiat_szosa.mood()
    k.lamp("copper", (-24, -26, 22), (-6, 0, 5), 26000, "#FFB070", 8)
    k.lamp("bowl", (30, -30, 26), (17, 0, 8), 22000, "#FFD8A0", 8)
    z.put(kociol, tuple(BOILER), 1.3, 0)
    z.put(misa, tuple(BOWL), 0.75, 0)
    z.put(petla, (-15, 17, 0), 1.5, 15)
    z.put(nosiciel, judge, 1.8, 10)


def arms(last, power):
    """The judge: 1 = both arms wide up, -1 = both arms down."""
    for side in "lp":
        z.move_part(f"nosiciel_reka_{side}", last, rot=lambda i: (0, 75 * power(i), 0))  # fmt: skip


def boiler(last, crank=lambda i: 0.0, knob=lambda i: 0.0, aim=lambda i: 0.0, shot=None):
    """crank and knob(frame): degrees. aim(frame): the chimney bends to the bowl. shot: beat of the throw."""
    kick = lambda i: (
        np.exp(-(i - beat(shot)) / 9) if shot is not None and i >= beat(shot) else 0.0
    )
    z.move_part("kociol_korba", last, rot=lambda i: (0, crank(i), 0))
    z.move_part("kociol_pokretlo", last, rot=lambda i: (0, knob(i), 0))
    z.move_part("kociol_komin", last, rot=lambda i: (0, 14 * aim(i) - 22 * kick(i), 0), loc=lambda i: (0, 0, -0.35 * kick(i)))  # fmt: skip


def stones(last, *paths):
    """Loose stones. A path is a place or place(frame); a pair (place, size) changes the size too."""
    heap = kamienie.figure()
    bpy.context.view_layer.update()
    picks = [k.obj(f"kamienie_{n}") for n in (4, 11, 46, 5)][: len(paths)]
    for o, path in zip(picks, paths, strict=True):
        way, size = path if isinstance(path, tuple) else (path, lambda i: 1.0)
        place = way if callable(way) else (lambda i, q=way: q)
        o.parent = None
        full = BALL / (max(o.dimensions) / 2)
        roll = lambda i, p=place: (
            np.degrees((p(i)[1] - p(1)[1]) / -BALL),
            np.degrees((p(i)[0] - p(1)[0]) / BALL),
            0,
        )
        k.act(o, last, loc=lambda i, p=place: tuple(p(i)), rot=roll, size=lambda i, s=size, q=full: q * max(s(i), 0.001))  # fmt: skip
    for o in heap.children_recursive:
        if o not in picks:
            bpy.data.objects.remove(o)


def grow(i, a):
    """The boiler blows a stone out of its chimney from the beat a on."""
    q = z.go(i, a, a + 1.5)
    return q, MOUTH - (0, 0, 1.6 * (1 - q))


def hero(
    last, place, heading=lambda i: 0.0, gaze=None, dip=lambda i: 0.0, jump=lambda i: 0.0
):
    root = z.driver(last, place, heading)
    root.animation_data_clear()
    k.act(
        root,
        last,
        loc=lambda i: (*place(i), 0.2 + jump(i)),
        rot=lambda i: (0, dip(i), heading(i)),
    )
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)
    return root


def follow(place, eye):
    """The hero, who looks to +x, keeps his eye on place(frame)."""

    def turn(i):
        way = np.array(place(i)) - np.array(eye(i))
        side = np.degrees(np.arctan2(way[1], way[0]))
        return 0, float(np.clip(-np.degrees(np.arctan2(way[2], np.hypot(way[0], way[1]))), -50, 15)), float(np.clip(side, -120, 120))  # fmt: skip

    return turn


# the wheel of the boiler; the camera looks past the road, so no vehicle is in the picture
KNOB = BOILER + (0.70, -3.16, 1.56)
AXLE = np.array((0.208, -0.978, 0.0))
CLOSE = (
    tuple(KNOB + 3.6 * AXLE + (0, 0, 0.25)),
    tuple(KNOB),
)  # the first and the last picture
SIDE = ((2, -44, 7), (2, 0, 10.5))  # the whole flight


def wide(last):
    z.camera(last, lambda i: SIDE[0], lambda i: SIDE[1], 31)


def korba(last):
    arena(last)
    boiler(last, lambda i: 360 * z.go(i, 8, 11), aim=lambda i: z.go(i, 15.5, 17))
    stones(last, (lambda i: grow(i, 11.5)[1], lambda i: grow(i, 11.5)[0]))
    t = lambda i: z.go(i, 1, 9)
    z.camera(
        last,
        lambda i: mix(CLOSE[0], (-9, -27, 5.5), t(i)),
        lambda i: mix(CLOSE[1], (-7.5, 0, 5.6), t(i)),
        32,
    )
    return z.LOOK


def missed(i, start, leg, rest, more=None):
    """A flight that ends on the road; then the stone hops and rolls to its rest."""
    legs = [leg] + ([more] if more else [])
    land = legs[-1][1]
    stop = land + (0.8, 0, 0)
    end = start + sum(length(*q)[0] for q in legs) / rozklad.BEAT
    place = fly(i, start, *legs, (land, stop, land[2] + 0.9))
    q = r.ease(i, beat(end + 1.2), beat(end + 5.5))
    return place * (1 - q) + rest * q


def za_krotko(last):
    arena(last)
    boiler(last, aim=lambda i: 1 - z.go(i, 4, 6), shot=2)
    stones(last, lambda i: missed(i, 2, (MOUTH, SHORT, 19), REST[0]))
    arms(last, lambda i: -z.bump(i, 8.5, 9.5, 17, 18))
    wide(last)
    return z.LOOK


WAIT = (-2.5, -13.0)  # here the hero watches


def mocniej(last):
    arena(last)
    crank = lambda i: 720 * z.go(i, 9, 16)
    boiler(
        last, crank, lambda i: -540 * z.go(i, 8, 16), lambda i: -1.2 * z.go(i, 20, 22)
    )
    stones(last, REST[0], (lambda i: grow(i, 16)[1], lambda i: grow(i, 16)[0]))
    way = lambda i: z.beats(i, (0, (15.0, -36.0)), (7, WAIT), (24, WAIT))
    lead = lambda i: 90 + 38 * (1 - z.go(i, 4, 7))
    hero(last, way, lead, lambda i: (0, -12 * z.go(i, 16, 18), 55 * z.go(i, 8, 10)))
    t = lambda i: z.go(i, 5, 12)
    z.camera(
        last,
        lambda i: (4 - 12 * t(i), -40 + 18 * t(i), 5.5 - 0.8 * t(i)),
        lambda i: (-5.5 - 6.6 * t(i), 0, 5.8 - 0.6 * t(i)),
        32,
    )
    return z.LOOK


def prawie(last):
    arena(last)
    boiler(last, aim=lambda i: -1.2 * (1 - z.go(i, 4, 6)), shot=2)
    ball = lambda i: missed(
        i, 2, (MOUTH, EDGE, 22), REST[1], (EDGE, FALL, EDGE[2] + 0.8)
    )
    stones(last, REST[0], ball)
    eye = (*WAIT, 6.0)

    def look(i):
        x, y, h = np.array(ball(i)) - eye
        return 0, float(np.clip(-np.degrees(np.arctan2(h, np.hypot(x, y))), -50, 15)), float(np.clip(np.degrees(np.arctan2(y, x)) - 90, -110, 110))  # fmt: skip

    hero(last, lambda i: WAIT, lambda i: 90.0, look)
    arms(last, lambda i: -z.bump(i, 9.5, 10.5, 24, 25))
    wide(last)
    return z.LOOK


def pod_lukiem(last):
    arena(last)
    boiler(last)
    stones(last, *REST)
    way = [(1, WAIT), (4, (-2.3, -8.0)), (9, (0.0, -1.5)), (13, (STAND + 1.8, 0.0)), (15, (STAND + 1.8, 0.0)), (17, (STAND - 0.9, 0.0)), (19, (STAND - 0.9, 0.0)), (21, (STAND, 0.0)), (28, (STAND, 0.0))]  # fmt: skip
    place = lambda i: tuple(
        np.mean([z.beats(max(i + q, 1), *way) for q in range(-8, 9, 2)], axis=0)
    )
    turn = lambda i: z.beats(i, (2, 90.0), (6, 55.0), (12, 0.0), (28, 0.0))
    look = lambda i: (
        0,
        -20 * z.bump(i, 12.5, 13.5, 16, 17)
        - 50 * z.go(i, 17, 18.5)
        + 45 * z.go(i, 24.6, 26),
        150 * z.bump(i, 12.5, 14, 15.5, 17) + 165 * z.go(i, 24.6, 26),
    )
    # he tries the header without a stone
    test = lambda i: 0.9 * z.bump(i, 21, 21.5, 21.5, 22) + 1.2 * z.bump(i, 23, 23.6, 23.6, 24.2)  # fmt: skip
    hero(last, place, turn, look, jump=test)
    t = lambda i: z.go(i, 3, 22)
    z.camera(
        last,
        lambda i: (6 - 1 * t(i), -40 + 11 * t(i), 5),
        lambda i: (1 + 1.5 * t(i), 0, 5.6),
        32,
    )
    return z.LOOK


HEAD_ON = ((MOUTH, HIT, 19.0), (HIT, DECK, 14.5))
SCORE = (
    8 + length(*HEAD_ON[0])[0] / rozklad.BEAT
)  # the beat of the touch, when the throw is on the beat 8


HOLD = 4  # frames that the stone stays on the helmet
HOPS = [
    (DECK, DECK + (0.7, 0, 0), DECK[2] + 1.0),
    (DECK + (0.7, 0, 0), DECK + (1.0, 0, 0), DECK[2] + 0.25),
]
CUT = 16  # the beat of the cut from the throw to the bowl


def header(i):
    """The throw on the beat 8 with a short rest on the helmet."""
    touch = beat(SCORE)
    if i >= touch:
        i = max(i - HOLD, touch)
    return fly(i, 8, *HEAD_ON, *HOPS)


def glowka(last):
    arena(last)
    boiler(
        last,
        lambda i: 360 * z.go(i, 1, 4),
        aim=lambda i: z.bump(i, 5, 7, 11, 13),
        shot=8,
    )
    ball = lambda i: header(i) if i >= beat(8) else grow(i, 3)[1]
    stones(last, *REST, (ball, lambda i: grow(i, 3)[0]))
    dip = lambda i: 10 * z.bump(i, SCORE + 0.27, SCORE + 0.6, SCORE + 0.8, SCORE + 2)
    # he goes down under the weight and throws the stone up
    push = lambda i: 0.9 * z.bump(i, SCORE + 0.25, SCORE + 0.8, SCORE + 0.8, SCORE + 1.5)  # fmt: skip
    eye = lambda i: (STAND + 0.4, 0, 6)
    hero(last, lambda i: (STAND, 0.0), lambda i: 0.0, follow(ball, eye), dip, push)
    wide(last)
    return z.LOOK


def w_srodku(last):
    arena(last)
    boiler(
        last,
        knob=lambda i: 360 * z.go(i, 6, 12) + 360 * z.go(i, 13, 18),
        aim=lambda i: 1.3 * r.wave(i, 24) * z.bump(i, 6, 7, 17, 19),
    )
    ball = lambda i: header(i + rozklad.BEAT * CUT)
    stones(last, *REST, ball)
    glad = lambda i: (
        1.1 * abs(np.sin(np.pi * (i - beat(6)) / 15))
        if beat(6) <= i < beat(18)
        else 0.0
    )
    hero(last, lambda i: (STAND, 0.0), lambda i: 0.0, lambda i: (0, -14, 0), jump=glad)
    arms(last, lambda i: z.go(i, 4, 5) - 0.35 * z.bump(i, 9, 9.5, 9.5, 10) - 0.35 * z.bump(i, 11, 11.5, 11.5, 12))  # fmt: skip
    t = lambda i: z.go(i, 3, 14)
    z.camera(last, lambda i: (33 + 3 * t(i), -20 - 4 * t(i), 17 + t(i)), lambda i: (15 - 5 * t(i), 0, 9 - 1.5 * t(i)), 32)  # fmt: skip
    return z.LOOK


HUGE = 4.0  # size of the last stone


def wiekszy(last):
    arena(last, (8, 17, 0.1))
    boiler(last, lambda i: 720 * z.bump(i, 12, 20, 90, 91), aim=lambda i: 0.0)
    way = lambda i: z.beats(
        i, (0, (-8.0, 74.0)), (5, (-3.0, 32.0)), (9.5, (-1.5, 9.0)), (28, (-1.5, 9.0))
    )
    car = z.put(muchomor, (0, 0, 0), 1.0, 0)
    k.act(
        car,
        last,
        loc=lambda i: (*way(i), 0.2),
        rot=lambda i: (0, 0, 90 + 5 * z.bump(i, 1, 3, 8, 11)),
    )
    for n in range(4):
        z.move_part(
            f"muchomor_kolo_{n}",
            last,
            rot=lambda i: (0, np.degrees((way(i)[1] - 74) / muchomor.WHEEL), 0),
        )
    z.move_part("muchomor_kopula", last, rot=lambda i: (0, 0, -59))
    big = lambda i: np.array((*way(i), 6.6 + 0.2 + 0.86 * HUGE * BALL))
    stones(last, *REST, (big, lambda i: HUGE), DECK + (1.0, 0, 0))
    place = lambda i: (STAND + 6.0 * z.go(i, 11, 14), -2.0 * z.go(i, 11, 14))
    # he has turned to the boiler; he backs away from the big stone
    gaze = lambda i: (0, -14 * z.go(i, 6, 9), -75 * z.go(i, 3, 5))
    start = lambda i: 1.0 * z.bump(i, 9.8, 10.2, 10.3, 10.8)
    hero(last, place, lambda i: 180.0, gaze, jump=start)
    t = lambda i: z.go(i, 15.5, 23.5)
    z.camera(
        last,
        lambda i: mix((3, -37, 8), CLOSE[0], t(i)),
        lambda i: mix((-1.5, 0, 6.6), CLOSE[1], t(i)),
        32,
    )
    return z.LOOK
