# ABOUTME: The film "Dyrygent": a tin giant teaches six wild lamps to swing together; then the lamps teach him.
# ABOUTME: One timeline for all shots: the angle of each lamp, his body, his head and his two hands.
import olbrzym as o  # opens the way to the library
import numpy as np

import blaszak
import ciag
import fabula
import kit as k
import scena as z
import swiat_gaj

T, track = ciag.tick, ciag.track
SIZE, PLACE = 36 / 7, (7.5, 43, 0)  # he is 36 m high and stands behind the lamps
FRONT = 28  # the turn that brings his body from the pose of the model to the front

# --- the common swing: to the right of the picture on odd bars, to the left on even bars ---
POWER = track(
    (T(10), 14),
    (T(30), 16),
    (T(36), 24),
    (T(40), 24),
    (T(42), 0),
    (T(45), 0),
    (T(46, 2), 20),
    (T(49), 24),
)
LOST = track(
    (T(22, 3), 0), (T(23, 1), 1), (T(24, 2), 1), (T(25, 1), 0)
)  # the lamps lose the rhythm


def bar(frame):
    return (frame - 1) / 60 + 1


def together(b, late=0.0):
    """-1 to 1; from bar 45 the lamps begin from rest."""
    return np.sin(np.pi * (b - 45 - late)) if b >= 42.5 else np.cos(np.pi * (b - 11 - late))  # fmt: skip


# --- the wild swing of each lamp: size, bars of one swing, bar of its right end ---
WILD = {0: (18, 2.6, 6.75), 1: (20, 2.2, 6.75), 3: (15, 1.7, 1.2), 4: (22, 3.1, 2.4)}
THREAT = {
    2: track((T(0, 2), -58), (T(1, 4), 77), (T(3), -46), (T(4, 3), 40), (T(6), -36), (T(7, 2), 32), (T(8, 4), -30), (T(10, 2), 30), (T(12), -28), (T(13, 3), 30), (T(15, 1), -30), (T(16, 3), 30), (T(18), -34), (T(19), 24), (T(20, 2), -62), (T(21, 2), 77), (T(22, 3), -44), (T(24), 34), (T(25, 2), -26), (T(27), 14)),
    5: track((T(0, 3), -30), (T(1, 4), 58), (T(3, 2), -86), (T(4, 3), 50), (T(6), -38), (T(7, 2), 34), (T(8, 4), -32), (T(10, 2), 32), (T(12), -30), (T(13, 3), 30), (T(15, 1), -28), (T(16, 3), 28), (T(18), -26), (T(19, 2), 36), (T(20, 2), -40), (T(21, 2), 64), (T(22, 2), -86), (T(23, 3), 46), (T(25), -34), (T(26, 2), 32), (T(27, 4), -28), (T(29), 14)),
}  # fmt: skip
# the bars in which a lamp begins to obey, and how far it loses the rhythm
OBEY = {0: (10.2, 11.0), 1: (10.6, 11.4), 3: (16.4, 17.2), 4: (16.0, 16.8), 2: (25.6, 27.0), 5: (28.0, 29.0)}  # fmt: skip
SLIP = {0: 0.5, 1: 0.9, 2: 0.0, 3: -0.8, 4: 1.2, 5: 0.0}


def lamp(n, frame):
    """The angle of a lamp in degrees, + to the right of the picture."""
    b = bar(frame)
    if n in WILD:
        size, long, peak = WILD[n]
        wild = size * np.cos(2 * np.pi * (b - peak) / long)
    else:
        wild = THREAT[n](frame)
    obey = float(np.clip((b - OBEY[n][0]) / (OBEY[n][1] - OBEY[n][0]), 0, 1))
    obey = obey * obey * (3 - 2 * obey)
    alone = THEY(frame) if b > 44 and n != 1 else 1
    return (1 - obey) * wild + obey * POWER(frame) * alone * together(
        b, SLIP[n] * LOST(frame)
    )


# --- the tin giant: (to the front, to the right of the picture) in degrees ---
BODY = track(
    (T(1), (12, 0)), (T(1, 3), (15, 0)), (T(1, 4), (-6, 3)), (T(2, 2), (-6, 3)), (T(2, 4), (12, 0)), (T(3, 1), (14, 0)), (T(3, 2), (-8, -4)), (T(3, 4), (-8, -4)), (T(5), (0, 0)), (T(6), (7, 0)), (T(8, 2), (7, 0)), (T(8, 4), (2, 0)),
    (T(10), (4, 0)), (T(15, 3), (6, 0)), (T(19), (10, 0)), (T(20, 4), (15, 0)), (T(21, 1), (15, 0)), (T(21, 2), (-8, 4)), (T(21, 4), (9, 0)), (T(22, 1), (12, 0)), (T(22, 2), (-10, -5)), (T(23, 3), (-10, -5)), (T(24, 3), (0, 0)), (T(27), (3, 0)),
    (T(34, 3), (0, 0)), (T(39, 3), (-3, 0)), (T(42, 2), (0, 0)), (T(43, 2), (-5, 0)), (T(46, 1), (-5, 0)), (T(46, 3), (1, 0)),
)  # fmt: skip
LOW = track((T(1, 3), 0), (T(1, 4), 0.7), (T(2, 3), 0), (T(3, 1), 0), (T(3, 2), 0.9), (T(4, 3), 0.9), (T(5, 3), 0), (T(21, 1), 0), (T(21, 2), 1.1), (T(21, 4), 0.2), (T(22, 1), 0.2), (T(22, 2), 1.4), (T(23, 3), 1.4), (T(24, 4), 0), (T(46), 0), (T(47), 0.4))  # fmt: skip
HEAD = track(  # turn to the right of the picture, down, to the right side
    (T(1), (-18, 10, 0)), (T(1, 3), (-28, 2, 0)), (T(1, 4), (-10, -8, 8)), (T(2, 2), (30, -4, 0)), (T(2, 4), (24, 5, 0)), (T(3, 1), (31, 0, 0)), (T(3, 2), (10, -10, -9)), (T(4, 1), (10, -10, -9)), (T(4, 3), (40, 3, 0)), (T(5, 1), (-40, 3, 0)), (T(5, 3), (-16, 26, 0)), (T(6), (-20, 28, 0)),
    (T(7, 2), (0, 22, 0)), (T(8), (-14, 22, 0)), (T(8, 1.8), (8, 22, 0)), (T(8, 2.4), (8, 22, 0)), (T(8, 3), (-8, 32, 0)), (T(8, 4), (-10, 14, 0)), (T(10), (-18, 22, 0)), (T(11), (4, 20, 0)), (T(13), (-20, 22, 0)), (T(14, 3), (-30, 12, 0)), (T(15, 1), (26, 18, 0)), (T(16, 3), (-10, 14, 0)),
    (T(17, 2), (0, 18, 0)), (T(20, 3), (0, 26, 0)), (T(20, 4), (-42, 0, 0)), (T(21, 1), (-42, 0, 0)), (T(21, 2), (-16, -12, 10)), (T(21, 4), (10, 4, 0)), (T(22, 1), (38, 0, 0)), (T(22, 2), (12, -14, -11)), (T(23, 3), (12, -14, -11)), (T(24, 1), (-32, 22, 0)), (T(24, 2), (-32, 22, 0)), (T(24, 3), (32, 22, 0)),
    (T(25, 1), (-34, 12, 0)), (T(27), (-14, 16, 0)), (T(28, 3), (36, 16, 0)), (T(29, 2), (0, 16, 0)), (T(34, 3), (0, 10, 0)), (T(38, 3), (0, 6, 0)), (T(39, 3), (0, -8, 0)), (T(41, 3), (0, 14, 0)), (T(42, 2), (0, 14, 0)), (T(43, 4), (0, -12, 0)), (T(45, 3), (0, -12, 0)), (T(46, 1), (24, 4, 0)), (T(46, 3), (-18, 6, 0)), (T(47, 1), (0, 2, 0)),
)  # fmt: skip
# his head repeats the lamps: first by accident, at the end with the whole body
ECHO = track((T(31), 0), (T(31, 3), 7), (T(34, 1), 11), (T(34, 3), 0), (T(45), 0), (T(45, 3), 7), (T(46, 1), 7), (T(46, 2), 0), (T(46, 3), 0), (T(47, 2), 9), (T(50), 14))  # fmt: skip
SWAY = track((T(47, 2), 0), (T(48, 3), 12), (T(50), 21), (T(52), 21))
THEY = track(
    (T(46, 3), 0), (T(48), 1)
)  # at the end the big green lamp in front of him begins alone, the other lamps join it
# each arm: (up to the front, away from the body)
WEST = track((T(1), (12, 8)), (T(1, 4), (34, 26)), (T(2, 4), (14, 8)), (T(3, 2), (30, 24)), (T(5), (6, 6)), (T(8, 3), (6, 6)), (T(8, 4), (46, 10)), (T(9, 3), (88, 24)), (T(10, 1), (74, 6)), (T(15), (76, 14)), (T(20), (72, 12)), (T(21, 1), (72, 12)), (T(21, 2), (110, 36)), (T(21, 4), (74, 20)), (T(22, 2), (48, 34)), (T(23, 3), (48, 34)), (T(24, 4), (84, 44)), (T(25, 2), (96, 46)), (T(27), (78, 18)), (T(34), (78, 18)), (T(35, 3), (92, 24)), (T(39, 3), (100, 28)), (T(41, 1), (74, 12)), (T(41, 3), (84, -14)), (T(42, 2), (84, -14)), (T(43, 1), (4, 4)))  # fmt: skip
EAST = track((T(1), (10, 8)), (T(1, 4), (26, 20)), (T(2, 4), (12, 8)), (T(3, 2), (40, 30)), (T(5), (6, 6)), (T(15, 2), (6, 6)), (T(15, 4), (60, 20)), (T(16, 2), (82, 18)), (T(20), (74, 12)), (T(21, 1), (74, 12)), (T(21, 2), (50, 24)), (T(22, 1), (60, 18)), (T(22, 2), (112, 40)), (T(23, 3), (112, 40)), (T(24, 4), (84, 44)), (T(26), (74, 18)), (T(28, 1), (74, 18)), (T(28, 3), (98, 46)), (T(30), (78, 18)), (T(34), (78, 18)), (T(35, 3), (92, 24)), (T(39, 3), (100, 28)), (T(41, 1), (74, 12)), (T(41, 3), (84, -14)), (T(42, 2), (84, -14)), (T(43, 1), (4, 4)))  # fmt: skip
LEAD = {  # how wide each hand shows the rhythm, one beat before the lamps
    "l": track((T(10), 0), (T(10, 3), 16), (T(21), 16), (T(21, 1), 0), (T(25), 0), (T(26), 18), (T(36), 20), (T(37), 32), (T(40), 32), (T(41, 2), 0)),
    "p": track((T(16), 0), (T(16, 3), 16), (T(21), 16), (T(21, 1), 0), (T(25), 0), (T(26), 14), (T(28), 14), (T(28, 2), 0), (T(29, 1), 18), (T(36), 20), (T(37), 32), (T(40), 32), (T(41, 2), 0)),
}  # fmt: skip


def body(frame):
    front, side = BODY(frame)
    return front, side + SWAY(frame) * together(bar(frame), 0.12), FRONT


def head(frame):
    turn, down, side = HEAD(frame)
    return down, side + ECHO(frame) * together(bar(frame), 0.3 if frame < 60 * 42 else 0.1), turn  # fmt: skip


def arm(side, frame):
    """A hanging arm goes away round y, a lifted arm goes away round z."""
    way = 1 if side == "p" else -1
    up, away = (EAST if side == "p" else WEST)(frame)
    a = np.radians(up)
    lead = LEAD[side](frame) * together(bar(frame) + 0.25) - 0.8 * SWAY(frame) * together(bar(frame), 0.3)  # fmt: skip
    return -up, -(way * away + lead) * np.cos(a), (way * away + lead) * np.sin(a)


def palm(side, frame):
    way = 1 if side == "p" else -1
    stop = track((T(41, 1), 0), (T(41, 3), 60), (T(42, 2), 60), (T(43), 0))(frame)
    return 0, 0, 1.2 * LEAD[side](frame) * together(bar(frame) + 0.1) - way * stop


def stage(last, now, shot):
    swiat_gaj.figure()
    swiat_gaj.mood()
    for n in range(6):
        z.move_part(f"swiat_gaj_lampa_{n}_wahadlo", last, rot=now(lambda i, n=n: (0, -lamp(n, i), 0)))  # fmt: skip
    o.giant(blaszak, last, PLACE, -90, SIZE, down=now(LOW))
    z.move_part("blaszak_tulow", last, rot=now(body))
    z.move_part("blaszak_glowa", last, rot=now(head))
    for side in "lp":
        z.move_part(f"blaszak_ramie_{side}", last, rot=now(lambda i, side=side: arm(side, i)))  # fmt: skip
        z.move_part(f"blaszak_dlon_{side}", last, rot=now(lambda i, side=side: palm(side, i)))  # fmt: skip
    z.move_part("blaszak_linka", last, rot=now(lambda i: (0.4 * BODY(i - 12)[0], 25 * np.sin(i / 21), 0)))  # fmt: skip
    k.lamp("face", (-12, 4, 44), (7, 41, 28), 42000, "#FFE2B4", 10)
    k.lamp("edge", (34, 62, 46), (7, 43, 26), 60000, "#9CC4E0", 10)
    return z.LOOK


FIRST = [
    (0, (-20, -50, 6), (1, 28, 19), 35)
]  # the first and the last picture have the same place
CAMERAS = {
    "gaj_i_dwa_uniki": FIRST,
    "co_tu_sie_dzieje": [(0, (-7, 26, 29), (7.5, 43, 31.5), 42)],
    "przypadkowa_para": [(0, (-3, -10, 13), (-1, 21, 14.5), 35), (7, (-3, -8, 13), (-1, 21, 14.5), 35)],
    "pierwszy_gest": [(0, (-15, 6, 21), (0, 36, 23), 30), (11, (-14, 8, 21), (0, 36, 23), 30)],
    "dwie_sluchaja": [(0, (-15, -8, 20), (1, 30, 20), 34)],
    "jeszcze_dwie": [(0, (24, -8, 15), (5, 34, 21), 32), (7, (22, -6, 15), (5, 34, 21), 32)],
    "cztery_glosy": [(0, (5, -14, 3), (4, 31, 19), 24), (11, (5, -9, 4), (4, 31, 19), 24)],
    "za_plecami_gestu": [(0, (-15, 25, 26), (5, 40, 27), 28)],
    "miedzy_dwiema_kulami": [(0, (19, 25, 27), (6, 41, 30), 30)],
    "utracony_rytm": [(0, (8, -24, 8), (4, 30, 20), 35), (7, (8, -28, 8), (4, 30, 20), 35)],
    "prawa_bierze_zielona": [(0, (-22, 0, 9), (-4, 35, 20), 32), (11, (-20, 1, 9), (-2, 35, 20), 32)],
    "lewa_bierze_bursztyn": [(0, (20, -16, 12), (5, 32, 19), 28), (7, (17, -16, 12), (5, 32, 19), 28)],
    "glowa_powtarza": [(0, (5.5, 24, 27), (7.5, 43, 31.5), 40)],
    "przylapany": [(0, (-19, -8, 22), (7, 37, 22), 35), (11, (-17, -5, 22), (7, 37, 23), 35)],
    "wielki_koncert": [(0, (-3, -23, 2), (4, 30, 20), 24), (11, (-3, -23, 7), (4, 30, 20), 24)],
    "ostatni_znak": [(0, (-15, -4, 24), (7, 38, 25), 36)],
    "triumf": [(0, (-18, -34, 6), (2, 36, 20), 35)],
    "teraz_one": FIRST,
    "sam_wahadlem": [(0, (-15, -14, 12), (4, 36, 22), 32), (15, (-13, -7, 12), (5, 36, 22), 32)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
