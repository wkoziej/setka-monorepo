# ABOUTME: The shots of the film "W chowanego": the hero builds a wall to hide, and the child is already behind it.
# ABOUTME: Three boards stand along x at y = 0, the camera looks to +y. Each function builds one shot.
import numpy as np

import scena as z  # opens the way to the library
import dziecko
import forma as f
import kit as k
import profil
import swiat_rownina

beat = z.beat
WIDE, HIGH = 4.0, 9.0  # one board
START = (-9.0, -2.0, 6.5)  # x of the boards at the beginning
WALL = (-1.5, 2.5, 6.5)  # x of the boards when they are one wall
NOSE = 4.85  # from the hero to the board that he pushes
HIDE = 4.6  # y of the hero behind the boards
KID, FRONT = 0.85, (15.5, -4.5)  # size of the child and its place
DEN = (6.4, 9.8)  # the place of the child behind the wall
FACE = np.array((17.0, 13.0, 0.0))  # the stone face
CLOSE = (
    tuple(FACE + (-3.2, -7.5, 5.2)),
    tuple(FACE + (-3.0, 0, 5.2)),
)  # the first and the last picture


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def morning():
    """A pale morning after the rain."""
    swiat_rownina.figure()
    k.sky(
        [(0, "#E6DCC0"), (0.08, "#BFD8D4"), (0.25, "#8FC0CC"), (0.6, "#5C94AC")],
        fill="#B8CCD0",
        fill_strength=0.6,
    )
    k.ground(["#8C9468", "#B4BC88", "#D8DCB0"], "#E6DCC0", near=50, end=220, dunes=0.3, bump=0.05)  # fmt: skip
    k.lamp("sun", (-46, -40, 46), (0, 6, 3), 88000, "#FFE9C4", 7)
    k.lamp("cool", (50, -30, 34), (0, 10, 4), 22000, "#A8CCE8", 16)
    k.lamp("behind", (-6, 34, 26), (0, 4, 3), 30000, "#E8F0E0", 10)
    z.put(profil, tuple(FACE), 1.7, -14)


def boards(last, a=None, b=None):
    """The three boards. a, b(frame): x of the first and of the second one."""
    oak = k.paint("oak", ["#7A5430", "#B98A50", "#E0BC82"], scale=0.7, wrinkles=0.8, rough=0.7, ribs=0.35, rib_rate=5)  # fmt: skip
    dark = k.paint("oak_dark", ["#2E1C18", "#503228", "#74503C"], scale=0.8, wrinkles=0.8, rough=0.8)  # fmt: skip
    for n, way in enumerate((a, b, None)):
        root = k.empty(f"board_{n}", loc=(START[n], 0, 0))
        k.add(f"board_{n}_wood", f.box((WIDE - 0.04, 0.6, HIGH - 0.9), (0, 0, 0.9 + (HIGH - 0.9) / 2)), oak, root)  # fmt: skip
        rails = [f.box((WIDE - 0.02, 0.74, 0.9), (0, 0, 0.45)), f.box((WIDE - 0.02, 0.74, 0.4), (0, 0, HIGH - 1.2)), f.box((WIDE - 0.1, 1.9, 0.22), (0, 0, 0.11))]  # fmt: skip
        k.add(f"board_{n}_rail", f.gather(rails), dark, root)
        if way:
            k.act(root, last, loc=lambda i, way=way: (way(i), 0, 0))


def child(last, place, heading, nod=lambda i: 0.0):
    """place(frame) = (x, y), heading(frame): the way that it looks. nod(frame): degrees; it bows to its front."""
    root = k.empty("child_stage")
    figure = dziecko.figure()
    figure.parent, figure.scale = root, (KID,) * 3
    k.shrink(figure, KID)
    trip = [0.0]
    for i in range(2, last + 1):
        trip.append(trip[-1] + float(np.hypot(*(np.array(place(i)) - place(i - 1)))))
    # it goes in small hops
    hop = lambda i: 0.32 * abs(np.sin(np.pi * trip[min(max(int(i), 1), last) - 1] / 1.7))  # fmt: skip
    k.act(root, last, loc=lambda i: (*place(i), hop(i)), rot=lambda i: (0, -nod(i), heading(i) + 180))  # fmt: skip


def hero(last, way, gaze=lambda i: (0, 0, 0), tilt=lambda i: 0.0):
    """way(frame) = (x, y, heading). tilt(frame): degrees; his front goes down."""
    root = z.driver(last, lambda i: way(i)[:2], lambda i: way(i)[2])
    root.animation_data_clear()
    k.act(root, last, loc=lambda i: (*way(i)[:2], 0), rot=lambda i: (0, tilt(i), way(i)[2]))  # fmt: skip
    k.act(k.obj("gaze"), last, rot=gaze)


def route(*keys, wide=8):
    """keys: (beat, x, y, heading), with round corners."""
    stops = [(b, tuple(where)) for b, *where in keys]
    return lambda i: tuple(np.mean([z.beats(max(i + q, 1), *stops) for q in range(-wide, wide + 1, 2)], axis=0))  # fmt: skip


COUNT = 55.0  # the child looks at the stone face and counts


def counting(i):
    return 24 * abs(np.sin(np.pi * (i - 1) / 30))


def nos(last):
    morning()
    boards(last)
    turn = lambda i: z.beats(i, (12, 180.0), (14.5, COUNT))
    child(last, lambda i: FRONT, turn, lambda i: counting(i) * z.go(i, 15, 16) + 20 * z.bump(i, 10, 10.6, 11, 11.8))  # fmt: skip
    hero(last, route((0, -18, -6, 0), (17.5, -18, -6, 0), (22, -15.5, -5, 14)), lambda i: (0, 0, 0), lambda i: 12 * z.bump(i, 11, 11.6, 12, 12.8))  # fmt: skip
    t = lambda i: z.go(i, 1.5, 11)
    z.camera(last, lambda i: mix(CLOSE[0], (0, -45, 9), t(i)), lambda i: mix(CLOSE[1], (0, 2, 4.4), t(i)), 34)  # fmt: skip
    return z.LOOK


def wystaje(last):
    morning()
    boards(last)
    child(last, lambda i: FRONT, lambda i: COUNT, counting)
    a = START[0]
    way = route((0, a - 14, HIDE, 0), (7, a, HIDE, 0), (11, a, HIDE, 0), (13, a - 3.6, HIDE, 0), (15, a - 3.6, HIDE, 0), (18, a + 3.2, HIDE, 0), (24, a + 3.2, HIDE, 0))  # fmt: skip
    look = lambda i: 150 * z.bump(i, 8, 9, 10, 11) + 150 * z.bump(i, 13, 13.8, 15, 16) + 150 * z.bump(i, 18.5, 19.3, 20.5, 21.3)  # fmt: skip
    hero(last, way, lambda i: (0, 8, look(i)))
    z.camera(last, lambda i: (-6, -33, 5.5), lambda i: (-6, 1, 4.1), 34)
    return z.LOOK


def tutaj(last):
    morning()
    boards(last)
    b, c = START[1], START[2]
    way = route((0, START[0] + 3.2, HIDE, 0), (3, b, HIDE, 0), (6, b, HIDE, 0), (9.5, c, HIDE, 0), (15.5, c, HIDE, 0), (17.5, c + 3.4, HIDE, 0), (20.5, c + 3.4, HIDE, 0), (22.2, b, HIDE, 0), (23.4, START[0] - 1, HIDE, 0))  # fmt: skip
    look = lambda i: (
        150 * z.bump(i, 3, 3.8, 5, 6) - 55 * z.bump(i, 17.8, 18.6, 20.4, 21.4)
    )
    hero(last, way, lambda i: (0, 8 + 14 * z.bump(i, 17.5, 18.5, 20.4, 21.4) - 8 * z.go(i, 20.4, 21.4), look(i)), lambda i: -11 * z.bump(i, 18.5, 18.8, 19.1, 20))  # fmt: skip
    x = lambda i: z.beats(i, (10, FRONT), (16, (14.2, -0.6)), (24, (14.2, -0.6)))
    turn = lambda i: z.beats(i, (8, COUNT), (10, 180.0), (13, 112.0), (16, 128.0))
    child(last, x, turn, lambda i: counting(i) * (1 - z.go(i, 7, 8)) + 22 * z.bump(i, 19.6, 20.2, 20.7, 21.5))  # fmt: skip
    z.camera(last, lambda i: (4, -34, 5.8), lambda i: (4, 1, 4.1), 34)
    return z.LOOK


def pomysl(last):
    morning()
    boards(last)
    child(last, lambda i: mix((14.2, -0.6), FRONT, z.go(i, 1, 4)), lambda i: z.beats(i, (0, 100.0), (2, COUNT)), lambda i: counting(i) * z.go(i, 4, 5))  # fmt: skip
    x = START[0] - WIDE / 2 - NOSE
    way = route((0, START[0] - 1, HIDE, 0), (3, -18.5, 2.5, -40), (5.4, -17.5, -6.5, 0), (13, -17.5, -6.5, 0), (15.6, -17.2, -3.2, 28), (18, x - 0.1, 0, 0), (21, x - 0.1, 0, 0))  # fmt: skip
    look = lambda i: z.beats(i, (0, 0.0), (5, 0.0), (5.8, 55.0), (7, 55.0), (7.6, 32.0), (8.6, 32.0), (9.2, 14.0), (10.2, 14.0), (11, 45.0), (13, 45.0), (15, 0.0))  # fmt: skip
    hero(last, way, lambda i: (0, -10 * z.bump(i, 11, 11.4, 12.5, 14), look(i)), lambda i: -13 * z.bump(i, 11, 11.4, 11.8, 12.8))  # fmt: skip
    z.camera(last, lambda i: (-2, -42, 11), lambda i: (-2, 1, 3.8), 34)
    return z.LOOK


def push(i, *keys):
    """x of the first board; it takes the second one along when they touch."""
    a = z.beats(i, *keys)
    return a, max(a + WIDE, START[1])


HALF = -4.3  # x of the first board at the end of "razem"


def razem(last):
    morning()
    keys = [(1, START[0]), (3, START[0] + 0.5), (4, START[0] + 0.5), (10, START[1] - WIDE), (11.5, START[1] - WIDE), (26, HALF)]  # fmt: skip
    way = lambda i: push(i, *keys)
    boards(last, lambda i: way(i)[0], lambda i: way(i)[1])
    strain = lambda i: 4 * z.bump(i, 1, 2, 3, 4) + 9 * z.bump(i, 10, 11, 12, 13.5) + 4 * z.bump(i, 13, 14, 26, 28)  # fmt: skip
    hero(
        last, lambda i: (way(i)[0] - WIDE / 2 - NOSE, 0, 0), lambda i: (0, 6, 0), strain
    )
    x = lambda i: z.beats(i, (18, FRONT), (27, (6.0, -7.0)))
    turn = lambda i: z.beats(i, (14, COUNT), (15.5, 165.0), (17.6, 165.0), (19.4, 188.0), (25, 188.0), (28, 130.0))  # fmt: skip
    child(last, x, turn, lambda i: counting(i) * (1 - z.go(i, 13, 14)) + 14 * z.bump(i, 15.8, 16.4, 16.8, 17.5))  # fmt: skip
    z.camera(last, lambda i: (-0.5, -43, 7.5), lambda i: (-0.5, 0, 4.1), 34)
    return z.LOOK


def szczelina(last):
    morning()
    keys = [(1, HALF), (11, HALF + 0.3), (18, WALL[0]), (30, WALL[0])]
    way = lambda i: push(i, *keys)
    boards(last, lambda i: way(i)[0], lambda i: way(i)[1])
    gap = (3.15, 0.0)
    x = lambda i: z.beats(i, (0, (6.0, -7.0)), (3.5, (gap[0], -4.8)), (11, (gap[0], 5.0)), (14, DEN))  # fmt: skip
    turn = lambda i: z.beats(
        i, (0, 130.0), (2, 140.0), (4, 90.0), (11, 90.0), (13, 60.0)
    )
    child(last, x, turn)
    back = lambda i: 2.5 * z.go(i, 20.5, 23)
    look = lambda i: 45 * z.bump(i, 23, 24, 25.5, 28)
    hero(last, lambda i: (way(i)[0] - WIDE / 2 - NOSE - back(i), 0, 0), lambda i: (0, 6 - 16 * z.go(i, 22, 23.5), look(i)), lambda i: 5 * z.bump(i, 0, 1, 16, 19) + 14 * z.bump(i, 25.6, 26.2, 26.7, 27.6))  # fmt: skip
    z.camera(last, lambda i: (0.5, -39, 8), lambda i: (0.5, 0, 4.1), 34)
    return z.LOOK


INSIDE = (2.1, HIDE, 0)


def schowany(last):
    morning()
    boards(last, lambda i: WALL[0], lambda i: WALL[1])
    x = WALL[0] - WIDE / 2 - NOSE - 2.5
    way = route((0, x, 0, 0), (1, x, 0, 0), (6, x - 6, -3.0, 24), (7, x - 6, -3.0, 24), (12, x + 1.5, HIDE - 0.4, 22), (16, x + 4, HIDE, 0), (24, *INSIDE), (29, *INSIDE))  # fmt: skip
    hero(last, way, lambda i: (0, 0, 60 * z.bump(i, 5, 6, 7, 9)))
    # from here the wall hides the foot of the far rock too
    z.camera(last, lambda i: (0.5 + 4.5 * z.go(i, 14, 25), -37 + 5 * z.go(i, 14, 25), 5.0), lambda i: (0.5 + 2 * z.go(i, 14, 25), 0, 4.4), 34)  # fmt: skip
    return z.LOOK


def znalazlem(last):
    morning()
    boards(last, lambda i: WALL[0], lambda i: WALL[1])
    hero(last, lambda i: INSIDE, lambda i: (0, 14 * z.go(i, 6, 7), 62 * z.go(i, 6, 7)), lambda i: -15 * z.bump(i, 7, 7.3, 7.8, 8.8))  # fmt: skip
    child(last, lambda i: DEN, lambda i: 225.0, lambda i: 24 * z.bump(i, 9, 9.6, 10.2, 11))  # fmt: skip
    up, t = lambda i: z.go(i, 0.5, 5.5), lambda i: z.go(i, 12.3, 19)
    place = lambda i: mix(mix((5.0, -32, 5.0), (1.5, -7, 27), up(i)), CLOSE[0], t(i))
    aim = lambda i: mix(mix((2.5, 0, 4.4), (3.2, 5.0, 2.6), up(i)), CLOSE[1], t(i))
    z.camera(last, place, aim, 34)
    return z.LOOK
