# ABOUTME: The shots of the film "Ile to ma głów?": a many-headed creature in the mist is a queue behind a small shell.
# ABOUTME: The path runs along y; the queue looks to the camera. Each function builds one shot.
import numpy as np

import scena as z  # opens the way to the library
import blaszak
import kit as k
import kolos
import muszla
import piechur
import swiat_sciezka

beat = z.beat
# the queue: module, place, size, turn
QUEUE = {
    "kolos": (kolos, (-0.8, 2.0, 0.1), 1.3, -12),
    "blaszak": (blaszak, (-2.35, 7.6, 0.2), 1.78, 22),
    "piechur": (piechur, (-0.2, 13.6, 0.3), 1.95, 26),
}
STEP = 0.8  # the queue moves so far, when the shell has gone on
SHELL = np.array((0.3, -5.6, -0.15))
WAITING = 3.0  # metres that the shell has still to go, before the queue moves
TAIL = (-1.6, 22.0)  # the last place in the queue
FIST = np.array((-0.7, 1.7, 1.15))
CLOSE = ((-2.0, -2.6, 1.5), tuple(FIST + (0, 0, 0.1)))  # the first and the last picture
FAR = ((2.2, -34, 6.0), (-0.6, 6, 6.8))  # the creature, seen along the path


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def path(front=1.0):
    """front: light on the side of the camera; in the shade the queue is one dark shape."""
    swiat_sciezka.figure()
    swiat_sciezka.mood()
    k.obj("front").data.energy *= front


def queue(last, steps=None):
    """The three machines. steps: beats of their hops to the camera; without them they stand at the end place."""
    for n, (name, (module, place, size, turn)) in enumerate(QUEUE.items()):
        root = z.put(module, place, size, turn)
        if not steps:
            continue
        start = steps[n]
        t = lambda i, a=start: float(np.clip((i - beat(a)) / 11, 0, 1))
        rest = np.array(place)
        k.act(
            root,
            last,
            loc=lambda i, t=t, q=rest: tuple(
                q + (0, STEP * (1 - t(i)), 0.7 * 4 * t(i) * (1 - t(i)))
            ),
        )


def still(last):
    """The queue and the shell before the move. The first and the last shot show them after it."""
    queue(last, (99, 99, 99))
    shell(last, lambda i: WAITING)


def shell(
    last, y=lambda i: 0.0, left=lambda i: 1.0, right=lambda i: 1.0, turn=lambda i: 0.0
):
    """The small shell crawls to the camera. y(frame): metres still to go."""
    root = z.put(muszla, tuple(SHELL), 2.2, -90)
    k.act(
        root,
        last,
        loc=lambda i: tuple(SHELL + (0, y(i), 0)),
        rot=lambda i: (0, 0, -90 + turn(i)),
    )
    for name, side, up in (("l", 1, left), ("r", -1, right)):
        # a hidden horn is a small point inside the shell
        inside = np.array((0.35, 0.12 * side, 0.75))
        o = k.obj(f"muszla_rog_{name}")
        k.act(o, last, loc=lambda i, up=up, q=inside: tuple(q * (1 - up(i))), size=lambda i, up=up: max(up(i), 0.001))  # fmt: skip


def ground(x, y):
    """Height of the ground on the way of the hero: the path is low, the moss beside it is high."""
    return (
        0.1
        + 1.35 * float(np.clip((x - 3.0) / 3.5, 0, 1))
        + 0.7 * float(np.clip((y - 12) / 10, 0, 1))
    )


def hero(last, place, heading, gaze=None, tilt=lambda i: 0.0, jump=lambda i: 0.0):
    root = z.driver(last, place, heading)
    root.animation_data_clear()
    k.act(
        root,
        last,
        loc=lambda i: (*place(i), ground(*place(i)) + jump(i)),
        rot=lambda i: (tilt(i), 0, heading(i)),
    )
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)
    return root


def shrug(last, power):
    """The machines look for a better place, one after another. power(n, frame): 0 to 1."""
    z.move_part("kolos_ramie_p", last, rot=lambda i: (0, -34 * power(0, i), 0))
    z.move_part("blaszak_ramie_l", last, rot=lambda i: (0, 30 * power(1, i), 0))
    z.move_part(
        "blaszak_glowa", last, rot=lambda i: (0, 20 * power(1, i), 30 * power(1, i))
    )
    z.move_part("piechur_czapa", last, rot=lambda i: (-12 * power(2, i), 0, 0))
    z.move_part("piechur_plecy", last, rot=lambda i: (0, 14 * power(2, i), 0))


def piesc(last):
    path(0.5)
    queue(last)
    shell(last)
    t = lambda i: z.go(i, 1, 14.5)
    up = lambda i: 3.0 * np.sin(np.pi * t(i))
    z.camera(last, lambda i: tuple(np.array(mix(CLOSE[0], FAR[0], t(i))) + (0, 0, up(i))), lambda i: mix(CLOSE[1], FAR[1], t(i)), 38)  # fmt: skip
    return z.LOOK


def stworzenie(last):
    path(0.5)
    still(last)
    z.move_part("kolos_przedramie_l", last, rot=lambda i: (-62 * z.bump(i, 3, 5, 8, 10), 18 * z.bump(i, 3, 5, 8, 10), 0))  # fmt: skip
    z.move_part(
        "blaszak_glowa", last, rot=lambda i: (0, 38 * z.bump(i, 9, 10.5, 14, 16), 0)
    )
    z.move_part(
        "piechur_plecy", last, rot=lambda i: (0, 22 * z.bump(i, 15, 17, 20, 22), 0)
    )
    t = lambda i: z.go(i, 0, 22)
    z.camera(
        last,
        lambda i: (1.6 - 0.8 * t(i), -43 + 5 * t(i), 5.5),
        lambda i: (-0.7, 6, 7.0),
        60,
    )
    return z.LOOK


def blizej(last):
    path(0.6)
    still(last)
    y = lambda i: z.beats(
        i,
        (0, -56.0),
        (8, -27.0),
        (13, -27.0),
        (17, -21.0),
        (20, -21.0),
        (22.5, -26.0),
        (24, -26.0),
    )
    x = lambda i: float(np.interp(y(i), (-66, -44, -20), (10.5, 8.5, 4.6)))
    lead = lambda i: 90 + 12 * z.go(i, 1, 9) - 12 * z.bump(i, 14, 16, 90, 91)
    gaze = lambda i: (
        0,
        -30 * z.go(i, 8, 10),
        32 * z.bump(i, 9.5, 10.5, 11.5, 12.8) - 32 * z.bump(i, 18, 19, 23, 24),
    )
    hero(last, lambda i: (x(i), y(i)), lead, gaze)
    z.move_part(
        "piechur_plecy", last, rot=lambda i: (0, 18 * z.bump(i, 18, 19, 21, 23), 0)
    )
    t = lambda i: z.go(i, 8, 20)
    z.camera(last, lambda i: (4.5, -52 + 6 * t(i), 5.0), lambda i: (0.4, 4, 6.6), 40)
    return z.LOOK


def za_duzo(last):
    path(0.6)
    still(last)
    times = ((1, 4, 17, 20), (5, 8, 18, 21), (12, 15, 19, 22))
    shrug(last, lambda n, i: z.bump(i, *times[n]))
    t = lambda i: z.go(i, 0, 22)
    z.camera(
        last,
        lambda i: (0.6 - 0.6 * t(i), -24, 7),
        lambda i: (-0.7, 6, 9.2 + 0.4 * t(i)),
        50,
    )
    return z.LOOK


WATCH = (9.0, -4.0)  # here the hero sees the queue from its side
ROUND = [
    (0, (5.6, -26.0)),
    (2, (5.6, -26.0)),
    (8, (6.6, -17.0)),
    (14, (8.4, -9.0)),
    (20, WATCH),
    (24, WATCH),
]


def smooth(i, way, wide=14):
    return tuple(
        np.mean(
            [z.beats(max(i + q, 1), *way) for q in range(-wide, wide + 1, 2)], axis=0
        )
    )


def na_skos(last):
    path(0.8)
    still(last)
    lead = lambda i: 90 - 22 * z.bump(i, 2, 5, 9, 16)
    hero(
        last,
        lambda i: smooth(i, ROUND),
        lead,
        lambda i: (0, -20, 10 + 45 * z.go(i, 6, 18)),
    )
    t = lambda i: z.go(i, 3, 23)
    a = lambda i: np.radians(-86 + 40 * t(i))
    z.camera(last, lambda i: (0 + 45 * np.cos(a(i)), 4 + 45 * np.sin(a(i)), 7 + 3 * t(i)), lambda i: (0.5 + 1.5 * t(i), 4, 6.2), 36)  # fmt: skip
    return z.LOOK


SIDE = ((40, 1, 10), (0, 7, 5.6))  # the queue from its side


def troje(last):
    path()
    queue(last, (99, 99, 99))
    crawl = lambda i: 1.5 * (1 - (i - 1) / last) + 1.5
    shell(last, crawl, lambda i: 1.0, lambda i: 1 - 0.9 * z.bump(i, 23, 23.6, 25, 25.8))
    hero(
        last,
        lambda i: WATCH,
        lambda i: 90.0,
        lambda i: (0, -14 + 26 * z.go(i, 17, 19), 55 + 40 * z.go(i, 16, 19)),
    )
    t = lambda i: z.go(i, 1, 10)
    c = lambda i: z.go(i, 15.5, 23)
    place = lambda i: mix(mix((31.26, -28.37, 10), SIDE[0], t(i)), (13, -22, 4.0), c(i))
    aim = lambda i: mix(mix((2, 4, 6.2), (-1, 8, 6.0), t(i)), (1.2, -1.5, 3.2), c(i))
    z.camera(last, place, aim, 36)
    return z.LOOK


JOIN = [(0, WATCH), (1, WATCH), (7, (8.0, 17.0)), (10, (3.0, 25.5)), (13, (-1.3, 23.6)), (15, (-1.6, 22.8)), (19, (-1.6, 22.8)), (20.5, TAIL), (28, TAIL)]  # fmt: skip


def ogon(last):
    path()
    hops = (17, 18, 19)
    queue(last, hops)
    shell(last, lambda i: 1.5 * (1 - z.go(i, 13, 16.5)))
    turn = lambda i: z.beats(
        i, (1, 90.0), (5, 97.0), (9, 150.0), (13, 262.0), (15, 270.0), (28, 270.0)
    )
    # he copies the hop of the queue, too late
    late = lambda i: 1.1 * z.bump(i, 21, 21.5, 21.5, 22) + 0.7 * z.bump(i, 24, 24.4, 24.4, 24.8)  # fmt: skip
    hero(
        last,
        lambda i: smooth(i, JOIN, 10),
        turn,
        lambda i: (0, -16, -25 * z.go(i, 22, 23.5)),
        jump=late,
    )
    t = lambda i: z.go(i, 0, 14)
    z.camera(
        last,
        lambda i: mix(SIDE[0], (41, -5, 11), t(i)),
        lambda i: mix((1, 8, 5.4), (0, 9, 5.4), t(i)),
        33,
    )
    return z.LOOK


def czwarty_garb(last):
    path(0.5)
    queue(last)
    shell(last, turn=lambda i: 55 * z.bump(i, 5, 7, 10, 12))
    # the hero looks out at the side of the creature
    peek = lambda i: 5.8 * z.bump(i, 0.5, 2.5, 10, 13)
    hero(last, lambda i: (TAIL[0] + 2.2 + peek(i), TAIL[1]), lambda i: 270.0, lambda i: (0, 8, -12), lambda i: 9 * z.bump(i, 1, 2.5, 10, 12))  # fmt: skip
    t = lambda i: z.go(i, 9, 19.5)
    up = lambda i: 3.0 * np.sin(np.pi * t(i))
    z.camera(last, lambda i: tuple(np.array(mix(FAR[0], CLOSE[0], t(i))) + (0, 0, up(i))), lambda i: mix(FAR[1], CLOSE[1], t(i)), 38)  # fmt: skip
    return z.LOOK
