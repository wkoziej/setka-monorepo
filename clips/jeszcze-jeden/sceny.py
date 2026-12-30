# ABOUTME: The shots of the film "Jeszcze jeden się zmieści": two long cars, one short gap and a hero who parks across.
# ABOUTME: The parking place lies across the road, the camera looks to +y. Each function builds one shot.
import numpy as np

import scena as z  # opens the way to the library
import forma as f
import kadz
import kit as k
import krazownik
import limuzyna
import muszla
import orzech
import ruch as r
import swiat_grzbiet

beat = z.beat
ROW = -26.0  # y of the parked cars
POT = np.array((2.5, -9.0, 0.0))  # the pot that guards the parking place
EYE = POT + (0.68, -2.1, 8.85)
SHELL = (-9.0, -42.0)
# the cars: (x, y, heading); along the row their tails look at the gap, across the row their fronts look at the camera
LIMO, CRUISER = (-10.3, ROW, 180.0), (10.1, ROW, 0.0)
LIMO_ACROSS, CRUISER_ACROSS = (-9.0, ROW, 270.0), (14.4, ROW, -90.0)
HERO, NUT = (-1.2, ROW - 0.6, -90.0), (6.4, ROW - 0.4, -90.0)
WHEELS = {limuzyna: (1.02, 1.02), krazownik: (0.88, 0.88), orzech: (0.78, 0.78)}
CLOSE = (tuple(EYE + (0.1, -2.3, 0.05)), tuple(EYE))  # the first and the last picture
GUARD = ((3.0, -23.0, 9.4), tuple(EYE + (0, 0, -0.6)))  # the pot alone
WIDE = ((1.0, -68.0, 13.5), (0.6, -25.0, 5.2))


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def height(x, y):
    """The ground below a car: the road is flat, the sand beside it is lower or higher."""
    spots = [(x + a, y + b) for a in (-2.5, 0, 2.5) for b in (-2.5, 0, 2.5)]
    return float(np.mean([0.0 if abs(p - swiat_grzbiet.road(q)[0]) < swiat_grzbiet.HALF else swiat_grzbiet.ground(np.float64(p), q) for p, q in spots]))  # fmt: skip


def drive(root, name, last, way, wheels=None, shake=lambda i: 0.0):
    """Something on wheels. way(frame) = (x, y, heading). shake(frame): degrees of nodding."""
    trip = [0.0]
    for i in range(2, last + 1):
        (x0, y0, _), (x1, y1, turn) = way(i - 1), way(i)
        a = np.radians(turn)
        trip.append(trip[-1] + (x1 - x0) * np.cos(a) + (y1 - y0) * np.sin(a))
    k.act(root, last, loc=lambda i: (*way(i)[:2], height(*way(i)[:2])), rot=lambda i: (0, shake(i), way(i)[2]))  # fmt: skip
    at = lambda i: trip[min(max(int(i), 1), last) - 1]
    for n, radius in enumerate(wheels or ()):
        z.move_part(f"{name}_kolo_{n}", last, rot=lambda i, q=radius: (0, np.degrees(at(i) / q), 0))  # fmt: skip


def car(module, last, way, shake=lambda i: 0.0):
    root = module.figure()
    front, rear = WHEELS[module]
    drive(root, module.__name__, last, way, (front, rear, front, rear), shake)
    return root


def hero(last, way, gaze=None, shake=lambda i: 0.0):
    root = z.driver(last, lambda i: way(i)[:2], lambda i: way(i)[2])
    root.animation_data_clear()
    drive(root, "hero", last, way, None, shake)
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)
    return root


def smooth(way, wide=8):
    """Rounds the corners of a way."""
    return lambda i: tuple(np.mean([way(max(i + q, 1)) for q in range(-wide, wide + 1, 2)], axis=0))  # fmt: skip


def route(*keys):
    """keys: (beat, x, y, heading)"""
    stops = [(b, tuple(where)) for b, *where in keys]
    return smooth(lambda i: z.beats(i, *stops))


def place(last, horns=lambda i: 1.0, watch=lambda i: 0.0, nod=lambda i: 0.0):
    """The ridge with the marks of the parking place, the shell and the pot. watch, nod: degrees of its eye and turret."""
    swiat_grzbiet.figure()
    swiat_grzbiet.mood()
    k.lamp("fill", (-10, -70, 34), (0, -24, 2), 45000, "#FFE8CC", 16)
    chalk = k.paint("chalk", ["#B8AC98", "#E4DAC4", "#F8F0DE"], rough=0.9)
    back, x, y = ROW + 7.6, *SHELL
    marks = [
        f.pebbles(260, (-18.6, 18.6, back - 0.35, back + 0.35), (0.14, 0.34), 1),
        f.pebbles(90, (-18.9, -18.2, ROW - 5, back), (0.14, 0.34), 2),
        f.pebbles(90, (18.2, 18.9, ROW - 5, back), (0.14, 0.34), 3),
        f.pebbles(30, (x - 2.0, x - 1.7, y - 1.8, y + 2.4), (0.16, 0.3), 4),
        f.pebbles(30, (x + 1.7, x + 2.0, y - 1.8, y + 2.4), (0.16, 0.3), 5),
        f.pebbles(26, (x - 2.0, x + 2.0, y + 2.4, y + 2.7), (0.16, 0.3), 6),
    ]
    for form in marks:
        v = form.verts
        near = np.abs(v[:, 0] - swiat_grzbiet.road(v[:, 1])[0]) < swiat_grzbiet.HALF
        v[:, 2] += np.where(near, 0.1, swiat_grzbiet.ground(v[:, 0], v[:, 1]))
    k.add("marks", f.gather(marks), chalk)
    z.put(kadz, tuple(POT), 1.0)
    z.move_part("kadz_oko", last, rot=lambda i: (0, 0, watch(i)))
    z.move_part("kadz_wieza", last, rot=lambda i: (0, 0, nod(i)))
    z.put(muszla, (x, y, height(x, y) - 0.2), 2.2, -76)
    for name, side in (("l", 1), ("r", -1)):
        inside = np.array(
            (0.35, 0.12 * side, 0.75)
        )  # a hidden horn is a small point in the shell
        o = k.obj(f"muszla_rog_{name}")
        k.act(o, last, loc=lambda i, q=inside: tuple(q * (1 - horns(i))), size=lambda i: max(horns(i), 0.001))  # fmt: skip


def still(where):
    return lambda i: where


def hop(root, last, at, high=0.5):
    """A short jump of joy at each beat of the list."""
    rest = k.empty(f"{root.name}_hop")
    rest.location = (0, 0, 0)
    root.parent = rest
    k.act(rest, last, loc=lambda i: (0, 0, high * sum(np.sin(np.pi * np.clip((i - beat(b)) / 12, 0, 1)) for b in at)))  # fmt: skip


TRY = [(8.6, ROW - 9.5, -4.0), (3.0, ROW - 4.0, -34.0), (-0.1, ROW - 3.3, -20.0)]


def oko(last):
    place(last, watch=lambda i: -24 * z.bump(i, 1, 2, 3, 4) + 20 * z.go(i, 3, 4.5))
    car(limuzyna, last, still(LIMO))
    car(krazownik, last, still(CRUISER))
    hero(last, route((0, -34, ROW - 10, 0.0), (8, -34, ROW - 10, 0.0), (16, -8, ROW - 9.5, 0.0), (20, -5, ROW - 9.5, 0.0)), lambda i: (0, 0, 55 * z.bump(i, 15, 16.5, 40, 41)))  # fmt: skip
    t = lambda i: z.go(i, 2, 14)
    z.camera(last, lambda i: mix(CLOSE[0], WIDE[0], t(i)), lambda i: mix(CLOSE[1], WIDE[1], t(i)), 36)  # fmt: skip
    return z.LOOK


def przymiarka(last):
    place(last, watch=lambda i: 14 * z.go(i, 0, 6))
    push = lambda i: z.bump(i, 18.8, 19.2, 19.4, 21)
    car(limuzyna, last, lambda i: (LIMO[0] - 0.6 * push(i), ROW, 180.0), lambda i: 5 * push(i) * r.wave(i, 6))  # fmt: skip
    car(krazownik, last, still(CRUISER))
    way = route((0, -5, ROW - 9.5, 0.0), (1, -5, ROW - 9.5, 0.0), (7, *TRY[0]), (9, *TRY[0]), (14, *TRY[1]), (19, *TRY[2]), (24, *TRY[2]))  # fmt: skip
    look = lambda i: 60 * z.bump(i, 0, 0.6, 2, 3) + 150 * z.bump(i, 8, 9, 19, 20.5) - 60 * z.bump(i, 21, 22, 25, 26)  # fmt: skip
    hero(last, way, lambda i: (0, 8 * z.bump(i, 8, 9, 19, 20), look(i)))
    z.camera(last, still((0.5, -64, 13.5)), still((0.5, ROW - 1, 4.4)), 37)
    return z.LOOK


BESIDE = (-0.6, ROW - 5.7, 0.0)  # along the gap; both ends of the hero are outside it


def centymetr(last):
    ahead, back = (2.4, ROW - 5.4, -14.0), (-0.1, ROW - 3.4, -19.0)
    place(last, watch=lambda i: 10 + 9 * z.bump(i, 3, 4, 5, 6) - 9 * z.bump(i, 9, 10, 11, 12), nod=lambda i: 14 * z.bump(i, 22.2, 22.7, 22.8, 23.3) - 14 * z.bump(i, 22.9, 23.4, 23.5, 24))  # fmt: skip
    hit = lambda i: z.bump(i, 7.3, 7.6, 7.8, 9) + z.bump(i, 15.3, 15.6, 15.8, 17)
    car(limuzyna, last, lambda i: (LIMO[0] - 0.65 * hit(i), ROW, 180.0), lambda i: 5 * hit(i) * r.wave(i, 6))  # fmt: skip
    tap = lambda i: z.bump(i, 11.4, 11.7, 11.9, 13)
    car(krazownik, last, lambda i: (CRUISER[0] + 0.65 * tap(i), ROW, 0.0), lambda i: 5 * tap(i) * r.wave(i, 6))  # fmt: skip
    way = route((0, *TRY[2]), (1, *TRY[2]), (4, *ahead), (7.5, *back), (11.5, -0.5, ROW - 4.6, 20.0), (15.5, -0.1, ROW - 3.4, -19.0), (16.3, -0.1, ROW - 3.4, -19.0), (19, *BESIDE), (24, *BESIDE))  # fmt: skip
    hero(last, way, lambda i: (0, 8, 150 * z.bump(i, 4, 4.8, 6.8, 7.8) + 150 * z.bump(i, 12, 12.8, 15, 16) + 150 * z.bump(i, 18.6, 19.4, 20.6, 21.4) - 25 * z.bump(i, 21.2, 22, 25, 26)))  # fmt: skip
    # a cut to the pot, which shakes its head
    pick = lambda n: lambda i: GUARD[n] if i > beat(22) else ((0.5, -54, 25), (0.5, ROW - 1, 2.6))[n]  # fmt: skip
    z.camera(last, pick(0), pick(1), 46)
    return z.LOOK


OUT = [(0, *BESIDE[:2], 360.0), (4, 5.0, ROW - 9.0, 280.0), (7, 2.0, ROW - 11.5, 190.0), (9, -0.5, ROW - 11.7, 180.0), (14, -0.5, ROW - 11.7, 180.0), (17, -3.0, ROW - 13.6, 270.0), (20, -3.0, ROW - 13.6, 270.0)]  # fmt: skip


def malutka(last):
    place(last, horns=lambda i: z.go(i, 11, 11.8) * (1 - 0.8 * z.bump(i, 15, 15.4, 15.8, 16.4)), watch=lambda i: 12.0)  # fmt: skip
    car(limuzyna, last, still(LIMO))
    car(krazownik, last, still(CRUISER))
    way = route(*OUT)
    hero(last, way, lambda i: (0, 26 * z.bump(i, 9, 10, 14, 15), 20 * z.bump(i, 9, 10, 14, 15)))  # fmt: skip
    x, y = SHELL
    z.camera(last, lambda i: (x - 0.6 + 0.6 * z.go(i, 0, 20), y - 9.5, 5.0), lambda i: (x + 3.0, y + 4, 2.7), 28)  # fmt: skip
    return z.LOOK


def w_poprzek(last):
    place(last, watch=lambda i: -6 + 16 * z.go(i, 4, 12))
    car(limuzyna, last, still(LIMO))
    car(krazownik, last, still(CRUISER))
    x, y, turn = HERO
    way = route((0, -3.0, ROW - 13.6, turn), (3, -3.0, ROW - 13.6, turn), (8, x + 0.6, ROW - 8.5, turn - 14), (10, x + 0.6, ROW - 8.5, turn - 14), (15, x, y, turn), (24, x, y, turn))  # fmt: skip
    root = hero(last, way, lambda i: (0, 8 * z.bump(i, 2, 3, 14, 15), 150 * z.bump(i, 2, 3, 14.5, 16) + 45 * z.bump(i, 19.5, 20.2, 21, 21.7) - 45 * z.bump(i, 21, 21.7, 22.6, 23.4)))  # fmt: skip
    hop(root, last, (17, 18), 0.7)
    z.camera(last, still((0.5, -64, 13.5)), still((0.5, ROW - 1, 4.4)), 37)
    return z.LOOK


def sasiedzi(last):
    place(last, watch=lambda i: -16 * z.bump(i, 1, 2, 12, 14) + 20 * z.go(i, 13, 15))
    limo = route((0, *LIMO), (1, *LIMO), (5, -16.0, ROW - 5.0, 235.0), (7.5, -16.0, ROW - 11.0, 270.0), (8.5, -16.0, ROW - 11.0, 270.0), (11, -12.0, ROW - 5.0, 238.0), (13.5, *LIMO_ACROSS), (28, *LIMO_ACROSS))  # fmt: skip
    car(limuzyna, last, limo)
    big = route((0, *CRUISER), (11, *CRUISER), (15.5, 16.4, ROW - 5.0, -55.0), (18.5, 17.4, ROW - 12.0, -90.0), (19.5, 17.4, ROW - 12.0, -90.0), (22.5, 16.0, ROW - 5.0, -70.0), (25, *CRUISER_ACROSS), (28, *CRUISER_ACROSS))  # fmt: skip
    car(krazownik, last, big)
    hero(last, still(HERO), lambda i: (0, 6, 55 * z.bump(i, 2, 3, 12.5, 13.5) * -1 + 55 * z.bump(i, 13, 14, 25.5, 27)))  # fmt: skip
    z.camera(last, still((1.0, -70, 15)), still((1.0, ROW - 2, 3.4)), 28)
    return z.LOOK


CROOKED = (NUT[0], NUT[1] - 2.0, -60.0)


def wolne(last):
    place(last, watch=lambda i: -18 + 34 * z.go(i, 3, 14))
    car(limuzyna, last, still(LIMO_ACROSS))
    car(krazownik, last, still(CRUISER_ACROSS))
    low = ROW - 11.6
    way = route((0, -36.0, low, 0.0), (1, -34.0, low, 0.0), (9, -3.0, low, 0.0), (13, 8.4, low - 2.5, -60.0), (15, 9.4, low - 4.5, -76.0), (16.5, 9.4, low - 4.5, -76.0), (24, *CROOKED), (28, *CROOKED))  # fmt: skip
    car(orzech, last, way)
    sway = [(beat(14.6), 1.0), (beat(23.8), 2.5)]
    z.move_part("orzech_kula", last, rot=lambda i: (2.0 * r.wave(i, 1), 10 * r.ring_down(i, sway, 14, 0.4), 0))  # fmt: skip
    root = hero(last, still(HERO), lambda i: (0, 0, -60 + 125 * z.go(i, 3, 15)))
    hop(root, last, (25.5,), 0.8)
    z.camera(last, still((1.8, -70, 15)), still((1.8, ROW - 2, 4.0)), 35)
    return z.LOOK


def rowniutko(last):
    place(last, watch=lambda i: 13 * z.bump(i, 0, 1, 4, 6) - 20 * z.bump(i, 9.5, 11, 13, 14.5), nod=lambda i: 18 * z.bump(i, 0.4, 0.9, 1, 1.5) + 18 * z.bump(i, 1.5, 2, 4, 6))  # fmt: skip
    car(limuzyna, last, still(LIMO_ACROSS))
    car(krazownik, last, still(CRUISER_ACROSS))
    car(orzech, last, route((0, *CROOKED), (4, *CROOKED), (6, CROOKED[0] + 0.2, CROOKED[1] - 1.6, -72.0), (8.5, *NUT), (24, *NUT)))  # fmt: skip
    z.move_part("orzech_kula", last, rot=lambda i: (0, 8 * r.ring_down(i, [(beat(8), 1.0)], 14, 0.4), 0))  # fmt: skip
    hero(last, still(HERO), lambda i: (0, 0, 60 * z.bump(i, 3, 4, 8, 9.5)))
    t = lambda i: z.go(i, 11, 23.5)
    # first the angry pot, then a cut to the row
    z.camera(last, lambda i: GUARD[0] if i <= beat(3) else mix((2.4, -66, 13), CLOSE[0], t(i)), lambda i: GUARD[1] if i <= beat(3) else mix((2.4, ROW, 4.2), CLOSE[1], t(i)), 36)  # fmt: skip
    return z.LOOK
