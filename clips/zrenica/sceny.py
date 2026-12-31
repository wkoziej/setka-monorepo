# ABOUTME: The film "Źrenica": a skull as high as a mountain watches the hero on the path; at the end the hero watches the skull, and the skull winks.
# ABOUTME: One timeline for all shots: tracks of the pupils and of the hero, with a thick tree that can hide him.
import olbrzym as o  # opens the way to the library
import numpy as np

import ciag
import czaszka
import fabula
import forma as f
import kit as k
import las
import powieka
import scena as z
import swiat_sciezka

T, track = ciag.tick, ciag.track
SIZE, PLACE = (
    140 / 13,
    (0, 175, -4),
)  # the skull is 140 m high and stands behind the end of the path
EYE = (-19, 142, 68)  # the left eye, the other one is behind the trees
TREE = (-11.0, 24.0)  # the tree that hides the hero

# --- the pupils: to the right of the picture and down, in degrees ---
LOOK = track(
    (T(1, 3), (0, 1)), (T(3, 2), (11, 3)), (T(6, 3), (11, 3)), (T(9), (3, 4)), (T(11, 1), (3, 4)), (T(12, 2), (-5, 5)),
    (T(14, 4), (-5, 5)), (T(16, 1), (-1, 4)), (T(17, 1), (-10, 5)), (T(21, 2), (-10, 5)), (T(22, 2), (-7, 6)), (T(26, 1), (-7, 6)), (T(27, 3), (-11, 6)),
    (T(29, 2), (-11, 6)), (T(30, 1), (-4, 6)), (T(30, 3), (-4, 6)), (T(31, 3), (-13, 5)), (T(35, 1), (-13, 5)), (T(36, 1), (9, 5)), (T(36, 3), (9, 5)), (T(37, 2), (0, 6)),
    (T(38, 1), (0, 6)), (T(39, 2), (-12, 3)), (T(43, 1), (-12, 3)), (T(44, 1), (-15, 1)), (T(45, 4), (-15, 1)), (T(47), (2, 5)), (T(49, 1), (2, 5)), (T(49, 3), (-11, 5)),
)  # fmt: skip
# size of the pupil: wide when it finds him, narrow when it has lost him; the lid of the left eye: a question, then a wink
PUPIL = track((T(11), 1), (T(16, 1), 1), (T(17, 1), 1.45), (T(18), 1.2), (T(29, 1), 1.3), (T(29, 4), 0.6), (T(38), 0.6), (T(44), 1), (T(49, 3), 1), (T(49, 4), 1.5))  # fmt: skip
LID = track((T(35, 2), 0), (T(36), 0.5), (T(37, 2), 0.5), (T(38), 0), (T(50, 2), 0), (T(50, 3), 1), (T(51, 2), 1), (T(51, 3), 0))  # fmt: skip

# --- the hero: x and y ---
WAY = track(
    (T(3), (11.6, -66)), (T(6), (9.2, -42)), (T(8, 4), (6, -31)), (T(9, 4), (4.4, -25)), (T(13, 2), (4.4, -25)), (T(14, 2), (5.6, -21)), (T(14, 3), (5.6, -21)), (T(15, 3), (-1.5, -6)),
    (T(25, 1.5), (-1.5, -6)), (T(26, 4), (-3, 3)), (T(28), (-10.8, 12)), (T(38, 1), (-10.8, 12)), (T(39, 1), (-7.4, 14)), (T(40, 2), (-7.4, 14)), (T(41, 2), (-1.5, 15)),
    (T(43, 3), (-1.5, 15)), (T(44, 2), (-10, 5)), (T(45), (-18, 8.5)), (T(46, 1), (-18, 8.5)), (T(46, 4), (-10.8, 11.5)), (T(47, 1), (-10.8, 11.5)), (T(47, 4), (-7.4, 14)),
)  # fmt: skip
TURN = track(
    (T(4), 97), (T(9), 103), (T(13), 103), (T(14, 2), 84), (T(15), 122), (T(15, 3), 98), (T(25, 2), 98), (T(26, 3), 104), (T(27, 1), 140), (T(27, 3), 135), (T(28, 1), 92),
    (T(38, 1), 92), (T(39), 58), (T(40, 2), 58), (T(41), 30), (T(41, 3), 96), (T(43, 3), 96), (T(43, 4), 200), (T(44, 2), 188), (T(45), 118), (T(46, 1), 118), (T(46, 4), 74), (T(47, 1), 74), (T(47, 4), 58),
)  # fmt: skip
NOD = track(
    (T(4), 14), (T(5), 6), (T(6), 16), (T(8, 4), 10), (T(9, 3), 6), (T(10, 1), -14), (T(12), -8), (T(14, 2), 0), (T(15, 4), -6), (T(17), -10), (T(18, 2), -8), (T(19, 4), -36),
    (T(22), -36), (T(22, 1.6), -44), (T(22, 3), -30), (T(24, 3), -30), (T(25, 2), 8), (T(27, 4), 6), (T(32, 3), 14), (T(33, 3), 14), (T(34, 1), -12), (T(38), -8), (T(39, 2), -28), (T(43, 2), -30), (T(43, 4), 0), (T(44, 4), -28), (T(45, 4), -30), (T(46, 1), 10), (T(47, 1), 10), (T(48), -30),
)  # fmt: skip
YAW = track(
    (T(3), 0), (T(4, 2), 45), (T(5), 40), (T(5, 3), -40), (T(6, 3), -30), (T(7, 2), 0), (T(9, 3), 0), (T(10), 30), (T(10, 3), 30), (T(11), -40), (T(12, 3), -20), (T(13, 2), 0), (T(15, 4), 0), (T(16, 3), 60), (T(17, 3), -50), (T(18, 3), 0), (T(22, 3), 0), (T(22, 3.7), -22), (T(23), 22), (T(23, 1.7), -22), (T(23, 2.4), 0),
    (T(33, 3), 0), (T(34, 1), -35), (T(38), -30), (T(39, 2), 35), (T(40, 2), 40), (T(41, 2), 8), (T(43, 3), 8), (T(43, 4), -60), (T(44, 4), -18), (T(46), -18), (T(46, 3), 0), (T(47, 1), 0), (T(47, 4), 42),
)  # fmt: skip
DUCK = track((T(22), 0), (T(22, 2), 8), (T(24, 3), 8), (T(25), 0), (T(31, 4), 0), (T(32, 3), 7), (T(33, 4), 7), (T(34, 2), 0))  # he makes himself small  # fmt: skip


def height(x, y):
    return float(swiat_sciezka.ground(np.array(x), np.array(y)))


def place(frame):
    """The lowest place below his wheels, so he sinks a little into the moss and never hangs over it."""
    x, y = WAY(frame)
    a = np.radians(TURN(frame))
    return x, y, max(min(height(x + q * np.cos(a), y + q * np.sin(a)) for q in (-3, 0, 3)), 0.0)  # fmt: skip


def trees(shot):
    """The thick tree by the path, and thin ones near the camera of the last picture."""
    bark = k.paint("film_bark", ["#1C1410", "#4A2C1C", "#8A4C28"], scale=0.4, wrinkles=1.0, rough=0.95)  # fmt: skip
    x, y = TREE
    k.add("film_tree", las.trunk((x, y, height(x, y) - 2), 85, 3.9, (-3, 2), 2.0, 0.16, 0.5, 91, 80, 40, 0.8), bark)  # fmt: skip
    if shot == "podgladacz":
        thin = [las.trunk((x, y, height(x, y) - 1), 60, r, (1, 0), 1.6, 0.14, 0.8, s, 40, 14, 0.1) for x, y, r, s in ((-2.6, 31, 0.5, 3), (-4.6, 26, 0.35, 4), (-13.6, 30, 0.6, 5))]  # fmt: skip
        k.add("film_thin", f.gather(thin), bark)


def stage(last, now, shot):
    swiat_sciezka.figure()
    swiat_sciezka.mood()
    # blue glass would look like a clue of the story
    glass = k.obj("swiat_sciezka_szkielka")
    glass.hide_render = glass.hide_viewport = True
    trees(shot)
    z.put(czaszka, PLACE, SIZE, 0)
    # small quick steps, as a real eye makes them
    jump = lambda i: 0.5 * np.sign(np.sin(i / 17)) * (np.sin(i / 7) > 0.6)
    for side in "lp":
        z.move_part(f"czaszka_zrenica_{side}", last, rot=now(lambda i: (LOOK(i)[1], 0, LOOK(i)[0] + jump(i))))  # fmt: skip
        k.move(k.obj(f"czaszka_zrenica_{side}_dol"), "scale", now(lambda i: (PUPIL(i), 1, PUPIL(i))), None, last)  # fmt: skip
    skin = k.paint("film_lid", ["#3A3028", "#7A6A56", "#B8A488"], scale=1.5, wrinkles=1.0, rough=0.95)  # fmt: skip
    powieka.lid("film_lid", k.obj("czaszka_oko_l"), (0.96, 0.78, 0.5), skin, last, now(LID))  # fmt: skip
    hero = z.driver(last, now(lambda i: WAY(i)), now(TURN))
    hero.animation_data_clear()
    k.act(hero, last, loc=now(place), rot=now(lambda i: (0, DUCK(i), TURN(i))))
    k.act(k.obj("gaze"), last, rot=now(lambda i: (0, NOD(i), YAW(i))))
    k.lamp("path", (22, -34, 30), (-2, 6, 2), 13000, "#FFE0C0", 12)
    k.lamp("eye", (-34, 96, 88), EYE, 60000, "#FFF0DC", 5)
    return z.LOOK


CAMERAS = {
    "ktos_patrzy": [(0, (5, -50, 6), (-20.5, 130, 70.5), 190), (11, (5, -50, 6), (-19.5, 130, 70.5), 220)],
    "nieswiadomy": [(0, (27, -32, 24), (10.5, -56, 3), 40), (7, (23, -36, 18), (9, -42, 4), 40)],
    "prowadzenie": [(0, (10.5, -70, 3.4), (-3, 0, 16.5), 36)],
    "pierwszy_niepokoj": [(0, (26, -30, 7.5), (5.5, -28, 5), 48), (5, (19, -27, 6.6), (4.4, -25, 5.6), 58)],
    "spoznione_oko": [(0, (1, -46, 6), (-19, 130, 69.5), 210)],
    "pierwsza_proba": [(0, (11, -39, 2.2), (4.6, -23, 4), 24), (3, (11, -37, 2.2), (5, -20, 4), 24), (11, (3.5, -22, 2.2), (-1.5, -5, 4.6), 24)],
    "jestes_tam": [(0, (6, -42, 7), (-19, 130, 69), 170), (4, (3, -42, 7), (-19, 130, 69), 230)],
    "spojrzenie_w_gore": [(0, (3.4, -20, 2.4), (-2, -5, 4.6), 22), (3, (3.4, -20, 2.4), (-2, -5, 4.6), 22), (10, (3.4, -21, 2.4), (-6, 60, 29), 22)],
    "przylapany": [(0, (1.2, -15, 2.4), (-20, 85, 38.5), 50)],
    "zamarl": [(0, (3.4, 9, 6.6), (-1.6, -5.6, 5.6), 42), (7, (2.4, 6, 6.6), (-1.6, -5.6, 5.8), 42)],
    "ucieczka": [(0, (-1, 9, 1.6), (-1.5, -6, 4), 19), (2, (-1, 9, 1.6), (-1.5, -6, 4), 19), (8, (-3, 17, 2.2), (-8, 7, 4), 19)],
    "za_pniem": [(0, (-17, 112, 62), (-5.5, 7, 3), 62)],
    "zgubilem": [(0, (-14, 84, 52), (-19.4, 142, 67.5), 62)],
    "bezpiecznie": [(0, (-33, -8, 7), (-11, 12.5, 5), 40), (7, (-31, -6, 7), (-10.5, 12.5, 5.4), 40)],
    "szukanie": [(0, (-3.4, -2, 6.5), (-17.6, 142, 67), 150)],
    "wygladanie": [(0, (3, 2, 6.6), (-9, 13, 6), 56), (7, (4, 5, 6.6), (-8, 14, 6), 56)],
    "nie_patrzy": [(0, (6, -9, 1.8), (-8, 40, 19), 28)],
    "teraz_ja": [(0, (-3, -24, 3), (-10, 40, 21), 32), (9, (-14, -24, 4), (-15, 40, 21), 32)],
    "podgladacz": [(0, (5, 46, 9), (-8.2, 14, 6), 74), (6, (5, 46, 9), (-8.2, 14, 6), 74), (11, (4, 42, 8.6), (-7.7, 13.6, 6.4), 120)],
    "mrugniecie": [(0, (5, -50, 6), (-19.5, 130, 70.5), 190), (11, (5, -50, 6), (-19.5, 130, 70.5), 200)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
