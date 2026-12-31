# ABOUTME: The film "Przejście dla pieszych": a giant who wants to cross the road lets three boilers pass below his fist.
# ABOUTME: One timeline for all shots. u is across the road to the far side, v along it to the trees; road() turns them into the world.
import olbrzym as o  # opens the way to the library
from types import SimpleNamespace
import numpy as np

import ciag
import fabula
import kit as k
import kociol
import kolos
import przegub
import rozklad
import scena as z
import swiat_szosa

T, track, steady = ciag.tick, ciag.track, ciag.steady
TURN = 97.125  # direction of the road (+v) here, in degrees
CROSSING = (3.125, -20.0)  # the middle of the road where he crosses
SIZE = 6.276  # the giant is 45 m high
BOILER = 0.42  # the boiler is 2.8 m high and passes below the fist
START = -3.4  # u of the fist before the step
FIST = 1.35  # from the root of the giant to the middle of his fist


def road(u, v, height=0.0):
    a = np.radians(TURN)
    return (CROSSING[0] + u * np.sin(a) + v * np.cos(a), CROSSING[1] - u * np.cos(a) + v * np.sin(a), height)  # fmt: skip


FRAMES = 45 * rozklad.BAR  # length of the story

# --- the giant: metres of the world ---
BODY = track((T(1), 0), (T(2, 2), 0.25), (T(5, 4), 0), (T(9), -0.25), (T(14, 3), 1.1), (T(16, 3), -0.7), (T(19, 3), -0.9), (T(22, 3), 0), (T(26, 3), 0.5), (T(28, 3), 1.5), (T(35), 1.8), (T(38, 3), 3.4))  # fmt: skip
DOWN = track((T(1), 0), (T(2, 2), 0.2), (T(5, 4), 0.4), (T(10), 0.4), (T(13, 3), 0.4), (T(14, 3), 0.7), (T(16, 3), 0.8), (T(19, 3), 1.7), (T(22, 3), 0.5), (T(26, 3), 0.35), (T(28, 3), 0.4), (T(35), 0.8), (T(36, 3), 0.8), (T(38, 3), 1.2), (T(39, 3), 1.4))  # fmt: skip
# u of the fist and the height of its sole
REACH = track((T(9, 2), START), (T(9, 4), -2.1), (T(10), -1.45), (T(13, 3), -1.45), (T(14, 3), -0.4), (T(16), -1.5), (T(16, 3), -2.1), (T(18, 4), -1.6), (T(19, 3), -1.45), (T(22, 3), -1.45), (T(24, 2), -0.8), (T(27, 4), -0.8), (T(28, 3), 0), (T(35, 3), 0), (T(36, 3), 1.6), (T(37, 3), 3.4))  # fmt: skip
LIFT = track((T(9, 2), 0), (T(9, 4), 3.6), (T(10), 3.8), (T(13, 3), 3.8), (T(14, 3), 2.9), (T(16), 3.4), (T(16, 3), 3.4), (T(18, 4), 2.8), (T(19, 3), 1.9), (T(20, 3), 1.9), (T(22, 3), 3.8), (T(27, 4), 3.9), (T(28, 3), 3.8), (T(32), 3.7), (T(34, 3), 3.45), (T(35), 3.35), (T(35, 3), 3.5), (T(36, 3), 3.5), (T(37, 3), 2.3), (T(38, 3), 0))  # fmt: skip
UNFOLD = track((T(4), 0), (T(4, 4), 1))  # the second leg turns down,
SLIDE = track((T(5), 0), (T(5, 4), 1))  # then its foot slides out to the ground
# turn of the box to +v and its bow to +u, in degrees
BOX = track((T(1), (0, 0)), (T(2, 2), (0, 7)), (T(6), (0, 6)), (T(6, 2), (34, 5)), (T(6, 4), (32, 5)), (T(9), (20, -5)), (T(13), (0, 0)), (T(14, 3), (0, 6)), (T(15, 3), (35, 5)), (T(16, 3), (20, -12)), (T(19, 3), (12, -16)), (T(21, 3), (8, 4)), (T(23), (28, 8)), (T(26, 3), (0, -3)), (T(28, 3), (0, 6)), (T(31), (-30, 7)), (T(31, 3), (25, 7)), (T(32, 3), (0, 3)), (T(39, 3), (20, 0)))  # fmt: skip
# arms: away from the body, left and right
ARMS = track((T(1), (0, 0)), (T(9), (0, 0)), (T(9, 2), (16, 16)), (T(13, 3), (3, 3)), (T(16, 3), (32, 18)), (T(17, 2), (48, 28)), (T(19, 3), (52, 35)), (T(21), (30, 30)), (T(22, 3), (18, 18)), (T(26), (5, 5)), (T(32, 3), (42, 42)), (T(39, 3), (26, 26)), (T(40, 3), (22, 22)))  # fmt: skip
SWING = track((T(14), 0), (T(16), 0), (T(19, 3), -12), (T(21), 25), (T(22, 3), 8), (T(26), 0), (T(32, 3), 12), (T(40, 3), 5))  # fmt: skip
ELBOW = track((T(1), 0), (T(9, 3), 8), (T(14), 0), (T(17, 3), 18), (T(19, 4), 25), (T(21, 3), 10), (T(26), 0), (T(32, 4), 15), (T(40, 3), 8))  # fmt: skip
DECK = track(
    (T(38, 3), 0), (T(40, 2), 1)
)  # at the end the arms become the deck of the bridge
HAND = track((T(14), 0), (T(17, 3), -8), (T(19, 4), 8), (T(21, 3), -6), (T(22, 4), 0), (T(34, 3), 0), (T(35), 5), (T(35, 4), 0))  # fmt: skip

# --- the boilers: v along the road, with an even speed ---
FIRST = steady((T(1), 64), (T(6), 32), (T(9), 10), (T(10, 3), 0), (T(11), -4), (T(18), -50))  # fmt: skip
# the second one brakes at the low fist, backs away and creeps on when the fist is up again
SECOND = steady((T(11), 64), (T(15), 38), (T(18), 18), (T(19), 11), (T(19, 4), 6), (T(20, 2), 9.5), (T(23, 2), 9.5), (T(24), 7), (T(30), 7), (T(31), 6.4), (T(32), 5), (T(34, 3), 0), (T(36), -6), (T(44, 4), -40))  # fmt: skip
THIRD = steady((T(25), -50), (T(29), -29), (T(31), -18), (T(34, 3), 0), (T(36), 8), (T(44, 4), 52))  # fmt: skip
# tag, u, way, direction, the bars in which it is on the road
BOILERS = (("_a", -1.45, FIRST, -1, (1, 19)), ("_b", -1.45, SECOND, -1, (15, 45)), ("_c", 1.45, THIRD, 1, (25, 45)))  # fmt: skip
# the traffic below the bridge: a line of boilers behind the second one, because the fist stands on the other lane
GAP = 8.5
QUEUE = [(f"_b{n}", -1.45, lambda i, n=n: SECOND(i) + GAP * n, -1, (41, 45)) for n in range(1, 10)]  # fmt: skip


# rest turns of the second leg in the model, in degrees
REST = dict(zip(kolos.LEGS["tyl"].parts, (np.array(kolos.FOLDED, float), np.zeros(3), np.zeros(3)), strict=True))  # fmt: skip
# the giant for olbrzym: it walks only the fist leg, the film moves the second one
FISTED = SimpleNamespace(__name__="kolos", figure=kolos.figure, LEGS={"przod": kolos.LEGS["przod"]})  # fmt: skip


def walk(last, now):
    """The fist leg walks as in all films; the second leg unfolds first and then stands."""
    body, down, unfold, slide = now(BODY), now(DOWN), now(UNFOLD), now(SLIDE)
    feet = {"przod": now(lambda i: (REACH(i) - START, LIFT(i)))}
    o.giant(
        FISTED, last, road(START - FIST, 0, 0.02), TURN - 90, SIZE, body, feet, down
    )
    legal, leg = o.GAIT["kolos"][1], kolos.LEGS["tyl"]
    goals = [legal.check(ciag.reach(0, 0, body(i), down(i), SIZE), f"kolos tyl frame {i}") for i in range(1, last + 1)]  # fmt: skip
    rows = [przegub.step(leg, *goal) for goal in goals]
    for part in leg.parts:
        folded = REST[part]
        k.act(k.obj(part), last, rot=lambda i, part=part, folded=folded: tuple(folded + unfold(i) * np.array(rows[i - 1][part])))  # fmt: skip
    z.move_part("kolos_stopa_tyl_kostka", last, loc=lambda i: (0, 0, -kolos.SLIDE * slide(i)))  # fmt: skip


def pose(last, now):
    z.move_part("kolos_tulow", last, rot=now(lambda i: (BOX(i)[1], 0, BOX(i)[0] - 20)))
    for side, n, out in (("l", 0, 1), ("p", 1, -1)):
        z.move_part(f"kolos_ramie_{side}", last, rot=now(lambda i, n=n, out=out: (-SWING(i) * (1 - DECK(i)) - 86 * out * DECK(i), out * ARMS(i)[n] * (1 - DECK(i)), 0)))  # fmt: skip
        z.move_part(f"kolos_przedramie_{side}", last, rot=now(lambda i: (-ELBOW(i) * (1 - DECK(i)), 0, 0)))  # fmt: skip
        z.move_part(f"kolos_dlon_{side}", last, rot=now(lambda i: (HAND(i), 0, 0)))


def boiler(last, now, tag, u, way, ahead):
    """ahead: 1 drives to +v, -1 to -v. The front of the model is at -26 degrees from -y."""
    heading = TURN if ahead > 0 else TURN + 180
    root = z.put(kociol, road(u, 0, 0.18), BOILER, heading + 116)
    z.rename(root, tag)
    k.act(root, last, loc=now(lambda i: road(u, way(i), 0.18)))
    # the way that the wheels have rolled since the start of the film
    rolled = np.cumsum(np.abs(np.diff([way(i) for i in range(1, FRAMES + 2)], prepend=way(1))))  # fmt: skip
    turn = now(lambda i: np.degrees(rolled[int(i) - 1]) / (0.4 * BOILER) % 360)
    for n in range(4):
        z.move_part(f"kociol_kolo_{n}{tag}", last, rot=lambda i: (turn(i), 0, 0))


def stage(last, now, shot):
    first = now(lambda i: i)(1)
    swiat_szosa.figure()
    swiat_szosa.mood()
    k.obj("low").location = (
        34,
        -84,
        14,
    )  # its place in the world is just beside his hand
    walk(last, now)
    pose(last, now)
    for tag, u, way, ahead, (start, end) in (*BOILERS, *QUEUE):
        if 60 * (start - 1) < first < 60 * (end - 1) + 1:
            boiler(last, now, tag, u, way, ahead)
    k.lamp("front", (60, -70, 50), (0, -20, 15), 30000, "#FFD8B0", 16)
    k.lamp("line", road(14, -40, 22), road(-1.5, -10, 1), 14000, "#FFE0B8", 8)
    return z.LOOK


CAMERAS = {
    "dwa_brzegi": [(0, (41, -78, 25), (2, -15, 18), 24), (8, (39, -75, 24.5), (2, -15, 18), 24)],
    "miejsce_na_krok": [(0, (22, -46, 12), (3, -20, 2), 40)],
    "druga_noga": [(0, (-20, -55, 8), (-4, -19, 12), 35), (8, (-20, -55, 8), (-4, -19, 7), 35)],
    "cos_nadjezdza": [(0, (45, -29, 37), (4, -20, 34), 45)],
    "pierwszy_kociol": [(0, (13, -45, 3.5), (-1, -4, 2.5), 70), (8, (13, -45, 2), (-1, -4, 2.5), 70)],
    "prosze_jechac": [(0, (24, -53, 9), (2, -20, 8), 35), (8, (26, -56, 9.5), (2, -20, 8), 35)],
    "swiatlo_pod_piescia": [(0, (8, -46, 1), (2, -16, 2), 70)],
    "wracamy_do_kroku": [(0, (38, -69, 19), (2, -20, 22), 24), (8, (42, -68.5, 19), (6, -19.5, 22), 24)],
    "jeszcze_jeden": [(0, (30, -62, 12), (0, -10, 18), 26), (3, (30, -62, 12), (0, -12, 19), 26), (8, (30, -62, 12), (0, -18, 24), 26)],
    "punkt_podparcia": [(0, (5, -53, 5), (-3, -20, 11), 45), (4, (5, -53, 5), (-3, -20, 7), 45)],
    "za_nisko": [(0, (13, -44, 2), (0, -12, 2.5), 65), (8, (12.5, -42, 2), (0, -12, 2.5), 65)],
    "przeciwwaga": [(0, (34, -73, 17), (1, -20, 25), 22)],
    "czeka": [(0, (19, -48, 10), (0, -10, 3), 70), (5, (19, -48, 10), (1, -16, 3), 70)],
    "droga_wolna": [(0, (12, -52, 7), (5, -17, 4), 40)],
    "udalo_sie": [(0, (30, -65, 9), (2, -20, 23), 22), (8, (27, -60.5, 9), (2, -20, 28), 22)],
    "z_przeciwka": [(0, (13, -61, 6), (2, -17, 3), 50), (8, (12, -55, 6), (2, -12, 3), 50)],
    "obaj_naraz": [(0, (26, -55, 16), (2, -20, 30), 30), (3, (26, -55, 16), (2, -20, 30), 30), (7, (26, -55, 16), (2, -18, 9), 35)],
    "ostatnie_pol_metra": [(0, (9, -44, 1.3), (3, -20, 2.4), 85)],
    "szerzej": [(0, (23, -57, 6), (3, -20, 8), 35), (12, (28, -56.5, 6), (8, -19.5, 8), 35)],
    "nie_ruszac_sie": [(0, (33, -52, 30), (3, -20, 32), 32)],
    "wiadukt": [(0, road(-27, -48, 13), road(-1, -4, 19), 21), (8, road(-37, -66, 16), road(-1, -4, 21), 21)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
