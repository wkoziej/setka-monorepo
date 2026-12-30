# ABOUTME: The film "Zgubiona gwiazda": a living drum catches a fallen light, throws it home, and the light leaves its thread again for fun.
# ABOUTME: One timeline for all shots: the way of the light (flights and touches) and the drum on its eight legs.
import olbrzym as o  # opens the way to the library
import bpy
import numpy as np

import bebniak
import ciag
import fabula
import forma as f
import kit as k
import przegub
import scena as z
import swiat_gaj

T, track = ciag.tick, ciag.track
SIZE = 30 / 12.98
TOP = bebniak.TOP * SIZE  # height of the skin of the drum
HOME = (21.0, 18.3)  # y and height of the place of the light, between two lamps
HOOK = 31.3  # height of the bough above its place
BALL = 1.0  # radius of the light

# --- the drum: way to the back, how much lower, tilt (+ lifts the side of the lamps) ---
WAY = track((T(6, 2), 0), (T(7, 3), 8))
DOWN = track(
    (T(1), 0), (T(2), 0.3), (T(3), 0), (T(4, 2), 0), (T(4, 4), 0.8), (T(5, 3), 0.8), (T(6), 0), (T(7, 3), 0.6), (T(8), 0), (T(8, 3), 3.0), (T(9, 1), 3.0), (T(9, 2.5), 0), (T(10), 0.4),
    (T(12, 3), 0.4), (T(13), 0), (T(13, 2.5), 4.0), (T(13, 4), 3.7), (T(14, 0.6), 0), (T(14, 3), 0.5), (T(17), 0.5), (T(18), 0), (T(18, 3), 2.6), (T(19, 1), 3.4), (T(19, 1.7), 0), (T(20, 3), 0),
    (T(21), 0), (T(21, 1.7), 1.6), (T(21, 2.6), 0), (T(21, 3.4), 1.2), (T(21, 4.2), 0), (T(23, 3), 0.4), (T(24), 0), (T(24, 3), 2.6), (T(25, 2), 4.3), (T(26, 2), 4.3), (T(26, 3.6), 0), (T(27, 2), 0.5),
    (T(31), 0.5), (T(32), 0), (T(33), 1.6), (T(35, 1), 1.6), (T(35, 3), 1.6), (T(36), 0), (T(37), 0.8), (T(37, 3), 0.4), (T(37, 4), 2.4), (T(38, 1.7), 0), (T(38, 4), 0.4), (T(39), 0.2), (T(39, 1.8), 2.8), (T(39, 2.7), 0), (T(40, 2), 0.3),
)  # fmt: skip
TILT = track(
    (T(4), 0), (T(4, 3), -4), (T(6), -4), (T(6, 2), 2), (T(7, 1), -4), (T(7, 3), 3), (T(8), 0), (T(10), 0), (T(11), -4), (T(12, 4), 0), (T(14, 2), 0), (T(16), -5), (T(17, 2), -3), (T(18), 3), (T(18, 2), 9), (T(19, 1), 8), (T(19, 2), 3),
    (T(20), 0), (T(22), 0), (T(22, 3), -7), (T(23, 2), -7), (T(24), 0), (T(26), 0), (T(26, 2.5), -7), (T(27), -7), (T(28), -3), (T(31), -4), (T(32), 0), (T(35, 1), 0), (T(35, 3), -5), (T(36, 2), 0),
)  # fmt: skip
SKIN = [T(8), T(9, 2.5), T(13), T(14, 0.6), T(18), T(19, 1.7), T(24), T(26, 3.6), T(37, 3), T(38, 1.7), T(39), T(39, 2.7)]  # fmt: skip

# --- the light: from the drum it flies in arcs (start, end, y, y, height of the start, height of the end, height of the arc) ---
FLOOR = TOP + BALL
AIM = (
    20.9,
    17.9,
)  # y and height where it knocks at its empty holder from below, and falls again


def hang(angle):
    """y and height of the light at the end of the thread."""
    a, long = np.radians(angle), HOOK - HOME[1]
    return HOME[0] + long * np.sin(a), HOOK - long * np.cos(a)


LEAVE = hang(-17)  # here the light leaves the thread
FLIGHTS = (
    (T(5, 3), T(8), 17.2, 7.0, LEAVE[1], FLOOR, 1.0),
    (T(9, 2.5), T(13), 7.0, 10.0, FLOOR, FLOOR, 11.0),
    (T(14, 0.6), T(16), 10.0, AIM[0], FLOOR, AIM[1], 5.0),
    (T(16), T(18), AIM[0], 13.2, AIM[1], FLOOR, 1.0),
    (T(19, 1.7), T(24), 12.6, 8.0, FLOOR, FLOOR, 18.0),
    (T(26, 3.6), T(30, 2), 8.0, 21.0, FLOOR, HOME[1], 12.0),
    (T(35, 1), T(37, 3), 17.2, 8.0, LEAVE[1], FLOOR, 5.0),
    (T(38, 1.7), T(39), 8.0, 8.0, FLOOR, FLOOR, 4.0),
    (T(39, 2.7), T(41, 2), 8.0, 8.0, FLOOR, FLOOR, 12.0),
)
SWING = track(  # angle of the thread, + to the back; the light leaves it at the end of a swing and later comes back
    (T(1), 0), (T(1, 3), 2), (T(2, 1), 0), (T(2, 3), -2), (T(3, 1), 3), (T(3, 3), -5), (T(4, 1), 8), (T(4, 3), -11), (T(5, 1), 14), (T(5, 3), -17),
    (T(6, 1), 13), (T(6, 3), -9), (T(7, 1), 6), (T(7, 3), -4), (T(8, 1), 2), (T(9), 0),
    (T(16), 0), (T(16, 1.6), 13), (T(17), -9), (T(17, 3), 6), (T(18, 2), -4), (T(19, 1), 2), (T(20), 0),  # the light has knocked at the holder
    (T(30, 2), 0), (T(30, 4), 9), (T(31, 2), -6), (T(31, 4), 4), (T(32, 2), -2), (T(32, 4), 0),
    (T(33, 2), 0), (T(33, 4), 5), (T(34, 1), -9), (T(34, 3), 14), (T(35, 1), -17), (T(35, 3), 13), (T(36, 1), -9), (T(36, 3), 6), (T(37, 1), -4), (T(37, 3), 2), (T(38), 0),
)  # fmt: skip


def drum(frame):
    """Place of the root of the drum, and its tilt round x through the middle of the skin."""
    a = np.radians(TILT(frame))
    return np.array((0, WAY(frame) + TOP * np.sin(a), TOP - DOWN(frame) - TOP * np.cos(a))), a  # fmt: skip


def dent(frame):
    """The skin goes down at each touch and then trembles."""
    age = min((frame - 1 - 15 * n for n in SKIN if frame - 1 >= 15 * n), default=99)
    return -0.12 * np.exp(-age / 9) * np.cos(age / 2.2) * (1 - np.exp(-age / 2))


def skin(frame, y):
    """Height of the skin of the drum at y."""
    return TOP - DOWN(frame) + (y - WAY(frame)) * np.tan(np.radians(TILT(frame))) + SIZE * dent(frame)  # fmt: skip


def light(frame):
    """Place of the middle of the light. Between two flights it lies on the drum, or it hangs on its thread."""
    n = (frame - 1) / 15
    for a, b, y0, y1, low, end, high in FLIGHTS:
        if a <= n < b:
            s = (n - a) / (b - a)
            return 0, y0 + (y1 - y0) * s, low + (end - low) * s + 4 * high * s * (1 - s)
    if n < T(6) or T(30) < n < T(35, 2):
        return 0, *hang(SWING(frame))
    y = np.interp(n, [q for a, b, *_ in FLIGHTS for q in (a, b)], [q for flight in FLIGHTS for q in flight[2:4]])  # fmt: skip
    return 0, float(y), skin(frame, y) + BALL


# --- the legs: the feet stay on their places in the world, or make two steps ---
STANDING = (1, 2, 3, 4, 5)
FIRST, SECOND = (1, 3, 5), (2, 4)


def foot(leg, frame):
    """How far the foot is from its first place: (y, height)."""
    if leg in FIRST:
        a, b, c, d = T(6, 2), T(6, 4), T(7, 1.6), T(7, 3)
    elif leg in SECOND:
        a, b, c, d = T(6, 3), T(7, 1), T(7, 2.4), T(7, 4)
    else:  # it hangs in the air and goes with the drum
        return WAY(frame), 0.6 * np.sin(frame / 14 + leg) - 0.5 * DOWN(frame)
    way = track((a, 0), (b, 4), (c, 4), (d, 8))(frame)
    n = (frame - 1) / 15
    high = sum(np.sin(np.pi * np.clip((n - p) / (q - p), 0, 1)) for p, q in ((a, b), (c, d)))  # fmt: skip
    return way, 2.0 * high


def legs(last, now):
    for n, leg in enumerate(bebniak.LEGS):
        hip = k.obj(f"bebniak_biodro_{n}")
        base, turn = np.array(hip.location), hip.rotation_euler[2]
        out, side = np.array((np.cos(turn), np.sin(turn), 0)), np.array((-np.sin(turn), np.cos(turn), 0))  # fmt: skip
        reach, rise = np.add(leg.thigh, leg.shin)
        rest = base + out * reach + (0, 0, rise)
        rows = []
        for i in range(1, last + 1):
            place, a = now(drum)(i)
            y, up = now(lambda i, n=n: foot(n, i))(i)
            goal = (rest * SIZE + (0, y, up) - place) / SIZE  # turned back by the tilt
            goal = np.array((goal[0], goal[1] * np.cos(a) + goal[2] * np.sin(a), goal[2] * np.cos(a) - goal[1] * np.sin(a))) - base  # fmt: skip
            along, across = goal @ out, goal @ side
            row = przegub.step(leg, np.hypot(along, across) - reach, goal[2] - rise)
            row[leg.parts[0]] = tuple(np.add(row[leg.parts[0]], (0, 0, np.degrees(np.arctan2(across, along)))))  # fmt: skip
            rows.append(row)
        for part in rows[0]:
            z.move_part(part, last, rot=lambda i, rows=rows, part=part: rows[i - 1][part])  # fmt: skip


def thread(last, now):
    """The thread of the light with an open holder at its end. It stays on the bough when the light is lost."""
    root = k.empty("thread", None, (0, HOME[0], HOOK))
    long = HOOK - HOME[1] - BALL
    k.add("thread_line", f.tube([(0, 0, 0, 0.11), (0, 0, 0.6 - long, 0.11)], 6, 8), k.paint("thread", ["#B8A06A", "#E8D8A8"], scale=0.4), root)  # fmt: skip
    cup = f.lathe([(0.75, 0.12), (0.7, 0.5), (0.2, 0.95), (-0.25, 1.05), (-0.25, 0.9), (0.1, 0.8), (0.4, 0.4)], 30, 30)  # fmt: skip
    k.add("thread_cup", f.upright(cup), k.paint("cup", ["#5A3418", "#A86A34", "#D89A58"], scale=0.4, rough=0.6), root, (0, 0, -long))  # fmt: skip
    k.act(root, last, rot=now(lambda i: (SWING(i), 0, 0)))


def glow(last, now):
    data = bpy.data.lights.new("wisp", "POINT")
    data.color, data.energy, data.shadow_soft_size = (1, 0.9, 0.5), 5000, 1.0
    lamp = bpy.data.objects.new("wisp", data)
    bpy.context.scene.collection.objects.link(lamp)
    k.act(lamp, last, loc=now(lambda i: np.add(light(i), (0, 0, 1.4))))


def stage(last, now, shot):
    swiat_gaj.figure()
    swiat_gaj.mood()
    for n in range(6):
        z.move_part(f"swiat_gaj_lampa_{n}_wahadlo", last, rot=now(lambda i, n=n: (0, 1.5 * np.sin(i / 30 + n), 0)))  # fmt: skip
    root = z.put(bebniak, (0, 0, 0), SIZE, 0)
    bpy.context.view_layer.update()
    legs(last, now)
    k.act(root, last, loc=now(lambda i: tuple(drum(i)[0])), rot=now(lambda i: (TILT(i), 0, 0)))  # fmt: skip
    z.move_part("bebniak_tafla", last, loc=now(lambda i: (0, 0, dent(i))))
    # the threads end in the air above the drum
    for thing in k.obj("bebniak_nici").children:
        thing.hide_render = thing.hide_viewport = True
    k.act(k.obj("swiat_gaj_ognik"), last, loc=now(light))
    glow(last, now)
    thread(last, now)
    k.lamp("legs", (30, -26, 22), (0, 6, 8), 26000, "#FFD8A8", 10)
    k.lamp("edge", (-26, 34, 30), (0, 8, 10), 14000, "#9CC4E0", 10)
    return z.LOOK


HERE = [
    (0, (14, -7, 19), (0, 21, 17), 50)
]  # the same place for the lost and for the found light
CAMERAS = {
    "miejsce_ognika": HERE,
    "caly_gaj": [(0, (38, -39, 18), (0, 13, 14), 26)],
    "utrata_rownowagi": [(0, (18, -4, 21), (0, 19.5, 20), 45)],
    "decyzja_bebniaka": [(0, (30, -20, 19), (0, 7, 12), 32), (4, (30, -17, 19), (0, 9, 12), 32)],
    "podstawiona_tafla": [(0, (12, -9, 17), (0, 13, 17), 50), (3.5, (12, -9, 17), (0, 7.4, 14), 50)],
    "pierwszy_ratunek": [(0, (26, -13, 21), (0, 9, 13.5), 32)],
    "ucieka_w_gore": [(0, (32, -8, 19), (0, 12.5, 19.5), 30)],
    "pierwszy_wierzcholek": [(0, (15, -17, 2.5), (0, 9, 19), 24), (7, (15, -17, 2.5), (0, 9, 15), 24)],
    "za_mocno": [(0, (25, -13, 21), (0, 10, 14), 34)],
    "wyzej_i_dalej": [(0, (24, 2, 19), (0, 14.5, 18), 34), (3, (24, 2, 19), (0, 18.5, 18.3), 44)],
    "za_krawedzia": [(0, (10, 9, 31), (0, 13.2, 10), 24)],
    "ostatni_metr": [(0, (12, 1, 15.5), (0, 12.6, 13.6), 70)],
    "odkrycie": [(0, (33, -17, 21), (0, 11, 15), 30), (7, (33, -17, 21), (0, 12, 20), 30)],
    "puste_miejsce": [(0, (4, 30, 27), (0, 13, 14), 30)],
    "gleboki_przysiad": [(0, (28, -13, 20), (0, 10, 12), 34)],
    "celne_wybicie": [(0, (28, -12, 19), (0, 11, 16), 34), (5, (28, -12, 19), (0, 15, 23), 34)],
    "powrot_miedzy_lampy": [(0, (30, -26, 17), (0, 17, 19), 38)],
    "na_swoim_miejscu": [*HERE, (4, *HERE[0][1:]), (10, (27, -22, 21), (0, 13, 14.5), 36)],
    "wlasny_wybor": [(0, (18, -4, 21), (0, 19.5, 20), 45)],
    "juz_czekam": [(0, (31, -24, 21), (0, 12, 14), 36)],
    "jeszcze_raz": [(0, (34, -14, 21), (0, 13, 18.5), 31)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS))
