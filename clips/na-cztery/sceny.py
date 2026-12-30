# ABOUTME: The shots of the film "Na cztery": an orchestra that has no one for the fourth beat.
# ABOUTME: From left to right stand the beats 1, 2, 3 and an empty circle. Each function builds one shot.
import numpy as np

import scena as z  # opens the way to the library
import basetla
import brama
import forma as f
import gitary
import kit as k
import lutnie
import nosiciel
import rozklad
import ruch as r
import swiat_namiot
import swiat_rownina

beat, BEAT, BAR = z.beat, rozklad.BEAT, rozklad.BAR
ROW = 7.0  # y of the orchestra
SPOT = np.array((11.0, ROW - 1.5))  # the empty place
ONE, TWO, THREE, CHIEF = -20.0, -10.5, 0.0, 21.0  # x of the groups and of the conductor


def hit(i, n, fade=13.0):
    """A stroke on the beat n of each bar: fast there, slowly back."""
    t = (i - 1 - n * BEAT) % BAR
    return (1 - np.exp(-t / 3.5)) * np.exp(-t / fade) * 1.75


def hop(i, n, high=2.6):
    """A jump that lands 13 frames after the beat n of each bar."""
    t = ((i - 1 - n * BEAT) % BAR) / 13
    return high * 4 * t * (1 - t) if t < 1 else 0.0


def side(i, n):
    """+1 and -1 by turns, bar after bar, for the stroke on the beat n."""
    return 1 if ((i - 1 - n * BEAT) // BAR) % 2 else -1


def tent():
    swiat_namiot.figure()
    swiat_namiot.mood(light=0.3)
    k.lamp("stage", (0, -34, 26), (0, 8, 4), 24000, "#FFD8A8", 8)
    k.lamp("violet", (40, -10, 24), (4, 14, 6), 30000, "#8A68D8", 12)


def circle(spot=SPOT):
    ivory = k.paint("circle", ["#C8B488", "#EADBB0", "#FFF4D4"], rough=0.6)
    ring = [(spot[0] + 5.2 * np.cos(a), spot[1] + 3.6 * np.sin(a), 0.06, 0.22) for a in np.linspace(0, 2 * np.pi, 60)]  # fmt: skip
    k.add("circle", f.tube(ring), ivory)


def call(last, power=lambda i: 1.0):
    """A light falls on the empty circle on each fourth beat: here someone is missing."""
    light = k.lamp("call", (*SPOT, 24), (*SPOT, 0), 1, "#FFF0C0", 3)
    light.data.spread = 0.36
    k.move(
        light.data, "energy", lambda i: 1 + 13000 * hit(i, 3, 9) * power(i), None, last
    )


def pose(i):
    """On each fourth beat all look at the empty circle for a moment: 1 = they lean to it."""
    t = (i - 1 - 3 * BEAT + 4) % BAR
    return r.ease(t, 0, 6) * (1 - r.ease(t, 16, 25))


def band(last, power=lambda i: 1.0, shift=lambda i: 0.0, y=ROW, spread=1.0, high=1.0, deep=1.0, bow=lambda i: 0.0, lean=lambda i: 0.0):  # fmt: skip
    """The three groups. power(frame): how much they move, shift(frame): the whole row to the side.

    high, deep: size of the jumps and of the bows. bow and lean(frame): degrees of all together, to the front and to +x."""
    a = z.put(lutnie, (ONE * spread, y, 0.6), 1.35)
    b = z.put(gitary, (TWO * spread, y, 0), 1.35)
    c = z.put(basetla, (THREE * spread, y + 1, 0), 1.2)
    for n in range(3):
        z.move_part(f"lutnie_{n}", last, rot=lambda i: (0, 17 * deep * side(i, 0) * hit(i, 0) * power(i), 0))  # fmt: skip
    groups = (
        (a, 0, 0, (ONE * spread, y, 0.6)),
        (b, 1, 17, (TWO * spread, y, 0)),
        (c, 2, 19, (THREE * spread, y + 1, 0)),
    )
    for root, n, angle, (x0, y0, z0) in groups:
        root.rotation_mode = "ZYX"
        k.act(
            root,
            last,
            loc=lambda i, n=n, x0=x0, y0=y0, z0=z0: (x0 + shift(i), y0, z0 + high * hop(i, n) * power(i)),
            rot=lambda i, n=n, q=angle: (q * deep * hit(i, n) * power(i) + bow(i), lean(i), 0),
        )  # fmt: skip
    return a, b, c


def chief(last, lean, x=CHIEF, y=ROW + 1, nod=None, arm=lambda i: 0.0, other=lambda i: 0.0, turn=lambda i: 0.0):  # fmt: skip
    """The conductor. lean(frame): degrees to the empty place. arm(frame): degrees of the hand that shows it.

    other(frame): degrees of the second hand. turn(frame): his body turns to the circle."""
    root = z.put(nosiciel, (x, y, 0), 1.25, 12)
    root.rotation_mode = "ZYX"
    k.act(root, last, rot=lambda i: (nod(i) if nod else 0, -lean(i), 12))
    z.move_part(
        "nosiciel_jezdziec", last, rot=lambda i: (0, 0, -2.5 * lean(i) - turn(i))
    )
    z.move_part("nosiciel_reka_l", last, rot=lambda i: (0, arm(i), 0))
    z.move_part("nosiciel_reka_p", last, rot=lambda i: (0, -2 * lean(i) - other(i), 0))
    return root


def hero(last, x, y=None, tilt=lambda i: 0.0, heading=lambda i: 0.0):
    """The hero. tilt(frame): he bows to his front; he turns on his front wheel, so the ground stays free."""
    side_y = y or (lambda i: SPOT[1])
    root = z.driver(last, lambda i: (x(i), side_y(i)), heading)
    pivot = 2.4

    def place(i):
        a = np.radians(tilt(i))
        back = pivot * (1 - np.cos(a))
        return x(i) + back, side_y(i), pivot * abs(np.sin(a))

    root.animation_data_clear()
    root.rotation_mode = "XYZ"
    k.act(root, last, loc=place, rot=lambda i: (0, tilt(i), heading(i)))
    return root


def dusk():
    far = swiat_rownina.figure()
    swiat_rownina.mood()
    k.lamp("violet", (50, -30, 30), (0, 10, 5), 30000, "#A080D8", 12)
    k.lamp("honey", (-30, -40, 26), (0, 6, 4), 40000, "#FFC27A", 10)
    return far


GATE = (-30.0, 4.0, 0.0)
CLOSE = ((-30.0, -8.5, 6.2), (-30.0, 4.0, 5.6))  # the first and the last picture


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def gate(last):
    z.put(brama, GATE, 1.0, 0)
    z.move_part("brama_beben", last, rot=lambda i: (0, 0, 8 * side(i, 0) * hit(i, 0)))


def koncert(last):
    dusk()
    gate(last)
    circle()
    band(last)
    chief(last, lambda i: 13 * hit(i, 3))
    hero(
        last, lambda i: z.beats(i, (7, -47.0), (17, -14.0), (20, -14.0)), lambda i: -8.0
    )
    k.act(k.obj("gaze"), last, rot=lambda i: (0, 0, 55 * z.go(i, 16.5, 18.5)))
    t = lambda i: r.ease(i, 12, beat(13))
    z.camera(
        last,
        lambda i: mix(CLOSE[0], (-3, -47, 9), t(i)),
        lambda i: mix(CLOSE[1], (-3, 4, 6), t(i)),
        32,
    )
    return z.LOOK


def raz_dwa_trzy(last):
    tent()
    circle()
    call(last)
    band(last, lambda i: 0.9 + 0.4 * z.go(i, 4, 16), lean=lambda i: 10 * pose(i))
    chief(last, lambda i: 0.0, arm=lambda i: 80 * hit(i, 3, 22), turn=lambda i: 35 * pose(i))  # fmt: skip
    z.camera(last, lambda i: (1.5, -43, 8), lambda i: (1.5, 6, 5.8), 32)
    return z.LOOK


def miejsce(last):
    tent()
    circle()
    call(last, lambda i: 1 - z.go(i, 14, 16))
    band(last, lambda i: 0.8 * (1 - z.go(i, 3, 5)))
    chief(
        last,
        lambda i: 5 * z.bump(i, 5, 6, 16, 18),
        arm=lambda i: z.beats(
            i,
            (4.5, 0.0),
            (6, 85.0),
            (7, 85.0),
            (8.6, 15.0),
            (9.3, 40.0),
            (10, 15.0),
            (12, 15.0),
            (13.5, 0.0),
        ),
        turn=lambda i: 40 * z.bump(i, 7, 8.6, 12, 14),
    )
    x = lambda i: z.beats(
        i, (1, -28.0), (5, -9.0), (10, -9.0), (16, SPOT[0]), (20, SPOT[0])
    )
    y = lambda i: -9 + (SPOT[1] + 9) * r.ease(x(i), -5, SPOT[0] - 1)
    slope = lambda i: (
        np.degrees(np.arctan2(SPOT[1] + 9, 15)) * z.bump(i, 10.5, 12, 13.5, 16)
    )
    hero(last, x, y, heading=slope)
    k.act(k.obj("gaze"), last, rot=lambda i: (0, 0, 45 * z.bump(i, 5.5, 6.5, 10, 12)))
    # the camera comes nearer to see the hand of the conductor
    t = lambda i: z.go(i, 3.5, 6.5)
    z.camera(
        last,
        lambda i: (-2 + 6 * t(i), -42 + 8 * t(i), 8 - 1.5 * t(i)),
        lambda i: (-1 + 5 * t(i), 4 + t(i), 5.6 - 0.4 * t(i)),
        32,
    )
    return z.LOOK


def clumsy(i, n, deep):
    """One bow of the heavy vehicle on the beat n: down, then it falls back and jumps."""
    down = r.ease(i, beat(n) - 4, beat(n) + 9) * (
        1 - r.ease(i, beat(n) + 12, beat(n) + 15)
    )
    t = i - beat(n) - 15
    back = -0.5 * np.exp(-t / 7) * abs(np.sin(t / 3.2)) if t > 0 else 0.0
    return deep * (down + back)


def proba(last):
    tent()
    circle()
    band(last, high=0.4, deep=1.55)
    chief(last, lambda i: 0.0, nod=lambda i: 6 * hit(i, 3))
    tries = [(3, 5), (7, 8), (11, 11), (15, 14), (19, 17), (23, 20)]
    hero(
        last,
        lambda i: SPOT[0] + 0.0,
        tilt=lambda i: sum(clumsy(i, n, q) for n, q in tries),
    )
    k.act(k.obj("gaze"), last, rot=lambda i: (0, sum(1.1 * clumsy(i - 4, n, q) for n, q in tries[3:]), 0))  # fmt: skip
    t = lambda i: z.go(i, 2, 18)
    z.camera(
        last,
        lambda i: (4 + 4 * t(i), -34 + 8 * t(i), 6.5),
        lambda i: (4 + 4 * t(i), 5, 5.2),
        32,
    )
    return z.LOOK


def za_ciezki(last):
    tent()
    circle()
    band(last, lambda i: 1 - z.go(i, 4, 5))
    # one bow too many: he tips over his nose, turns round and rolls out of the circle
    tilt = lambda i: clumsy(i, 3, 24)
    turn = lambda i: z.beats(
        i, (4, 0.0), (8, -200.0), (9, -180.0), (14.5, -180.0), (19.5, -360.0)
    )
    x = lambda i: SPOT[0] + z.beats(i, (4, 0.0), (8, 1.5), (11, 1.5), (19, -7.0))
    y = lambda i: SPOT[1] + z.beats(i, (4, 0.0), (8, -7.5), (12, -7.5), (19, -3.0))
    hero(last, x, y, tilt, turn)
    k.act(k.obj("gaze"), last, rot=lambda i: (0, 26 * z.go(i, 9, 11), 0))
    hands = lambda i: 65 * z.go(i, 4, 5.5) - 90 * z.go(i, 9.6, 10.4)
    chief(
        last, lambda i: 0.0, nod=lambda i: 15 * z.go(i, 9, 11), arm=hands, other=hands
    )
    t = lambda i: z.go(i, 4, 16)
    z.camera(
        last,
        lambda i: (8 - 2 * t(i), -28 - 7 * t(i), 6.5),
        lambda i: (8 - 4 * t(i), 3, 5.0),
        32,
    )
    return z.LOOK


def dash(i, first=0):
    """From -1 to 1 or back on the fourth beat of each bar, from the bar `first`."""
    bar = (i - 1) // BAR
    t = (i - 1) % BAR
    way = -1 if bar % 2 else 1
    q = r.ease(t, 2.35 * BEAT, 3.75 * BEAT) if bar >= first else 0.0
    return way * (2 * q - 1)


def cztery(last):
    tent()
    circle()
    call(last, lambda i: 1 - z.go(i, 10, 11))
    # in the last bar the row goes after him for the first time
    band(last, shift=lambda i: 1.8 * z.go(i, 31, 32))
    chief(last, lambda i: 0.0, nod=lambda i: 15 * (1 - z.go(i, 1, 2.5)) + 8 * hit(i, 3) * z.go(i, 11, 11.4), arm=lambda i: 80 * hit(i, 3, 22) * (1 - z.go(i, 10, 11)))  # fmt: skip
    # he hears two bars without a fourth beat, then he goes through the circle right on it
    size = lambda i: 7.0 + 2.5 * z.go(i, 12, 30)
    x = lambda i: (
        SPOT[0]
        + size(i) * (dash(i) if i > 2 * BAR else -1.0)
        - 1.6 * z.bump(i, 9, 10, 10.3, 11.4)
    )
    y = lambda i: SPOT[1] - 3.0
    hero(last, x, y, heading=lambda i: 0.0)
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: (
            0,
            26 * (1 - z.go(i, 2.6, 3.4)) - 24 * z.bump(i, 7.2, 7.7, 8.5, 9.3),
            50 * z.bump(i, 3, 3.8, 6.4, 7.4),
        ),
    )
    t = lambda i: z.go(i, 6, 14)
    z.camera(last, lambda i: (9 - 6 * t(i), -30 - 9 * t(i), 7 + t(i)), lambda i: (9 - 6 * t(i), 5, 5.2 + 0.4 * t(i)), 32)  # fmt: skip
    return z.LOOK


def orkiestra(last):
    dusk()
    # he plays alone, then the others do the same, more and more
    size = lambda i: z.beats(
        i, (4, 0.0), (5.5, 2.5), (8, 2.5), (9.5, 5.0), (16, 5.0), (17.5, 6.5)
    )
    shift = lambda i: size(i) * dash(i)
    band(last, shift=shift, spread=0.95)
    root = chief(last, lambda i: 8 * hit(i, 1), x=13)
    k.act(root, last, loc=lambda i: (13 + shift(i), ROW + 1, 0))
    hero(last, lambda i: -2 + 11 * dash(i), lambda i: -5.0, heading=lambda i: 0.0)
    a = lambda i: np.radians(12 + 30 * z.bump(i, 12, 18, 25, 31))
    z.camera(
        last,
        lambda i: (-3, 2 - 42 * np.cos(a(i)), 2 + 42 * np.sin(a(i))),
        lambda i: (-3, 3, 4.6),
        30,
    )
    return z.LOOK


def od_nowa(last):
    dusk()
    gate(last)
    circle()
    # two times all bow to his sign, then they play
    play = lambda i: 1.0 if i > 2 * BAR else 0.0
    band(last, play, bow=lambda i: 22 * hit(i, 0, 16) * (1 - play(i)))
    # the conductor plays the fourth beat now; the hero conducts
    root = chief(last, lambda i: 0.0, x=SPOT[0])
    k.act(root, last, loc=lambda i: (SPOT[0] + 3.5 * dash(i), SPOT[1], 0))
    turn = lambda i: 90 + 42 * side(i + 10, 0) * hit(i + 10, 0, 20)
    hero(
        last,
        lambda i: -3.0,
        lambda i: -8.0,
        tilt=lambda i: 18 * hit(i + 10, 0, 16),
        heading=turn,
    )
    t = lambda i: r.ease(i, beat(12), last)
    z.camera(
        last,
        lambda i: mix((-3, -47, 9), CLOSE[0], t(i)),
        lambda i: mix((-3, 4, 6), CLOSE[1], t(i)),
        32,
    )
    return z.LOOK
