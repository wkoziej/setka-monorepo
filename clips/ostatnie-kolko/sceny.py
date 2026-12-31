# ABOUTME: The film "Ostatnie kółko": a boiler plays noughts and crosses with a giant on the road and loses its last nought.
# ABOUTME: One timeline for all shots. u is across the road to the right, v along it to the trees; road() turns them into the world.
import olbrzym as o  # opens the way to the library
import bpy
import numpy as np
from mathutils import Vector

import ciag
import fabula
import forma as f
import kit as k
import kociol
import kolos
import rozklad
import scena as z
import swiat_szosa

T, track, steady = ciag.tick, ciag.track, ciag.steady
TURN = 97.125  # direction of the road (+v) here, in degrees
ORIGIN = (3.125, -20.0)  # the world place of u = 0, v = 0
SIZE = 5.0  # the giant is 36 m high
BOILER = 0.9  # the boiler is 6 m high and as wide as a nought
CELL = 5.5
U, V = (-9.5, -4.0, 1.5), (5.5, 0.0, -5.5)  # columns from the left, rows from the giant
FLOOR = 0.2  # height of the asphalt
GIANT = (-4.0, 14.5)
CROSS = (5.4, 1.1, 0.6)  # length, width and height of its two beams
NOUGHT = (1.95, 0.45)  # radius of the ring and of its tube


def road(u, v, height=0.0):
    a = np.radians(TURN)
    return (ORIGIN[0] + u * np.sin(a) + v * np.cos(a), ORIGIN[1] - u * np.cos(a) + v * np.sin(a), height)  # fmt: skip


# --- the giant: turn of the box to +u, bow to the board ---
BOX = track((T(1), (-8, 12)), (T(3, 3), (-8, 12)), (T(4, 2), (-10, 26)), (T(4, 4), (-10, 26)), (T(6), (0, 8)), (T(12), (0, 8)), (T(13), (16, 16)), (T(17), (32, 14)), (T(19), (32, 20)), (T(20), (0, 14)), (T(21, 4), (0, 14)), (T(23), (-48, 4)), (T(26, 3), (-48, 4)), (T(27, 2), (14, 22)), (T(32), (14, 22)), (T(34), (4, 14)), (T(35), (4, 20)), (T(36), (6, 26)), (T(38), (0, 30)), (T(39), (0, 26)), (T(41), (0, 8)))  # fmt: skip
DOWN = track((T(1), 0), (T(3, 3), 0), (T(4, 2), 2), (T(4, 4), 2), (T(6), 0), (T(27), 0), (T(27, 2), 1.5), (T(33), 0.5), (T(38), 1.5), (T(41), 0))  # fmt: skip
# arms: swing to the front, away from the body, elbow
LEFT = track((T(1), (50, 0, 40)), (T(2, 2), (50, 0, 40)), (T(4, 2), (34, -17, 8)), (T(4, 4), (34, -17, 8)), (T(6), (15, 5, 10)), (T(13), (15, 5, 10)), (T(14, 2), (35, 25, 10)), (T(19), (35, 30, 10)), (T(20, 2), (62, -14, 12)), (T(21, 4), (62, -14, 12)), (T(23), (8, 5, 5)), (T(27), (8, 5, 5)), (T(27, 2), (40, 35, 20)), (T(29), (20, 10, 10)), (T(37), (20, 10, 10)), (T(38), (45, 32, 25)), (T(39), (45, 32, 25)), (T(41), (10, 4, 8)))  # fmt: skip
RIGHT = track((T(1), (20, -4, 40)), (T(9, 4), (20, -4, 40)), (T(10, 3), (34, -20, 6)), (T(12), (34, -20, 6)), (T(14), (60, 6, 40)), (T(19), (60, 6, 40)), (T(21), (38, -12, 50)), (T(23), (20, -4, 40)), (T(27), (20, -4, 40)), (T(27, 2), (70, 8, 60)), (T(29), (70, 8, 60)), (T(33), (40, -10, 50)), (T(34, 4), (42, -26, 14)), (T(35, 3), (42, -26, 14)), (T(36, 3), (60, -6, 50)), (T(38), (75, 12, 60)), (T(39), (75, 12, 60)), (T(41), (15, 12, 30)))  # fmt: skip
DROP = T(4, 3)  # the cross of the left hand falls on the board

# --- the boiler and the nought in front of it ---
DIR = np.array((12.5, 23.0)) / np.hypot(12.5, 23.0)  # the way to the free field
BACK = np.array((U[2], V[2])) - 26.2 * DIR
AHEAD = 4.5  # from the middle of the boiler to the middle of the nought it pushes
STOP = 10.5  # here the nought meets the stone
PUSH = steady((T(4, 4), 0), (T(6), 1.2), (T(11, 3), STOP - 0.6), (T(12), STOP))


def line(s):
    return tuple(BACK + s * DIR)


LEAN = np.degrees(np.arctan2(DIR[1], DIR[0]))  # its heading: 0 is +u, 90 is +v
LATE = track(
    (T(12), line(STOP)), (T(13), line(STOP)), (T(14, 3), (-1.5, -13.4)), (T(16, 4), (7.2, -13.6)), (T(20, 2), (7.2, -13.6)), (T(21, 3), (5.4, -12.2)), (T(22), (5.4, -12.2)),
    (T(22, 4), (6.6, -7)), (T(23, 3), (6.6, -1)), (T(24, 1), (6.6, 4.4)), (T(24, 2), (6.6, 4.4)), (T(24, 4), (1.6, 5.6)), (T(25, 1), (U[2], 4.6)), (T(26, 4), (U[2], 1.4)), (T(28), (U[2], 1.4)),
    (T(28, 4), (U[2], 5.6)), (T(29, 1), (6.6, 4)), (T(29, 4), (6.6, -7)), (T(30), (U[2], -9)), (T(30, 2), (U[2], -7.8)), (T(31, 4), (U[2], -4.6)), (T(33), (U[2], -4.6)), (T(33, 4), (U[2], -7.2)), (T(35, 2), (U[2], -7.2)), (T(35, 4), (U[2], V[2])),
)  # fmt: skip
WAY = lambda i: line(PUSH(i)) if i < rozklad.beat(T(12)) else LATE(i)
HEADING = track(
    (T(12), LEAN), (T(13), LEAN), (T(14), 20), (T(15), 0), (T(20, 2), 0), (T(21), 90), (T(21, 3), 110), (T(22), 80), (T(23, 3), 90), (T(24, 1), 90), (T(24, 2), 180), (T(24, 4), 200), (T(25, 1), 270), (T(28, 2), 270), (T(28, 4), 330), (T(29, 1), 270),
    (T(29, 4), 240), (T(30), 100), (T(30, 2), 90), (T(32), 90), (T(32, 3), 180), (T(33), 180), (T(33, 2), 90),
)  # fmt: skip
# degrees of a lifted front: joy at the start, a blow of the stone, fright, the idea
PITCH = track((T(4, 4), 0), (T(5, 1.5), 10), (T(5, 2.5), 0), (T(12), 0), (T(12, 1.5), -7), (T(12, 3), 0), (T(16, 3), 0), (T(16, 4), -8), (T(17, 2), 0), (T(27, 1), 0), (T(27, 1.6), 14), (T(27, 3), 0), (T(33), 0), (T(33, 1.6), 16), (T(33, 3), 0), (T(35, 2), 0), (T(35, 3), 10), (T(35, 4), -5), (T(36, 1.5), 0))  # fmt: skip
HOP = track((T(35, 2.5), 0), (T(35, 3.2), 1.5), (T(35, 4), 0))
# at the end it wags with joy
WAG = lambda i: 7 * np.sin(i / 3.2) * np.interp(i, [60 * 40, 60 * 40 + 8, 60 * 41 - 20, 60 * 41], [0, 1, 1, 0])  # fmt: skip


# --- the lost nought: on the road, on its edge, over the bank ---
LOST = np.array(line(STOP + AHEAD))
ROLL = track((T(12, 2), 0.0), (T(17), 1.0))
STAND = track((T(12), 0), (T(12, 4), 88), (T(16, 2), 80), (T(17), 100), (T(17, 3), 172), (T(18, 3), 188), (T(19, 3), 176))  # fmt: skip
SINK = track((T(16, 1), 0), (T(17), 0), (T(17, 2), -2.8), (T(17, 4), -0.2), (T(18, 2), -0.8), (T(20), -0.5))  # fmt: skip
DRIFT = track((T(17), (0, 0)), (T(17, 2), (4, 1)), (T(20), (13, 12)))


def lost(frame):
    """Place in u, v and the height of the middle of the nought that nobody gets back."""
    if frame < rozklad.beat(T(12, 2)):
        u, v = line(min(PUSH(frame), STOP) + AHEAD)
    else:
        s, way, end = ROLL(frame), np.array((3.5, -10.2)), np.array((15.5, -13.0))
        u, v = (1 - s) ** 2 * LOST + 2 * s * (1 - s) * way + s * s * end
        u, v = np.array((u, v)) + DRIFT(frame)
    a = np.radians(STAND(frame))
    return u, v, FLOOR + NOUGHT[0] * abs(np.sin(a)) + NOUGHT[1] + SINK(frame)


# the nought that the boiler steals and gives back
STOLEN = track((T(25, 1), 0), (T(26, 4), -3.2), (T(30, 2), -3.2), (T(31, 4), 0))


def torus(radius, tube):
    """A ring that lies on the ground."""
    return f.turned(f.tube(f.ring(radius, radius, tube), 56, 16), 90, 0)


def cross(long, wide, high):
    return f.gather([f.turned(f.box((long, wide, high)), way, 2) for way in (45, -45)])  # fmt: skip


def board(paints):
    """Four white lines, the noughts and the crosses that lie from the start."""
    lines = [f.box((0.4, 3 * CELL, 0.08), (s * CELL / 2, 0, 0)) for s in (-1, 1)] + [f.box((3 * CELL, 0.4, 0.08), (0, s * CELL / 2, 0)) for s in (-1, 1)]  # fmt: skip
    k.add("film_lines", f.gather(lines), paints["line"], None, road(U[1], V[1], FLOOR + 0.03), (0, 0, TURN - 90))  # fmt: skip
    for column, row in ((1, 0), (0, 1), (1, 1)):
        k.add(f"film_cross_{column}{row}", cross(*CROSS), paints["cross"], None, road(U[column], V[row], FLOOR + 0.3), (0, 0, TURN - 90))  # fmt: skip
    for column in (0, 1):
        k.add(f"film_nought_{column}", torus(*NOUGHT), paints["nought"], None, road(U[column], V[2], FLOOR + NOUGHT[1]))  # fmt: skip


def moving_noughts(last, now, paints):
    stolen = k.add("film_stolen", torus(*NOUGHT), paints["nought"])
    k.act(stolen, last, loc=now(lambda i: road(U[2], V[1] + STOLEN(i), FLOOR + NOUGHT[1])))  # fmt: skip
    # the outer frame looks along the way and tips, the inner one rolls
    frame = k.empty("lost_frame")
    ring = k.add("film_lost", torus(*NOUGHT), paints["nought"], frame)
    k.act(frame, last, loc=now(lambda i: road(*lost(i))), rot=now(lambda i: (STAND(i), 0, TURN - 90 + LEAN * (1 - ROLL(i)) - 15 * ROLL(i))))  # fmt: skip
    k.act(ring, last, rot=now(lambda i: (0, 0, -ROLL(i) * 500)))
    stone = f.ball((0.9, 0.6, 0.45), steps=10, sides=12)
    k.add("film_stone", stone, paints["stone"], None, road(*(np.array(line(STOP + AHEAD + 2.3)) + (0.6, -0.4)), FLOOR))  # fmt: skip


def boiler(last, now, paints):
    """Its front looks along x of the frame. The rim has the size and the colour of a nought."""
    frame = k.empty("boiler_frame")
    root = z.put(kociol, (0, 0, 0), BOILER, 116)
    root.parent = frame
    rim = torus(2.15, 0.36)
    rim.verts[:, 2] *= 0.35  # from the side it is only a thin band
    k.add("film_rim", rim, paints["rim"], k.obj("kociol_korpus"), rim_place())  # fmt: skip
    k.act(frame, last, loc=now(lambda i: road(*WAY(i), FLOOR + HOP(i))), rot=now(lambda i: (0, -PITCH(i), TURN - 90 + HEADING(i) + WAG(i))))  # fmt: skip
    ways = np.array([WAY(i) for i in range(1, 60 * 42 + 2)])
    rolled = np.cumsum(np.hypot(*np.diff(ways, axis=0, prepend=ways[:1]).T))
    turn = now(lambda i: np.degrees(rolled[int(i) - 1]) / (0.4 * BOILER) % 360)
    for n in range(4):
        z.move_part(f"kociol_kolo_{n}", last, rot=lambda i: (turn(i), 0, 0))


def rim_place():
    """The place 5.2 above the ground of the model, in the frame of its body."""
    bpy.context.view_layer.update()
    body, root = k.obj("kociol_korpus"), k.obj("kociol")
    return body.matrix_world.inverted() @ (root.matrix_world @ Vector((0, 0, 5.2)))


def giant(last, now, paints):
    o.giant(kolos, last, road(*GIANT, 0.02), TURN + 180, SIZE, down=now(DOWN))
    z.move_part("kolos_tulow", last, rot=now(lambda i: (BOX(i)[1], 0, BOX(i)[0] - 20)))
    for side, out, arm in (("l", 1, LEFT), ("p", -1, RIGHT)):
        z.move_part(f"kolos_ramie_{side}", last, rot=now(lambda i, out=out, arm=arm: (-arm(i)[0], out * arm(i)[1], 0)))  # fmt: skip
        z.move_part(f"kolos_przedramie_{side}", last, rot=now(lambda i, arm=arm: (-arm(i)[2], 0, 0)))  # fmt: skip
    held = {}
    for side in "lp":
        held[side] = k.add(f"film_held_{side}", f.turned(cross(*(q / SIZE for q in CROSS)), 90, 0), paints["cross"], k.obj(f"kolos_dlon_{side}"), (0, -0.62, -0.75))  # fmt: skip
    # the cross of the left hand: held, in the air, on the board
    first = now(lambda i: i)(1)
    leave = rozklad.beat(DROP) - first + 1  # frame of this shot
    k.show(held["l"], last, 1, leave)
    fallen = k.add("film_fallen", cross(*CROSS), paints["cross"])
    k.show(fallen, last, leave + 1, last)
    end = np.array(road(U[0], V[0], FLOOR + 0.3))
    if 1 <= leave <= last:
        bpy.context.scene.frame_set(leave)
        start = np.array(held["l"].matrix_world.translation)
    else:
        start = end
    fall = lambda i: min(max((i - leave) / 10, 0), 1) ** 2
    k.act(fallen, last, loc=lambda i: tuple(start + (end - start) * fall(i)), rot=lambda i: (90 * (1 - fall(i)), 0, TURN - 90))  # fmt: skip


def blow(frame):
    """The cross falls on the asphalt, later the giant stamps with his body."""
    out = 0.0
    for beat, power in ((T(4, 3) + 0.67, 0.35), (T(27, 1.6), 0.3)):
        t = frame - rozklad.beat(beat)
        out += power * np.exp(-t / 6) * np.sin(1.9 * t) if t >= 0 else 0
    return np.array((0, 0, out))


def stage(last, now, shot):
    swiat_szosa.figure()
    swiat_szosa.mood()
    # the noughts are the only yellow things of the film
    k.obj("swiat_szosa_pasy").hide_render = k.obj("swiat_szosa_pasy").hide_viewport = (
        True
    )
    paints = {
        "line": k.paint("film_white", ["#B8B4A4", "#F4F0E0", "#FFFFF4"], scale=0.5, wrinkles=0.2, rough=0.8),
        "cross": k.paint("film_red", ["#8A1410", "#D42A1C", "#F04A30"], scale=0.4, wrinkles=0.3, rough=0.5),
        "nought": k.paint("film_yellow", ["#C88A08", "#FFC414", "#FFDC48"], scale=0.4, wrinkles=0.2, rough=0.45),
        "rim": k.paint("film_rim", ["#7A5A0C", "#CC9612", "#ECB822"], scale=0.8, wrinkles=0.4, rough=0.6),
        "stone": k.paint("film_stone", ["#3A3632", "#6C665C", "#A09888"], scale=1.0, wrinkles=1.0, rough=0.95),
    }  # fmt: skip
    board(paints)
    moving_noughts(last, now, paints)
    boiler(last, now, paints)
    giant(last, now, paints)
    k.lamp("front", road(-30, -60, 50), road(-4, 5, 12), 42000, "#FFD8B0", 16)
    k.lamp("board", road(12, -26, 34), road(-3, -4, 0), 26000, "#FFE8C8", 12)
    return z.LOOK


p = road
CAMERAS = {
    "gra": [(0, p(-4, -48, 14), p(-4, -2, 9), 20), (12, p(-4, -46, 14), p(-4, -2, 9), 20)],
    "ruch_olbrzyma": [(0, p(17, -19, 9), p(-5, 4, 7), 27)],
    "wolne_pole": [(0, p(-1, -38, 9), p(-4, -8, 2), 28), (8, p(0, -36, 9), p(-3, -8, 2), 28)],
    "ciezki_pionek": [(0, p(9, -29, 4), p(-7, -22, 2.4), 38), (8, p(12, -25, 4), p(-3, -17, 2.4), 38)],
    "grozba": [(0, p(-13, -23, 8), p(-1, 5, 7), 23)],
    "kamien": [(0, p(7, -22, 2.6), p(-2.5, -13.5, 1), 45)],
    "wstaje": [(0, p(8, -28, 6), p(-2, -13, 2.4), 34)],
    "toczy_sie": [(0, p(-8, -30, 9), p(3, -10, 3), 28), (8, p(-6, -30, 9), p(8, -10, 3), 28)],
    "utrata": [(0, p(-3, -28, 9), p(12, -11, 1), 32)],
    "odplywa": [(0, p(-3, -20, 11), p(18, -6, -2), 30)],
    "twoja_kolej": [(0, p(12, -34, 12), p(-2, 3, 10), 27)],
    "skradanie": [(0, p(19, -20, 17), p(-2, 5, 9), 24)],
    "oszustwo": [(0, p(17, -12, 6), p(0, 0, 2.5), 36)],
    "przylapany": [(0, p(11, -27, 8), p(-1, 4, 9.5), 21)],
    "wycofanie": [(0, p(16, -18, 13), p(1, 0, 3), 30)],
    "oddaje": [(0, p(-11, -19, 6), p(1, -4, 2), 34)],
    "obok_siebie": [(0, p(10, -19, 5.5), p(-3, -5.5, 2.4), 32)],
    "ostatni_krzyzyk": [(0, p(13, -21, 9), p(-1, 4, 7), 25)],
    "wskakuje": [(0, p(-4, -27, 8), p(-2, -4, 3), 32)],
    "olbrzym_patrzy": [(0, p(-15, -30, 5), p(-2, 6, 12), 24)],
    "trzy_kolka": [(0, p(-4, -0.6, 58), p(-4, -0.5, 0), 66)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, blow))
