# ABOUTME: The shots of the film "Pan pierwszy": two polite drivers who always give way to the same side.
# ABOUTME: The road runs along y. The hero drives away from the camera, the Muchomor drives to the camera.
import numpy as np

import scena as z  # opens the way to the library
import forma as f
import kit as k
import krag
import kubel
import miotlarz
import muchomor
import nosiciel
import plyta
import swiat_aleja

beat = z.beat
FRONT = np.radians(-121)  # the side of the dome where the box with the eye is
FACE = np.array((np.cos(FRONT), np.sin(FRONT)))
MEET = 6.0  # y of the Muchomor when the two stand face to face
HERO = -9.0  # y of the hero there
PARK = (-13.0, -8.5)
SIGN = 75.0  # y of the ring at the end of the avenue


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def street():
    """The avenue with the narrow passage and the two witnesses."""
    swiat_aleja.figure()
    swiat_aleja.mood()
    z.put(plyta, (-13.5, 27, 0), 0.85, 0)
    z.put(kubel, (13.5, 26, 0), 0.8, 0)
    z.put(krag, (0, SIGN, 0), 1.0, 0)
    z.put(miotlarz, (14, 3, 0), 1.15, -35)
    z.put(nosiciel, (-14, 3, 0), 1.15, 35)
    k.lamp("milk", (-6, -40, 24), (0, 0, 3), 26000, "#FFF0D0", 10)


def car(last, place, turn=lambda i: 0.0, box=lambda i: 0.0, bow=lambda i: 0.0, tilt=lambda i: 0.0, look=lambda i: 0.0, tag="_a"):  # fmt: skip
    """The Muchomor. turn(frame): degrees from the way to the camera. box(frame): 1 = the box is out.
    bow and tilt(frame): degrees of the dome to its front and to its side. look(frame): turn of the dome."""
    root = z.rename(z.put(muchomor, (0, 0, 0), 1.0, 0), tag)
    k.act(root, last, loc=lambda i: (*place(i), 0), rot=lambda i: (0, 0, 90 + turn(i)))
    trip = [0.0]
    for i in range(2, last + 1):
        a = np.radians(270 + turn(i))
        step = np.array(place(i)) - np.array(place(i - 1))
        trip.append(trip[-1] + float(step @ (np.cos(a), np.sin(a))))
    roll = lambda i: np.degrees(trip[min(max(int(i), 1), last) - 1] / muchomor.WHEEL)
    for n in range(4):
        z.move_part(f"muchomor_kolo_{n}{tag}", last, rot=lambda i: (0, -roll(i), 0))
    z.move_part(f"muchomor_kopula{tag}", last, rot=lambda i: (-FACE[1] * bow(i) + FACE[0] * tilt(i), FACE[0] * bow(i) + FACE[1] * tilt(i), look(i) + 15 * box(i) - 59))  # fmt: skip
    # a rail holds the box when it is out
    box_part = k.obj(f"muchomor_skrzynka{tag}")
    form = next(o for o in box_part.children if o.type == "MESH")
    middle = np.mean([v.co for v in form.data.vertices], axis=0)
    rail = [tuple(middle - (*(q * FACE), 0)) for q in (0.0, 2.2)]
    steel = k.paint("rail", ["#5C2018", "#A8402C", "#D87848"], rough=0.5)
    k.add(f"rail{tag}", f.tube([(*q, 0.24) for q in rail]), steel, box_part)
    z.move_part(
        f"muchomor_skrzynka{tag}", last, loc=lambda i: (*(1.35 * box(i) * FACE), 0)
    )
    return root


def steer(x, i):
    """Degrees that a vehicle turns while it goes to the side."""
    return float(np.clip(150 * (x(i + 1) - x(i - 1)) / 2, -25, 25))


def arc(x, i):
    """Metres that a vehicle rolls forward while it goes to the side."""
    return 1.3 * abs(steer(x, i)) / 25


def duel(last, x, y=lambda i: HERO, y2=lambda i: MEET, late=4, **parts):
    """Both take the same side: x(frame). The Muchomor is a little late."""
    hero(last, lambda i: (x(i), y(i) + arc(x, i)), lambda i: 90 - steer(x, i))
    other = lambda i: x(i - late)
    car(
        last,
        lambda i: (other(i), y2(i) - arc(other, i)),
        lambda i: steer(other, i),
        **{"box": lambda i: 1.0, **parts},
    )


def hero(last, place, heading, gaze=None):
    z.driver(last, place, heading)
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)


WIDE = ((3.5, -46, 11), (0, 20, 7))
CLOSE = ((0, 59, 6), (0, SIGN, 5.4))  # the first and the last picture


NEAR = ((-4.5, -33, 8.5), (-6, 0, 3.6))  # the parked hero and the road


def flight(last, t, near=lambda i: 0.0):
    """The camera between the road (0) and the ring (1). It flies over the vehicles. near(frame): 1 = at the parked hero."""
    up = lambda i: np.array((0, 0, 6 * np.sin(np.pi * t(i))))
    way = lambda n, i: mix(mix(WIDE[n], NEAR[n], near(i)), CLOSE[n], t(i))
    z.camera(
        last, lambda i: tuple(np.array(way(0, i)) + up(i)), lambda i: way(1, i), 32
    )


def arrive(i, a):
    """The way of a Muchomor from behind the Kubel to the meeting: place and turn. It starts at the beat a."""
    way = lambda q: z.beats(
        q, (a, (18.0, 47.0)), (a + 4, (3.0, 36.0)), (a + 11, (0.0, MEET))
    )
    place = np.mean([way(i + q) for q in range(-15, 16, 3)], axis=0)
    turn = z.beats(i, (a, -52.0), (a + 2.5, -48.0), (a + 5.5, 0.0))
    return tuple(place), turn


def aleja(last):
    street()
    x = lambda i: z.beats(i, (1, -5.0), (9, 0.0), (16, 0.0))
    y = lambda i: z.beats(i, (1, -66.0), (12, -20.0), (16, -20.0))
    hero(last, lambda i: (x(i), y(i)), lambda i: 90 - steer(x, i))
    flight(last, lambda i: 1 - z.go(i, 0.5, 6.5))
    return z.LOOK


NOD = 16.0  # the same polite bow of each Muchomor when its box comes out


def naprzeciw(last):
    street()
    y = lambda i: z.beats(i, (8, -20.0), (14, HERO), (20, HERO))
    hero(last, lambda i: (0.0, y(i)), lambda i: 90.0)
    car(last, lambda i: arrive(i, 0)[0], lambda i: arrive(i, 0)[1], lambda i: z.go(i, 16, 17), lambda i: 9 * z.bump(i, 10, 11.2, 11.4, 13) + NOD * z.bump(i, 16.5, 17.2, 17.6, 18.5))  # fmt: skip
    t = lambda i: z.go(i, 3, 15)
    z.camera(
        last,
        lambda i: (-13 + 2 * t(i), -46 + 8 * t(i), 9),
        lambda i: (0.5, 6 - 4 * t(i), 5),
        32,
    )
    return z.LOOK


HIGH = ((0, -40, 27), (0, -1, 1.5))


def above(last, t=lambda i: 0.0, aim=HIGH[1]):
    z.camera(
        last,
        lambda i: mix(HIGH[0], (-2.5, -32, 22), t(i)),
        lambda i: mix(HIGH[1], aim, t(i)),
        42,
    )


def lewo(last):
    street()
    x = lambda i: z.beats(i, (1, 0.0), (6, -3.7), (12, -3.7), (18, 0.0))
    duel(last, x, tilt=lambda i: 12 * z.bump(i, 8, 9, 10.5, 11.5))
    above(last)
    return z.LOOK


def prawo(last):
    street()
    x = lambda i: z.beats(
        i, (1, 0.0), (7, 3.7), (12, 3.7), (15, -1.8), (17, -1.8), (20, 0.0)
    )
    duel(last, x, tilt=lambda i: -9 * z.bump(i, 9, 10, 11, 12))
    z.move_part(
        "miotlarz_czapka",
        last,
        rot=lambda i: (0, 40 * z.bump(i, 16.5, 17.5, 25, 26), 0),
    )
    above(last)
    return z.LOOK


def taniec(last):
    street()
    x = lambda i: z.beats(i, (0, 0.0), (3, -3.2), (4, -3.2), (7, 2.7), (8, 2.7), (10.7, -2.1), (12, -2.1), (13.4, 1.5), (14, 1.5), (15.4, -1.1), (16, -1.1), (17.4, 0.8), (18, 0.8), (19.4, 0.0))  # fmt: skip
    near = lambda i: z.go(i, 19.5, 21.5)
    duel(last, x, lambda i: HERO + 1.6 * near(i), lambda i: MEET - 1.6 * near(i), 3, bow=lambda i: 8 * z.bump(i, 21, 21.5, 22, 23))  # fmt: skip
    z.move_part("nosiciel_jezdziec", last, rot=lambda i: (15 * z.go(i, 23, 24.5), 0, -35 * z.go(i, 23, 24.5)), loc=lambda i: (0.8 * z.go(i, 23, 24.5), 0, 0))  # fmt: skip
    above(last, lambda i: z.go(i, 8, 25), (-3.0, -1, 2.0))
    return z.LOOK


def parked(i):
    """The hero leaves the road: back, a wide curve to the left, and a stop with his side to the road."""
    way = [(0, (0.0, HERO + 1.6)), (4, (0.0, -16.0)), (5, (0.0, -16.0)), (11, (-3.5, -9.5)), (16, (-10.0, -8.5)), (17, (-10.0, -8.5)), (20, PARK), (28, PARK)]  # fmt: skip
    place = np.mean([z.beats(i + q, *way) for q in range(-12, 13, 3)], axis=0)
    return tuple(place), z.beats(i, (5, 90.0), (15, 180.0), (28, 180.0))


def parking(last):
    street()
    hero(
        last,
        lambda i: parked(i)[0],
        lambda i: parked(i)[1],
        lambda i: (0, 0, -130 * z.go(i, 19.5, 21.5)),
    )
    car(
        last,
        lambda i: (0.0, MEET - 1.6),
        box=lambda i: 1.0,
        look=lambda i: -35 * z.go(i, 13, 19),
    )
    t = lambda i: z.go(i, 3, 20)
    z.camera(
        last,
        lambda i: (12 - 4 * t(i), -44, 10),
        lambda i: (0 - 3.5 * t(i), -4, 4.2),
        33,
    )
    return z.LOOK


STOP = (1.5, -11.0)  # here the first Muchomor thanks


def prosze(last):
    street()
    hero(
        last,
        lambda i: PARK,
        lambda i: 180.0,
        lambda i: (0, 0, -130 - 35 * z.go(i, 6, 16)),
    )
    way = lambda i: z.beats(i, (4, (0.0, MEET - 1.6)), (18, STOP), (24, STOP))
    look = lambda i: -35 * (1 - z.go(i, 4, 7)) - 80 * z.go(i, 14, 18.5)
    car(last, way, box=lambda i: 1 - z.go(i, 0, 1) + z.go(i, 18.5, 19.2), bow=lambda i: 14 * z.bump(i, 20, 21, 21.8, 23), look=look)  # fmt: skip
    z.camera(last, lambda i: (8, -44, 10), lambda i: (-3.5, -4, 4.2), 33)
    return z.LOOK


def nastepny(last):
    street()
    gaze = lambda i: -165 + 40 * z.go(i, 6, 8)
    hero(
        last,
        lambda i: PARK,
        lambda i: 180.0,
        lambda i: (0, 55 * z.go(i, 13, 14), gaze(i)),
    )
    z.move_part("gaze", last, loc=lambda i: (0, 0, -0.6 * z.go(i, 13, 14)))
    away = lambda i: z.beats(i, (0, STOP), (12, (17.0, -66.0)), (24, (17.0, -66.0)))
    car(
        last,
        away,
        lambda i: 16 * z.bump(i, 0, 3, 20, 24),
        look=lambda i: -80 * (1 - z.go(i, 0, 3)),
    )
    car(last, lambda i: arrive(i, 0)[0], lambda i: arrive(i, 0)[1], lambda i: z.go(i, 11.5, 12.3), lambda i: NOD * z.bump(i, 11.7, 12.4, 12.8, 13.7), tag="_b")  # fmt: skip
    flight(last, lambda i: z.go(i, 16.5, 23.8), lambda i: z.bump(i, 6, 11, 15, 18.5))
    return z.LOOK
