# ABOUTME: The shots of the film "Jeszcze troszeczkę": a car wash with one brush, and a snail who loves to be brushed.
# ABOUTME: The road runs along y; the clients come out of the depth to the camera. Each function builds one shot.
import numpy as np

import scena as z  # opens the way to the library
import brama
import glowica
import kit as k
import lazik
import miotlarz
import ruch as r
import sadzonka
import swiat_fala
import walcownik
import zamiatacz

beat = z.beat
BRUSH = np.array((5.05, 3.2, 0.45))  # the brush on the road, when the sweeper rests
ROAD = 0.15
WORK = 24.0  # lift of the brush at a wheel


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def lane(y):
    """x of the middle of the road, without corners."""
    line = np.array(swiat_fala.LINE, float)
    return float(
        np.mean(
            [np.interp(y + q, line[:, 1], line[:, 0]) for q in np.linspace(-12, 12, 13)]
        )
    )


def along(y):
    """Direction of the road to the camera, in degrees."""
    return float(np.degrees(np.arctan2(-2.0, lane(y - 1) - lane(y + 1))))


def wash():
    swiat_fala.figure()
    swiat_fala.mood()
    z.put(zamiatacz, (8.5, 1, 0.1), 1.25, -65)
    z.put(brama, (19, 27, 0), 1.0, -20)
    z.put(glowica, (-10, 15, 0), 1.2, 35)
    z.put(miotlarz, (-9.5, 0, 0), 0.9, 60)
    z.put(sadzonka, (14, -5, 0.4), 0.8, -20)
    k.lamp("station", (-14, -26, 18), (4, 2, 3), 15000, "#FFE0A8", 6)


def sweeper(last, lift=lambda i: 0.0, sweep=lambda i: 0.0, look=lambda i: 0.0, nod=lambda i: 0.0, tilt=lambda i: 0.0):  # fmt: skip
    """lift(frame): degrees of the brush up. sweep(frame): degrees along the road.
    look, nod, tilt(frame): degrees of the head; look > 0 is into the depth."""
    z.move_part("zamiatacz_miotla", last, rot=lambda i: (-lift(i), sweep(i), 0))
    z.move_part("zamiatacz_glowa", last, rot=lambda i: (nod(i), tilt(i), -look(i)))


def strokes(i, a, b, deep=13.0):
    """Two strokes of the brush in a bar, between the beats a and b."""
    return (
        deep
        * np.sin(2 * np.pi * (i - beat(a)) / 30)
        * z.bump(i, a, a + 0.7, b - 0.7, b)
    )


def client(
    module, last, y, size=1.0, wheels=(), backwards=False, side=0.0, low=lambda y: 0.0
):
    """A machine on the road. wheels: names with their radii. low(y): metres below the road."""
    root = z.put(module, (0, 0, 0), size, 0)
    turn = 180 if backwards else 0
    k.act(
        root,
        last,
        loc=lambda i: (lane(y(i)) + side, y(i), ROAD - low(y(i))),
        rot=lambda i: (0, 0, along(y(i)) + turn),
    )
    way = -1 if backwards else 1
    for name, radius in wheels:
        z.move_part(
            name,
            last,
            rot=lambda i, q=radius: (
                0,
                way * np.degrees((y(1) - y(i)) / (q * size)),
                0,
            ),
        )
    return root


def hero(last, y, roll=lambda i: 0.0, gaze=None, dip=lambda i: 0.0, turn=lambda i: 0.0):
    """The hero comes to the camera. roll(frame): he leans to the brush. dip and turn(frame): degrees to his front and to his side."""
    root = z.driver(last, lambda i: (lane(y(i)), y(i)), lambda i: along(y(i)))
    root.animation_data_clear()
    root.rotation_mode = "XYZ"
    k.act(
        root,
        last,
        loc=lambda i: (lane(y(i)), y(i), ROAD),
        rot=lambda i: (-roll(i), dip(i), along(y(i)) + turn(i)),
    )
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)
    return root


AXIS = np.array((-0.978, 0.208, 0.0))
CLOSE = (
    tuple(BRUSH + 3.4 * AXIS + (0, 0, 0.35)),
    tuple(BRUSH + (0, 0, 0.25)),
)  # the first and the last picture
STATION = ((-5, -34, 7.5), (2.6, 1, 4.6))  # the whole car wash


def station(last):
    z.camera(last, lambda i: STATION[0], lambda i: STATION[1], 38)


def brush_side(last):
    """The side of the sweeper: the brush and the wheel that it cleans are both visible."""
    z.camera(last, lambda i: (7.5, -23, 4.4), lambda i: (4.4, 3, 3.7), 38)


def wlosie(last):
    wash()
    lift = lambda i: 42 * z.bump(i, 9, 10.5, 16, 17.5)
    sweeper(last, lift, look=lambda i: 45 * z.go(i, 12, 13.5))
    t = lambda i: z.go(i, 1, 9)
    z.camera(
        last,
        lambda i: mix(CLOSE[0], STATION[0], t(i)),
        lambda i: mix(CLOSE[1], STATION[1], t(i)),
        38,
    )
    return z.LOOK


def szesc_kol(last):
    wash()
    y = lambda i: z.beats(i, (0, 72.0), (8, 12.0), (20, -8.0), (27, -72.0))
    wheels = [(f"lazik_kolo_{n}", lazik.WHEELS[n % 3][1]) for n in range(6)]
    client(lazik, last, y, 1.0, wheels, side=-1.6)
    lift = lambda i: WORK * z.go(i, 7, 8.5) + 60 * z.go(i, 21, 23) - 84 * z.go(i, 24, 27)  # fmt: skip
    # one short scrub for each axle that comes to the brush
    way = [y(i) for i in range(1, last + 1)]
    here = [next(i for i, q in enumerate(way) if q - axle < BRUSH[1]) for axle in sorted((w[0] for w in lazik.WHEELS), reverse=True)]  # fmt: skip
    scrub = lambda i: sum(20 * np.sin(2 * np.pi * (i - at) / 14) * float(abs(i - at) < 14) for at in here)  # fmt: skip
    sweeper(
        last,
        lift,
        scrub,
        lambda i: (
            45 * (1 - z.go(i, 6, 20)) - 35 * z.go(i, 20, 23) + 75 * z.go(i, 24, 27)
        ),
    )
    brush_side(last)
    return z.LOOK


def touch(y, i, a, b):
    """1 while a wheel of the hero stands at the brush."""
    return z.bump(i, a, a + 0.8, b - 1.2, b)


def pierwszy_raz(last):
    wash()
    y = lambda i: z.beats(
        i,
        (0, 52.0),
        (7, 14.0),
        (10, 8.2),
        (12.5, 7.0),
        (17, -0.5),
        (20, -1.5),
        (24, -7.0),
    )
    roll = lambda i: (
        14 * z.bump(i, 11, 11.6, 14, 15)
        + 19 * z.bump(i, 16, 16.6, 19.5, 20.4)
        - 5 * r.ring_down(i, [(beat(15), 1), (beat(20.4), 1)], 9)
    )
    gaze = lambda i: (
        0,
        -26 * z.bump(i, 11, 12.5, 19.5, 21.5),
        60 * z.bump(i, 4, 6, 10, 11.5),
    )
    hero(last, y, roll, gaze)
    lift = lambda i: WORK * z.go(i, 7, 8.5) + 60 * z.go(i, 20, 21.5)
    sweeper(
        last, lift, lambda i: strokes(i, 10.5, 20), lambda i: 40 * (1 - z.go(i, 7, 17))
    )
    brush_side(last)
    return z.LOOK


BACK = 130.0  # the hero looks over his shoulder at the brush


def koniec(last):
    wash()
    y = lambda i: z.beats(i, (0, -7.0), (3, -7.0), (9, -15.0), (20, -15.0))
    dip = lambda i: 7 * z.bump(i, 8, 8.8, 9, 10.5)
    gaze = lambda i: (
        0,
        0,
        BACK
        * (z.bump(i, 2, 3, 4, 5) + z.bump(i, 10.5, 12, 14, 15) + z.go(i, 16.5, 17.5)),
    )
    hero(last, y, gaze=gaze, dip=dip, turn=lambda i: 18 * z.go(i, 17, 19))
    sweeper(last, lambda i: 74.0, look=lambda i: -30 + 75 * z.go(i, 4, 6))
    t = lambda i: z.go(i, 2, 12)
    z.camera(
        last,
        lambda i: (-6 + 1 * t(i), -40, 6),
        lambda i: (4.6 + 0.6 * t(i), -6, 4.4),
        36,
    )
    return z.LOOK


def wsteczny(last):
    wash()
    y = lambda i: z.beats(i, (1, -15.0), (8, -0.5), (11, -0.5), (17, 7.0), (24, 7.5))
    roll = lambda i: (
        17 * z.bump(i, 11, 11.6, 13.5, 14.6)
        + 19 * z.bump(i, 16, 16.6, 19.5, 20.5)
        - 5 * r.ring_down(i, [(beat(14.6), 1), (beat(20.5), 1)], 9)
    )
    hero(
        last,
        y,
        roll,
        lambda i: (0, -20 * z.bump(i, 11, 12, 19, 21), BACK * (1 - z.go(i, 8, 10))),
    )
    lift = lambda i: 74 - (74 - WORK) * z.go(i, 9, 10.5)
    look = lambda i: -30 + 35 * z.go(i, 2, 8) + 20 * z.go(i, 12, 17)
    sweeper(
        last,
        lift,
        lambda i: strokes(i, 11, 20.5),
        look,
        tilt=lambda i: 20 * z.bump(i, 7, 8, 10, 11.5),
    )
    brush_side(last)
    return z.LOOK


def jeszcze(last):
    wash()
    way = [(0, 7.5), (1, 7.5), (8, -2.0), (10, -2.0), (16, 6.5), (18, 6.5), (21, 0.5), (22, 0.5), (24.6, 5.0), (25.4, 5.0), (27.6, 1.5), (28.2, 1.5), (30, 3.8), (30.5, 3.8), (32, 2.6)]  # fmt: skip
    y = lambda i: z.beats(i, *way)
    roll = lambda i: 17 * (z.bump(i, 1, 2.5, 4, 5) + z.bump(i, 6.5, 8, 9.5, 11) + z.bump(i, 14, 15.5, 17.5, 19) + z.bump(i, 19.8, 20.8, 22, 23) + z.bump(i, 23.6, 24.5, 25.4, 26.2) + z.bump(i, 26.8, 27.5, 28.3, 29) + z.bump(i, 29.3, 30, 33, 34))  # fmt: skip
    happy = lambda i: roll(i) / 17
    hero(last, y, roll, lambda i: (0, -28 * happy(i), 20 * happy(i)))
    sweeper(last, lambda i: WORK, lambda i: strokes(i, 0.5, 33), lambda i: 5 * (y(i) - 1), tilt=lambda i: 16 * z.go(i, 17, 18.5))  # fmt: skip
    brush_side(last)
    return z.LOOK


END = 21.5  # y of the giant when it stops: its drum is right behind the brush


def giant(last, y):
    wheels = [(f"walcownik_kolo_{n}", (0.95, 1.15)[n % 2]) for n in range(4)]
    root = client(
        walcownik,
        last,
        y,
        3.0,
        [*wheels, ("walcownik_walec", walcownik.DRUM[1])],
        backwards=True,
        side=0.6,
        # it comes up from behind a rise: the road is lost in the mist so far away
        low=lambda y: 24 * float(np.clip((y - 75) / 65, 0, 1)) ** 1.5,
    )
    return root


def nastepny_klient(last):
    wash()
    hero(last, lambda i: z.beats(i, (0, 2.6), (1, 2.6), (9, -72.0), (24, -72.0)))
    giant(last, lambda i: z.beats(i, (8, 140.0), (20, END), (24, END)))
    lift = lambda i: WORK + 50 * z.bump(i, 0.5, 2, 13, 15) - WORK * z.go(i, 19, 20)
    sweeper(last, lift, look=lambda i: -45 * z.bump(i, 2, 4, 9, 11) + 45 * z.go(i, 9, 12), nod=lambda i: -12 * z.go(i, 20, 21))  # fmt: skip
    t = lambda i: z.go(i, 8, 19)
    z.camera(
        last,
        lambda i: (-3 + 3 * t(i), -34 + 9 * t(i), 4 - 1.0 * t(i)),
        lambda i: (2.4, 3, 4.2 + 1.0 * t(i)),
        33,
    )
    return z.LOOK


def duzo_roboty(last):
    wash()
    giant(last, lambda i: END)
    look = lambda i: 45 + 25 * z.bump(i, 0.5, 2, 3, 4.5) - 30 * z.bump(i, 3, 4.5, 6, 7)
    lift = lambda i: 20 * z.bump(i, 6.5, 7.5, 10.5, 11.5)
    sweep = lambda i: (
        45 * z.bump(i, 7, 8, 8.4, 10.2) - 35 * z.bump(i, 8.6, 10, 10.3, 11.5)
    )
    nod = lambda i: -12 * (1 - z.go(i, 10.5, 12)) + 22 * z.go(i, 11, 12.5)
    sweeper(last, lift, sweep, look, nod)
    t = lambda i: z.go(i, 11.5, 19.5)
    z.camera(
        last,
        lambda i: mix((0, -25, 3.0), CLOSE[0], t(i)),
        lambda i: mix((2.4, 3, 5.2), CLOSE[1], t(i)),
        38,
    )
    return z.LOOK
