# ABOUTME: The shots of the film "Domino": four huge dominoes slide and do not fall, but the giant behind them does.
# ABOUTME: The row stands along x at y = 0, the camera looks to +y. Each function builds one shot.
import bpy
import numpy as np

import scena as z  # opens the way to the library
import forma as f
import kit as k
import kolos
import ruch as r
import swiat_aleja
import zarnik

beat = z.beat
THICK, DEEP, HIGH = 1.5, 4.8, 7.6  # one domino
START = (-11.0, -5.0, 1.0, 7.0)  # x of the dominoes at the beginning
NOSE = 5.9  # from the hero to the front of his low bumper
GIANT = 17.0  # x of the giant
SIZE = 1.82  # his body is just above the dominoes, only his fist is in their way
LAMP = np.array((-15.0, 13.0, 0.0))
CLOSE = (tuple(LAMP + (0.4, -8.5, 5.2)), tuple(LAMP + (0.3, 0, 4.4)))  # the first and the last picture  # fmt: skip


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def noon():
    """A dry noon in late autumn."""
    trees = swiat_aleja.figure()
    trees.scale = (1.8, 1, 1)
    swiat_aleja.mood()
    k.sky(
        [(0, "#E4DAC8"), (0.1, "#C8C0D4"), (0.35, "#9CA0C4"), (0.7, "#6A6C98")],
        fill="#C8C0D0",
        fill_strength=0.55,
    )
    k.ground(["#9C8C70", "#C8BC9C", "#E6DCC0"], "#E4DAC8", near=55, end=230, dunes=0.15, bump=0.05)  # fmt: skip
    k.lamp("sun", (44, -34, 46), (0, 0, 3), 90000, "#FFE6BC", 6)
    k.lamp("cool", (-46, -36, 26), (0, 0, 4), 26000, "#B8C4F0", 14)
    z.put(zarnik, tuple(LAMP), 1.3, 0)


def pips(count):
    """The dots of one half of a domino, from -1 to 1."""
    d = 0.52
    sets = {
        1: [(0, 0)],
        2: [(-d, -d), (d, d)],
        3: [(-d, -d), (0, 0), (d, d)],
        4: [(-d, -d), (-d, d), (d, -d), (d, d)],
        5: [(-d, -d), (-d, d), (0, 0), (d, -d), (d, d)],
    }
    return sets[count]


def dominoes(last, xs, rock=lambda n, i: 0.0):
    """xs(frame): x of the four dominoes. rock(n, frame): degrees; the domino leans to +x."""
    wood = k.paint("domino", ["#1E1018", "#3E2434", "#64405A"], scale=0.8, wrinkles=0.8, rough=0.45)  # fmt: skip
    bone = k.paint("domino_dot", ["#B89C68", "#F0DCB0", "#FFF4D8"], scale=1.2, wrinkles=0.3, rough=0.6)  # fmt: skip
    for n, (low, high) in enumerate(((3, 1), (2, 4), (5, 2), (4, 5))):
        root = k.empty(f"domino_{n}")
        k.add(f"domino_{n}_body", f.box((THICK - 0.05, DEEP, HIGH), (0, 0, HIGH / 2)), wood, root)  # fmt: skip
        dots = []
        for half, count in ((0.25, low), (0.75, high)):
            for a, b in pips(count):
                up = HIGH * half + b * HIGH * 0.21
                for side in (-1, 1):
                    place = (side * (THICK / 2 - 0.02), a * DEEP * 0.42, up)
                    dots.append(f.ball((0.09, 0.5, 0.5), place))
                if a <= 0:
                    # the narrow side shows a single row of dots
                    place = (0, -DEEP / 2 + 0.01, up)
                    dots.append(f.ball((0.32, 0.08, 0.32), place))
        for x, y, sx, sy in ((0, -DEEP / 2, 1.1, 0.08), (-THICK / 2 + 0.02, 0, 0.08, DEEP - 0.6), (THICK / 2 - 0.02, 0, 0.08, DEEP - 0.6)):  # fmt: skip
            dots.append(f.box((sx, sy, 0.14), (x, y, HIGH / 2)))
        k.add(f"domino_{n}_dots", f.gather(dots), bone, root)
        k.act(root, last, loc=lambda i, n=n: (xs(i)[n], 0, 0), rot=lambda i, n=n: (0, rock(n, i), 0))  # fmt: skip


def row(x):
    """The first domino is at x; it takes the others along when they touch."""
    out = [x]
    for start in START[1:]:
        out.append(max(start, out[-1] + THICK))
    return out


def giant(last, fall=lambda i: 0.0, slide=lambda i: 0.0, arms=lambda i: 0.0, wave=lambda i: 0.0, straight=lambda i: 1.0, kick=lambda i: 0.0):  # fmt: skip
    """He looks at the row. fall(frame): degrees; he goes over to +x and always lies on the ground.

    kick(frame): metres; the leg with the fist on the ground goes to +x and the body stays.
    Returns x of the front of this fist.
    """
    stage = k.empty("giant_stage")
    root = z.put(kolos, (0, 0, 0), SIZE, -72)
    root.parent = stage
    bpy.context.view_layer.update()
    points = []
    for o in root.children_recursive:
        if o.type == "MESH":
            v = np.empty(len(o.data.vertices) * 3)
            o.data.vertices.foreach_get("co", v)
            m = np.array(o.matrix_world)
            points.append(v.reshape(-1, 3)[::7] @ m[:3, :3].T + m[:3, 3])
    points = np.concatenate(points)
    fist = k.obj("kolos_kulak")
    front = min((fist.matrix_world @ v.co).x for v in fist.data.vertices)

    def height(i):
        a = np.radians(fall(i))
        return float((points[:, 0] * np.sin(a) - points[:, 2] * np.cos(a)).max())

    rest = height(1) if fall(1) == 0 else 0.0
    k.act(stage, last, loc=lambda i: (GIANT + slide(i), 0, height(i) - rest * (fall(i) == 0)), rot=lambda i: (0, fall(i), 0))  # fmt: skip
    a = np.radians(72)  # the figure itself is turned
    z.move_part("kolos_noga", last, loc=lambda i: (np.cos(a) * kick(i) / SIZE, np.sin(a) * kick(i) / SIZE, 0))  # fmt: skip
    z.move_part("kolos_tulow", last, rot=lambda i: (22 * (1 - straight(i)), -5 * (1 - straight(i)), -10 * (1 - straight(i))))  # fmt: skip
    for side, way in (("l", 1), ("p", -1)):
        z.move_part(f"kolos_ramie_{side}", last, rot=lambda i, way=way: (0, way * arms(i), 0))  # fmt: skip
    z.move_part("kolos_przedramie_l", last, rot=lambda i: (0, -wave(i), 0))
    return GIANT + front


def touch(front):
    """x of the first domino when the last one touches the giant."""
    return front - THICK / 2 - 3 * THICK


def hero(last, x, look=lambda i: (0, 0, 0), tilt=lambda i: 0.0):
    root = z.driver(last, lambda i: (x(i), 0))
    root.animation_data_clear()
    k.act(root, last, loc=lambda i: (x(i), 0, 0), rot=lambda i: (0, tilt(i), 0))
    k.act(k.obj("gaze"), last, rot=look)
    # a low bumper: he pushes at the foot of the domino, and so it slides
    iron = k.paint("bumper", ["#3A2C20", "#8A6A3C", "#D8B468"], scale=0.8, wrinkles=0.6, rough=0.5)  # fmt: skip
    parts = [f.box((0.3, 3.6, 1.1), (NOSE - 0.15, 0, 0.75))]
    parts += [f.box((3.4, 0.28, 0.28), (NOSE - 1.9, y, 0.95)) for y in (-1.1, 1.1)]
    bumper = k.empty("bumper")
    k.add("bumper_iron", f.gather(parts), iron, bumper)
    k.act(bumper, last, loc=lambda i: (x(i), 0, 0))


def behind(x):
    return x - THICK / 2 - NOSE


def kropka(last):
    noon()
    dominoes(last, lambda i: START)
    giant(last, straight=lambda i: 0.0)
    x = lambda i: z.beats(i, (9, -40.0), (17, behind(START[0]) - 3))
    hero(last, x, lambda i: (0, 6, 0), lambda i: 4 * z.bump(i, 16, 16.8, 17.2, 18.5))
    t = lambda i: z.go(i, 1.5, 12)
    z.camera(last, lambda i: mix(CLOSE[0], (-17, -46, 10), t(i)), lambda i: mix(CLOSE[1], (0.5, 2, 5), t(i)), 32)  # fmt: skip
    return z.LOOK


def szereg(last):
    noon()
    dominoes(last, lambda i: START)
    giant(last, straight=lambda i: z.go(i, 9, 11))
    x = lambda i: behind(START[0]) - 3 - 3 * z.go(i, 16, 19) + 2.5 * z.go(i, 21.5, 24)
    hero(last, x, lambda i: (0, 6 - 26 * z.bump(i, 1, 2.5, 13, 15), 0), lambda i: -7 * z.bump(i, 15.6, 16.4, 18, 19.5) + 5 * z.bump(i, 21, 22, 23, 26))  # fmt: skip
    t = lambda i: z.go(i, 3, 8) - 0.75 * z.go(i, 12.5, 17)
    z.camera(last, lambda i: (-27 + 9 * t(i), -33 - 3 * t(i), 7), lambda i: (-9 + 16 * t(i), 0, 4.6 + 0.6 * t(i)), 33)  # fmt: skip
    return z.LOOK


FIRST = (START[0], START[0] + 0.6, START[0] + 1.8)


def nie_chce(last):
    noon()
    a, b, c = FIRST
    x = lambda i: z.beats(i, (4, a), (5.2, b), (13, b), (14.6, c), (24, c))
    dominoes(last, lambda i: row(x(i)), lambda n, i: (n == 0) * (6 * z.bump(i, 3.9, 4.4, 4.9, 5.4) - 2 * z.bump(i, 5, 5.4, 5.6, 6.2) + 8 * z.bump(i, 12.9, 13.4, 14, 14.6) - 2.5 * z.bump(i, 14.4, 14.8, 15, 15.6)))  # fmt: skip
    giant(last)
    away = lambda i: z.beats(i, (0, 3.5), (3.9, 0.0), (6, 0.0), (9, 4.5), (11, 4.5), (12.9, 0.0), (15, 0.0), (17.5, 1.5), (24, 1.5))  # fmt: skip
    look = lambda i: (0, 6 + 16 * z.bump(i, 16, 17, 18, 21) - 34 * z.go(i, 18.5, 21.5), 0)  # fmt: skip
    hero(last, lambda i: behind(x(i)) - away(i), look, lambda i: 6 * z.bump(i, 3.6, 4.2, 4.8, 6) + 7 * z.bump(i, 12.6, 13.2, 13.8, 15))  # fmt: skip
    z.camera(last, lambda i: (-20, -27, 5.0), lambda i: (-11.5, 0, 4.0), 34)
    return z.LOOK


JOIN = [
    START[n] - n * THICK for n in (1, 2, 3)
]  # x of the first domino at each contact


def do_konca(last):
    noon()
    c = FIRST[2]
    x = lambda i: z.beats(i, (5, c), (15, JOIN[0]), (20, JOIN[0]))
    dominoes(last, lambda i: row(x(i)), lambda n, i: (n < 2) * 6 * z.bump(i, 14.8, 15.3, 15.9, 16.5) - (n < 2) * 2 * z.bump(i, 16.4, 16.8, 17, 17.6))  # fmt: skip
    giant(last)
    look = lambda i: (
        0,
        4 - 20 * z.bump(i, 0, 0.6, 1.6, 2.6) - 22 * z.go(i, 17.5, 19),
        0,
    )
    away = lambda i: 1.5 * (1 - z.go(i, 2.4, 4.4))
    hero(last, lambda i: behind(x(i)) - away(i), look, lambda i: 7 * z.bump(i, 4, 5.4, 14, 16))  # fmt: skip
    z.camera(last, lambda i: (-19 + 2 * z.go(i, 8, 16), -34, 6), lambda i: (-7 + 2 * z.go(i, 8, 16), 0, 4.2), 34)  # fmt: skip
    return z.LOOK


def dwie(last):
    noon()
    x = lambda i: z.beats(i, (1, JOIN[0]), (12, JOIN[1]), (17, JOIN[1]), (28, JOIN[1] + 1.8))  # fmt: skip
    dominoes(last, lambda i: row(x(i)), lambda n, i: (n < 3) * (7 * z.bump(i, 11.8, 12.4, 13, 13.6) - 2.2 * z.bump(i, 13.4, 13.9, 14.1, 14.8)))  # fmt: skip
    giant(last)
    look = lambda i: (0, 4 - 32 * z.bump(i, 12.6, 13.8, 15.3, 16.8), 0)
    hero(last, lambda i: behind(x(i)), look, lambda i: 6 * z.bump(i, 0, 1.5, 11, 13) + 8 * z.bump(i, 16, 17.5, 27, 31))  # fmt: skip
    t = lambda i: z.go(i, 1, 24)
    z.camera(last, lambda i: (-17 + 4 * t(i), -36, 6.5), lambda i: (-4 + 4 * t(i), 0, 4.4), 34)  # fmt: skip
    return z.LOOK


def cztery(last):
    noon()
    front = giant(last)
    near = touch(front) - 1.5
    x = lambda i: z.beats(i, (0, JOIN[1] + 1.8), (8, JOIN[2]), (14, JOIN[2]), (28, near))  # fmt: skip
    dominoes(last, lambda i: row(x(i)), lambda n, i: 9 * z.bump(i, 7.8, 8.6, 9.3, 10.1) - 2.5 * z.bump(i, 10.2, 10.8, 11, 11.8))  # fmt: skip
    look = lambda i: (0, 4 - 34 * z.bump(i, 9.3, 10.4, 12.2, 13.8), 0)
    hero(last, lambda i: behind(x(i)), look, lambda i: 7 * z.bump(i, -1, 0, 7, 9) + 10 * z.bump(i, 13, 14.6, 27, 31))  # fmt: skip
    t = lambda i: z.go(i, 0, 26)
    z.camera(last, lambda i: (-12 + 3 * t(i), -42, 7.5), lambda i: (2 + 4 * t(i), 0, 5), 34)  # fmt: skip
    return z.LOOK


PUSH = 0.9  # so far the dominoes move the fist of the giant


def tumble(i):
    """He sways to the dominoes, then back, faster and faster, with a small bounce at the end."""
    t = lambda a, b: min(max((i - beat(a)) / (beat(b) - beat(a)), 0), 1)
    return -4 * z.bump(i, 5, 6.8, 7.6, 9.6) + 4 * z.go(i, 10, 13) + 90 * t(15.5, 22) ** 2.6 - 5 * z.bump(i, 22, 22.5, 22.7, 23.4)  # fmt: skip


def ostatnia(last):
    noon()
    arms = lambda i: (60 + 12 * np.sin(i / 4)) * z.bump(i, 5.5, 8, 18.5, 21)
    front = giant(last, tumble, arms=arms, kick=lambda i: PUSH * z.go(i, 4, 5.2))
    x = lambda i: z.beats(i, (0, touch(front) - 1.5), (4, touch(front)), (5.2, touch(front) + PUSH), (28, touch(front) + PUSH))  # fmt: skip
    # the ground shakes when he falls; the dominoes stand
    blow = lambda i, q: r.ring_down(i, [(beat(22), 1)], q)
    dominoes(last, lambda i: row(x(i)), lambda n, i: 5 * blow(i, 14))
    look = lambda i: (0, 4 - 30 * z.bump(i, 6, 7, 10, 11.5) + 6 * z.go(i, 23, 24), 0)
    hero(
        last,
        lambda i: behind(x(i)) - 0.8 * z.go(i, 26, 28.5),
        look,
        lambda i: 8 * z.bump(i, -1, 0, 5, 7),
    )
    z.camera(last, lambda i: (4.5, -41, 7 + 0.4 * blow(i, 9)), lambda i: (10, 0, 4.9 + 0.4 * blow(i, 9)), 34)  # fmt: skip
    return z.LOOK


def stoja(last):
    noon()
    front = giant(last, lambda i: 94.0, wave=lambda i: -65 * z.bump(i, 6, 7.5, 8.5, 9.2) + 40 * z.go(i, 8.5, 9.3), kick=lambda i: PUSH)  # fmt: skip
    x = touch(front) + PUSH
    dominoes(last, lambda i: row(x))
    look = lambda i: (0, 4 - 32 * z.bump(i, 3, 4.2, 5.5, 7) - 6 * z.go(i, 6, 7), 0)
    hero(last, lambda i: behind(x) - 0.8 - 1.7 * z.go(i, 0, 3), look)
    t = lambda i: r.ease(i, beat(11), beat(19))
    z.camera(last, lambda i: mix((4.5, -41, 7), CLOSE[0], t(i)), lambda i: mix((10, 0, 4.9), CLOSE[1], t(i)), 32)  # fmt: skip
    return z.LOOK
