# ABOUTME: The shots of the film "Strach ma wielki nos": a huge flying drill is afraid of a small shell.
# ABOUTME: Each function builds one shot. The shell sits at SHELL, the monster comes from the right.
import numpy as np

import scena as z  # opens the way to the library
import kit as k
import muszla
import ruch as r
import ryjec
import swiat_przepasc
import swiat_traba
import twierdza

beat = z.beat
SHELL = np.array((0.0, -8.0, -0.24))  # the shell stands on the road
BIG = 2.0  # size of the shell
YAW = -51.3  # the nose of the monster, in its own axes
TILT = 25.0  # and how high it looks
CLOSE = ((-0.6, -14.0, 1.9), (0.0, -8.0, 1.75))  # the first and the last picture


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def road():
    swiat_traba.figure()
    swiat_traba.mood(light=0.8)
    z.put(twierdza, (22, 40, 0), 1.0, 0)
    k.lamp("shell", (-10, -24, 12), tuple(SHELL), 3000, "#FFDDB0", 4)


def lair():
    """The platform with the castle where the monster lives."""
    swiat_przepasc.figure()
    swiat_przepasc.mood(light=0.5)
    k.lamp("steel", (-30, -40, 26), (0, 0, 6), 40000, "#A8C4E8", 10)
    k.lamp("copper", (34, -10, 22), (-6, 4, 8), 26000, "#FFB070", 8)
    return z.put(twierdza, (-13, 6, 0), 0.85, 0)


def shell(last, left, right, place=lambda i: tuple(SHELL), turn=lambda i: 180.0):
    """The shell looks to -x. left(frame), right(frame): 0 = the horn is hidden, 1 = it is up."""
    root = z.put(muszla, tuple(place(1)), BIG, 0)
    k.act(root, last, loc=place, rot=lambda i: (0, 0, turn(i)))
    for name, side, up in (("l", 1, left), ("r", -1, right)):
        # a hidden horn is a small point inside the shell
        inside = np.array((0.35, 0.12 * side, 0.75))
        o = k.obj(f"muszla_rog_{name}")
        k.act(o, last, loc=lambda i, up=up, q=inside: tuple(q * (1 - up(i))), size=lambda i, up=up: max(up(i), 0.001))  # fmt: skip
    return root


def monster(last, place, yaw, pitch, spin, size=1.0, shiver=lambda i: 0.0):
    """The nose looks to yaw(frame) degrees from +x and pitch(frame) degrees up. spin(frame): turns of the drill."""
    fly = k.empty("fly")
    tip = k.empty("tip", fly)
    root = z.put(ryjec, (0, 0, 0), size, 0)
    root.parent = tip
    root.rotation_euler = (0, 0, np.radians(-YAW))
    middle = np.array((-1.0, 0, 5.0)) * size
    k.act(fly, last, loc=lambda i: tuple(np.array(place(i)) + (0, 0.12 * shiver(i) * np.sin(2.1 * i), 0.25 * r.wave(i, 2))), rot=lambda i: (0, 0, yaw(i)))  # fmt: skip

    def swing(i):
        """The body turns round its own middle."""
        a = np.radians(TILT - pitch(i))
        x, _, h = middle
        return (-(x * np.cos(a) + h * np.sin(a)), 0, -(-x * np.sin(a) + h * np.cos(a)))

    k.act(tip, last, loc=swing, rot=lambda i: (2.5 * r.wave(i, 1), TILT - pitch(i), 0))
    z.move_part("ryjec_wiertlo", last, rot=lambda i: (360 * spin(i), 0, 0))
    k.obj("ryjec_iskra").scale = (0.001,) * 3
    return fly


def hero(last, x, y, heading=None, gaze=None):
    z.driver(last, lambda i: (x(i), y(i)), heading)
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)


def znalezisko(last):
    road()
    peek = lambda i: 0.45 * z.bump(i, 2, 2.6, 4.4, 4.7) + z.go(i, 6, 6.7)
    shell(
        last,
        peek,
        lambda i: z.go(i, 8, 8.7),
        turn=lambda i: 180 - 12 * z.bump(i, 9, 10, 20, 22),
    )
    x = lambda i: z.beats(i, (6, -36.0), (18, -11.0), (24, -11.0))
    hero(last, x, lambda i: -5.0, gaze=lambda i: (0, 14 * z.go(i, 17, 18.5), 0))
    t = lambda i: r.ease(i, beat(5), beat(16))
    z.camera(last, lambda i: mix(CLOSE[0], (-4.5, -30, 3.2), t(i)), lambda i: mix(CLOSE[1], (-4.5, -4, 4.4), t(i)), 34)  # fmt: skip
    return z.LOOK


def nad_droga(last):
    road()
    shell(last, lambda i: 1 - 0.5 * z.go(i, 15, 16), lambda i: 1.0)
    hero(
        last,
        lambda i: -11.0,
        lambda i: -5.0,
        gaze=lambda i: (0, 14 * (1 - z.go(i, 6, 8)) - 34 * z.go(i, 7, 10), 0),
    )
    place = lambda i: z.beats(
        i, (1, (24.0, 16.0, 40.0)), (13, (14.0, 2.0, 18.0)), (20, (13.0, 0.0, 16.5))
    )
    monster(last, place, lambda i: 190.0, lambda i: -35.0, lambda i: 0.012 * i, 1.9)
    t = lambda i: z.go(i, 1, 13)
    z.camera(
        last,
        lambda i: (-4 + 2 * t(i), -34, 1.6),
        lambda i: (-4 + 6 * t(i), 0, 4.8 + 4.2 * t(i)),
        30,
    )
    return z.LOOK


def wiertlo(last):
    lair()
    place = lambda i: z.beats(i, (0, (-14.0, 13.5, 6.0)), (3, (-12.0, 13.5, 6.0)), (10, (4.0, 9.0, 7.5)), (22, (2.5, -13.0, 7.2)), (24, (2.5, -13.5, 7.2)))  # fmt: skip
    yaw = lambda i: z.beats(i, (0, 0.0), (7, -10.0), (13, -112.0), (24, -118.0))
    spin = lambda i: 0.0002 * max(i - beat(9), 0) ** 1.8
    monster(last, place, yaw, lambda i: 6 - 9 * z.go(i, 14, 22), spin, 1.25)
    t = lambda i: z.go(i, 4, 22)
    z.camera(
        last,
        lambda i: (-2 + 4.5 * t(i), -40 + 9 * t(i), 8 - 1.5 * t(i)),
        lambda i: (-4 + 6.5 * t(i), 4, 7.5),
        34,
    )
    return z.LOOK


def rogi(last):
    road()
    shell(last, lambda i: 1 - z.go(i, 12, 12.5), lambda i: 1 - z.go(i, 8, 8.5), turn=lambda i: 180 + 25 * z.go(i, 1, 3) - 40 * z.go(i, 15, 17))  # fmt: skip
    hero(last, lambda i: -11.0, lambda i: -5.0, gaze=lambda i: (0, -30, 0))
    place = lambda i: z.beats(
        i, (0, (20.0, -3.0, 16.0)), (9, (11.5, -7.0, 8.2)), (20, (11.0, -7.0, 7.6))
    )
    monster(last, place, lambda i: 181.0, lambda i: -32.0, lambda i: 0.035 * i, 1.2)
    t = lambda i: z.go(i, 0, 14)
    z.camera(
        last,
        lambda i: (-0.5 + 1.2 * t(i), -21 + 2 * t(i), 1.7),
        lambda i: (0.2 + 1.2 * t(i), -6, 3.2),
        34,
    )
    return z.LOOK


WALL = np.array(
    (4.6, -8.0)
)  # here the hero stands between them, with his side to the monster


# from the side of the monster: the hero hides the shell
HIDDEN = ((17.0, -17.5, 3.6), (2.5, -7.0, 3.4))


def parawan(last):
    road()
    shell(last, lambda i: 0.0, lambda i: 0.0, turn=lambda i: 165.0)
    way = [(0, (-11.0, -5.0)), (3, (-11.0, -5.0)), (9, (-3.0, 1.5)), (13, (4.0, 0.6)), (16, (6.4, -3.0)), (20, tuple(WALL)), (28, tuple(WALL))]  # fmt: skip
    place = lambda i: tuple(
        np.mean([z.beats(max(i + q, 1), *way) for q in range(-14, 15, 2)], axis=0)
    )
    turn = lambda i: z.beats(
        i, (3, 0.0), (6, 38.0), (10, 5.0), (15, -75.0), (19, -90.0), (28, -90.0)
    )
    hero(
        last,
        lambda i: place(i)[0],
        lambda i: place(i)[1],
        turn,
        lambda i: (0, -8, 60 * z.go(i, 20, 21.5)),
    )
    fly = lambda i: z.beats(
        i, (0, (16.0, -7.0, 9.0)), (14, (18.5, -7.0, 8.0)), (28, (17.5, -7.0, 7.4))
    )
    monster(last, fly, lambda i: 180.0, lambda i: -24.0, lambda i: 0.035 * i, 1.2)
    t, u = lambda i: z.go(i, 2, 18), lambda i: z.go(i, 17, 23.5)
    z.camera(
        last,
        lambda i: mix((1 + 4 * t(i), -34, 5 - 0.5 * t(i)), HIDDEN[0], u(i)),
        lambda i: mix((1 + 4 * t(i), -4, 4.6), HIDDEN[1], u(i)),
        33,
    )
    return z.LOOK


def odrobina(last):
    """The shell comes out in front of the vehicle, and one small horn meets the tip of the drill."""
    road()
    out = lambda i: z.go(i, 3, 9)
    poke = lambda i: z.bump(i, 18, 18.4, 19.2, 20.5)
    place = lambda i: (2.6 * out(i) + 0.7 * poke(i), -8.0 - 6.0 * out(i), SHELL[2])
    turn = lambda i: 165 - 165 * z.go(i, 2.5, 8.5)
    shell(last, lambda i: z.go(i, 12, 12.6), lambda i: 0.0, place, turn)
    hero(last, lambda i: WALL[0] - 1.0 * out(i), lambda i: WALL[1] + 2.4 * out(i), lambda i: -90.0, lambda i: (0, 8 + 8 * z.go(i, 9, 12), 60 - 85 * z.go(i, 8, 11)))  # fmt: skip
    stop = beat(12.6)
    spin = lambda i: 0.035 * min(i, stop)
    # the drill comes down to the small shell, stops, and jumps back from the horn
    fly = lambda i: z.beats(i, (0, (17.5, -7.5, 7.4)), (10, (15.0, -13.5, 6.4)), (13.6, (15.0, -13.5, 6.4)), (14, (18.0, -13.0, 8.6)), (18.2, (17.6, -13.0, 7.8)), (18.8, (19.5, -12.5, 8.0)), (24, (18.8, -12.5, 7.6)))  # fmt: skip
    pitch = lambda i: -20 + 40 * z.go(i, 13.6, 14) - 18 * z.go(i, 15, 17.5) + 12 * z.go(i, 18.3, 18.8)  # fmt: skip
    shiver = lambda i: 1.6 * z.go(i, 13.8, 14.4)
    monster(last, fly, lambda i: 180.0, pitch, spin, 1.2, shiver)
    t = lambda i: z.go(i, 2, 9)
    z.camera(last, lambda i: mix(HIDDEN[0], (7, -33, 3.4), t(i)), lambda i: mix(HIDDEN[1], (7, -8, 4.4), t(i)), 33)  # fmt: skip
    return z.LOOK


def tchorz(last):
    lair()
    place = lambda i: z.beats(i, (0, (17.0, -8.0, 7.5)), (0.4, (17.0, -8.0, 7.5)), (1.2, (19.0, -7.0, 9.5)), (3, (18.5, -6.0, 9.0)), (6, (-4.0, 13.5, 8.5)), (8, (-16.0, 14.5, 7.0)), (12, (-16.0, 14.5, 7.0)), (14, (-13.2, 14.0, 7.0)), (16, (-13.2, 14.0, 7.0)), (16.6, (-16.0, 14.0, 7.0)), (20, (-16.0, 14.0, 7.0)), (23, (-13.0, 14.0, 7.0)), (28, (-13.0, 14.0, 7.0)))  # fmt: skip
    yaw = lambda i: z.beats(
        i,
        (1, 180.0),
        (2, 150.0),
        (4, 180.0),
        (7, 170.0),
        (8.5, 180.0),
        (11.5, 0.0),
        (28, 0.0),
    )
    pitch = lambda i: (
        -10 + 24 * (1 - z.go(i, 0.2, 4)) + 31 * z.bump(i, 0.2, 0.7, 2.4, 4)
    )
    monster(
        last,
        place,
        yaw,
        pitch,
        lambda i: 0.0,
        1.05,
        lambda i: 1 - 0.6 * z.go(i, 10, 12),
    )
    t = lambda i: z.go(i, 3, 10)
    c = lambda i: z.go(i, 14, 24)
    z.camera(
        last,
        lambda i: (3 - 5 * t(i), -42 + 8 * c(i), 9),
        lambda i: (3 - 5 * t(i) - 3 * c(i), 4, 7.5),
        34,
    )
    return z.LOOK


def dwa_nosy(last):
    road()
    hide = lambda i: 1 - z.go(i, 16, 16.5)  # both hide at the same moment
    shell(last, lambda i: z.go(i, 3, 4) * hide(i), lambda i: z.go(i, 9, 10) * hide(i), turn=lambda i: 40 + 140 * z.go(i, 16.5, 18.5))  # fmt: skip
    look = lambda i: (
        45 * z.bump(i, 5, 6, 8, 9)
        - 25 * z.bump(i, 9, 10, 11.5, 12.5)
        + 45 * z.bump(i, 12.5, 13.5, 17, 18)
    )
    hero(last, lambda i: -11.0, lambda i: -5.0, gaze=lambda i: (0, 12, look(i)))
    x = lambda i: (
        24
        + 3 * z.go(i, 16.8, 18)
        - 7.5
        * z.beats(
            i,
            (4, 0.0),
            (7, 0.55),
            (8, 0.55),
            (11, 0.35),
            (14, 1.0),
            (16, 1.0),
            (16.8, 0.0),
        )
    )
    monster(
        last,
        lambda i: (x(i), 47.0, 3.6 - 40 * z.go(i, 17, 19)),
        lambda i: 205.0,
        lambda i: -8.0,
        lambda i: 0.0,
        1.3,
        lambda i: 0.5,
    )
    t = lambda i: r.ease(i, beat(17), last)
    start = lambda i: (
        (-3 + 1.0 * z.go(i, 0, 12), -31 + 3 * z.go(i, 0, 12), 4),
        (0 + 1.5 * z.go(i, 0, 12), 0, 5.6),
    )
    z.camera(
        last,
        lambda i: mix(start(i)[0], CLOSE[0], t(i)),
        lambda i: mix(start(i)[1], CLOSE[1], t(i)),
        34,
    )
    return z.LOOK
