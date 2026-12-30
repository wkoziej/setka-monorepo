# ABOUTME: The film "W tę samą stronę": a flying log believes that its drill turns the whirlwind at the end of the road.
# ABOUTME: One timeline for all shots: tracks of the log and the snail, speeds of the drill and the funnel.
import olbrzym as o  # opens the way to the library
import numpy as np

import ciag
import fabula
import forma as f
import kit as k
import mechanika as m
import rozklad
import ryjec
import scena as z
import swiat_traba

T, track = ciag.tick, ciag.track
SIZE = 38 / 10.47  # the log is 38 m high
AXIS = swiat_traba.FUNNEL

# --- the log: x and y of its root ---
WAY = track(
    (T(3), (12, 87)), (T(5, 3), (20, 99)), (T(6, 3), (20, 99)), (T(7, 2), (17, 94)), (T(9, 4), (17, 94)), (T(10, 4), (20, 99)), (T(19), (20, 99)), (T(20), (24, 105)),
    (T(25, 3), (24, 105)), (T(27, 3), (18, 96)), (T(44), (18, 96)), (T(45), (16, 91)), (T(46, 3), (12, 82)), (T(49), (5, 66)),
)  # fmt: skip
TURN = track((T(42, 3), 100), (T(43), 35), (T(43, 4), -80))
# its columns do not walk, so it floats while it moves
FLOAT = track(
    (T(2, 4), 0), (T(3), 2), (T(7, 2), 2), (T(8), 0), (T(9, 3), 0), (T(9, 4), 2), (T(10, 4), 2), (T(11, 2), 0), (T(18, 4), 0), (T(19), 2), (T(20), 2), (T(20, 3), 0),
    (T(25, 2), 0), (T(25, 3), 2), (T(27, 3), 2), (T(28, 2), 0), (T(42, 2), 0), (T(42, 3), 2),
)  # fmt: skip
# body: up and roll to the left, in degrees
BODY = track(
    (T(3), (0, 0)), (T(5, 3), (-7, 0)), (T(6, 3), (-7, 0)), (T(7), (9, -3)), (T(8, 3), (5, 0)), (T(9, 4), (5, 0)), (T(10, 3), (-5, 0)), (T(12, 2), (-5, 0)), (T(12, 3), (-2, 0)),
    (T(13, 2), (-5, 0)), (T(16, 4), (-5, 0)), (T(17, 3), (1, 0)), (T(18, 4), (-4, 0)), (T(20, 2), (-8, 0)), (T(20, 3), (-4, 0)), (T(21, 2), (-8, 0)), (T(25, 2), (-8, 0)),
    (T(25, 4), (11, -4)), (T(27, 2), (8, 0)), (T(30), (4, 0)), (T(32, 2), (0, 0)), (T(38, 4), (0, 0)), (T(39, 3), (10, 0)), (T(41, 4), (10, 0)), (T(43, 2), (4, -5)), (T(44), (5, 0)),
)  # fmt: skip
# face: up, to the left, roll to the left
FACE = track(
    (T(1), (-12, -8, 0)), (T(2, 2), (0, 0, 0)), (T(4), (-5, 0, 0)), (T(5, 3), (-15, 0, 4)), (T(6, 3), (-15, 0, 4)), (T(7), (16, -5, -5)), (T(8), (12, -5, -5)), (T(8, 3), (-15, 0, 0)),
    (T(9, 3), (-8, 0, 7)), (T(10), (5, 0, 0)), (T(10, 4), (-9, 0, 0)), (T(11, 3), (-11, 0, 0)), (T(12, 2), (-11, 0, 0)), (T(12, 3), (-7, 0, 0)), (T(13, 2), (-10, 0, 0)),
    (T(14, 2), (-10, 0, 8)), (T(16, 4), (-10, 0, 8)), (T(17, 2), (8, 0, 0)), (T(18, 4), (-8, 0, 0)), (T(19, 4), (-12, 0, 0)), (T(20, 3), (-8, 0, 0)), (T(21, 2), (-12, 0, 0)),
    (T(24, 4), (-12, 0, 0)), (T(25), (-27, -4, 0)), (T(25, 3), (-27, -4, 0)), (T(26), (6, -4, -6)), (T(27, 3), (-25, -4, 0)), (T(29, 4), (-25, -4, 0)), (T(30, 2), (-8, 0, 0)),
    (T(31), (-8, 0, 12)), (T(31, 3), (-8, 0, 12)), (T(32, 2), (-8, 0, 0)), (T(35, 4), (-8, 0, 0)), (T(36, 3), (0, 0, 0)), (T(38, 4), (0, 0, 0)), (T(39, 3), (14, 0, 0)),
    (T(40, 4), (14, 0, 0)), (T(41), (-10, 0, 0)), (T(41, 4), (-10, 0, 0)), (T(42), (8, -24, 0)), (T(43), (6, -15, 0)), (T(43, 4), (8, 0, 0)),
)  # fmt: skip


# --- the drill and the funnel: degrees in a beat ---
def speed(*keys):
    """Speed in each frame of the film, straight between the keys."""
    beats, values = zip(*keys, strict=True)
    n = 51 * rozklad.BAR  # the whole story
    return np.interp(np.arange(n) / rozklad.BEAT, beats, values)


def angle(speeds):
    """The sum of the speed, as a function of the frame of the film."""
    turned = np.cumsum(speeds) / rozklad.BEAT
    return lambda frame: turned[int(frame) - 1]


DRILL_SPEED = speed((T(12, 2), 0), (T(12, 3), 240), (T(13), 300), (T(15), 300), (T(15, 2), 0), (T(20, 2), 0), (T(20, 3), 360), (T(21), 420), (T(26), 420), (T(26, 2), 0))  # fmt: skip
FUNNEL_SPEED = speed(
    (T(5, 4), 12), (T(6), 18), (T(6, 2), 42), (T(7), 30), (T(7, 4), 0), (T(12, 3), 0), (T(12, 4), 24), (T(13, 2), 30), (T(15, 2), 30), (T(15, 3), 0), (T(20), 0), (T(20, 2), 18),
    (T(21), 36), (T(22, 3), 48), (T(25, 4), 48), (T(26), 42), (T(26, 3), 18), (T(27), 0), (T(46, 3), 0), (T(46, 4), 32), (T(47), 48),
)  # fmt: skip
DRILL, FUNNEL = angle(DRILL_SPEED), angle(FUNNEL_SPEED)

# --- the snail: it stays on the road, so its y gives its x ---
ROAD_Y, ROAD_X = [q[1] for q in swiat_traba.LINE], [q[0] for q in swiat_traba.LINE]
SNAIL = track(
    (T(1), 131), (T(7), 145.5), (T(18), 145.5), (T(23, 4), 165), (T(24, 2), 165), (T(26), 159.4), (T(35), 120.5), (T(45), 120.5), (T(50), 96),
)  # fmt: skip
HEADING = track((T(3), 56), (T(5), 54), (T(29), 54), (T(33), 56))
# head of the rider: up and to the side
HEAD = track(
    (T(1), (0, 0)), (T(5, 4), (12, 0)), (T(6, 3), (35, 0)), (T(7, 3), (26, 0)), (T(16), (12, 0)), (T(18), (0, 0)), (T(22, 3), (12, 0)), (T(23, 4), (40, 0)), (T(24, 2), (30, 45)),
    (T(25, 2), (5, 140)), (T(29), (5, 140)), (T(33), (5, 105)), (T(34), (0, 70)), (T(35), (10, 0)),
)  # fmt: skip

# --- what shows that the funnel turns: a pale spiral on it, and scraps that it lifts from the earth ---
# the scraps settle a moment after the funnel
POWER = np.clip(np.convolve(FUNNEL_SPEED, np.ones(20) / 20)[: len(FUNNEL_SPEED)] / 42, 0, 1)  # fmt: skip


def spiral():
    """The same spiral as on the drill, but on the whirlwind."""
    height = np.linspace(1, 84, 260)
    radius = np.interp(height, (0, 3, 9, 18, 32, 48, 62, 76, 90), (46, 34, 24, 20, 19, 21, 28, 44, 76)) * 1.02  # fmt: skip
    sand = k.paint("spiral", ["#7A5638", "#B08658", "#D8B484"], scale=0.12, wrinkles=0.8, rough=0.95)  # fmt: skip
    for n in range(2):
        a = np.pi * n + 2 * np.pi * height / 17
        path = np.stack([radius * np.cos(a), radius * np.sin(a), height, 0.9 + height / 60], -1)  # fmt: skip
        k.add(f"spiral_{n}", f.tube(path, 520, 8), sand, k.obj("swiat_traba_lej"))


def scraps(last, now):
    """Dry leaves and boards round the foot of the funnel. They lie flat until it turns."""
    rng = np.random.default_rng(5)
    paints = [k.paint(f"scraps_{n}", list(colors), scale=0.8, rough=0.9) for n, colors in enumerate((("#6A1C10", "#A83420", "#D05A34"), ("#8A6A44", "#C4A070", "#E8CC9C"), ("#30241C", "#54402E", "#7A6044")))]  # fmt: skip
    for n, paint in enumerate(paints):
        ring = k.empty(f"scraps_{n}", None, AXIS)
        pieces = []
        for _ in range(260):
            long, a = rng.uniform(0.5, 1.9), rng.uniform(0, 2 * np.pi)
            far, high = rng.uniform(26, 50), 1 + 26 * rng.random() ** 1.8
            piece = f.box((long, 0.45 * long, 0.1), (0, 0, 0))
            for axis in range(3):
                piece = f.turned(piece, rng.uniform(0, 360), axis)
            pieces.append(f.turned(m.moved(piece, (far * (0.75 + high / 60), 0, high)), np.degrees(a), 2))  # fmt: skip
        k.add(f"scraps_{n}_pieces", f.gather(pieces), paint, ring)
        fast = 1.2 + 0.35 * n
        k.act(ring, last, rot=now(lambda i, fast=fast: (0, 0, fast * FUNNEL(i))))
        rise = now(lambda i, n=n: 0.02 + float(POWER[max(int(i) - 1 - 6 * n, 0)]))
        k.move(ring, "scale", lambda i, rise=rise: (1, 1, rise(i)), None, last)


def snail(last, now):
    place = now(lambda i: (float(np.interp(SNAIL(i), ROAD_Y, ROAD_X)), SNAIL(i)))
    hero = z.driver(last, place, now(HEADING))
    hero.animation_data_clear()
    k.act(hero, last, loc=lambda i: (*place(i), 0), rot=now(lambda i: (0, 0, HEADING(i))))  # fmt: skip
    k.act(k.obj("gaze"), last, rot=now(lambda i: (0, -HEAD(i)[0], HEAD(i)[1])))


def ribbon():
    """A red ribbon on the drill: it shows if the drill turns."""
    a = np.linspace(0, 2 * np.pi, 40)
    parts = [f.tube(np.stack([0 * a, 0.4 * np.cos(a), 0.4 * np.sin(a), 0 * a + 0.035], -1), 60, 8)]  # fmt: skip
    for tail in ([(0, 0.4, 0, 0.035), (-0.05, 1.0, 0.3, 0.035), (-0.03, 1.75, 0.05, 0.03)], [(0, 0.4, 0, 0.035), (0.05, 0.9, -0.3, 0.035), (0.07, 1.4, -0.35, 0.03)]):  # fmt: skip
        parts.append(f.tube(tail, 30, 8))
    cloth = f.gather(parts)
    cloth.verts[:, 0] = 2.2 + 5 * cloth.verts[:, 0]  # flat and wide along the drill
    red = k.paint("ribbon", ["#8A1410", "#D02A1C", "#F0583C"], scale=0.8, rough=0.8)
    k.add("ribbon", cloth, red, k.obj("ryjec_wiertlo"))


def log(last, now):
    root = z.put(ryjec, (*WAY(1), 0), SIZE, TURN(1))
    k.act(root, last, loc=now(lambda i: (*WAY(i), FLOAT(i))), rot=now(lambda i: (0, 0, TURN(i))))  # fmt: skip
    # the front of the body and of the face is their x axis
    z.move_part("ryjec_tulow", last, rot=now(lambda i: (-BODY(i)[1], -BODY(i)[0], 0)))
    z.move_part("ryjec_leb", last, rot=now(lambda i: (-FACE(i)[2], -FACE(i)[0], FACE(i)[1])))  # fmt: skip
    z.move_part("ryjec_wiertlo", last, rot=now(lambda i: (DRILL(i), 0, 0)))
    ribbon()
    # the flame is his motor: it is big only when the drill turns
    burn = now(lambda i: 0.35 + 2.4 * float(DRILL_SPEED[int(i) - 1]) / 420)
    k.move(k.obj("ryjec_iskra"), "scale", lambda i: (burn(i),) * 3, None, last)


def stage(last, now, shot):
    swiat_traba.figure()
    swiat_traba.mood()
    z.move_part("swiat_traba_lej", last, rot=now(lambda i: (0, 0, FUNNEL(i))))
    log(last, now)
    snail(last, now)
    spiral()
    scraps(last, now)
    k.lamp("log", (66, 66, 52), (18, 100, 16), 40000, "#FFE0C0", 14)
    k.lamp("base", (104, 128, 40), (68, 170, 4), 60000, "#FFE0C0", 14)
    return z.LOOK


CAMERAS = {
    "koniec_drogi": [(0, (-2, -24, 14), (41, 132, 35), 24), (11, (1, -12, 15), (41, 132, 35), 24)],
    "ciekawski_ryj": [(0, (49, 88, 23), (22, 102, 21), 42), (7, (49, 88, 23), (25, 106, 20), 42)],
    "pyl_na_drodze": [(0, (88, 92, 9), (61, 156, 15), 35)],
    "brak_odwagi": [(0, (60, 96, 27), (25, 105, 21), 50)],
    "dwie_spirale": [(0, (30, 74, 23), (36, 134, 24), 38), (3, (31, 78, 23), (37, 138, 24), 38)],
    "pomysl": [(0, (67, 73, 25), (20, 100, 18), 35), (7, (63.6, 75, 24.5), (20, 100, 18), 35)],
    "pierwszy_rozruch": [(0, (62, 78, 21), (39, 134, 21), 24), (15, (60, 80, 21), (39, 134, 21), 25)],
    "mam_cie": [(0, (104, 70, 30), (32, 115, 18), 35), (3, (104, 70, 30), (32, 115, 18), 35), (7, (104, 70, 30), (43, 131, 13), 35)],
    "druga_proba": [(0, (60, 84, 17), (40, 134, 20), 24), (11, (56, 88, 17), (41, 134, 20), 24)],
    "za_blisko": [(0, (94, 138, 6), (70, 171, 8), 35), (6, (94, 138, 6), (70, 171, 8), 35), (11, (92, 130, 6.5), (68, 167, 8), 35)],
    "dostrzega_slimaka": [(0, (62, 112, 28), (27, 110, 22), 40), (2, (62, 112, 28), (27, 110, 19), 40)],
    "wir_zamiera": [(0, (119, 81, 18), (50, 141, 17), 30)],
    "czy_na_pewno": [(0, (62, 88, 26), (27, 107, 20), 55), (11, (59, 90, 25.5), (27, 107, 20), 55)],
    "droga_wolna": [(0, (88, 100, 8), (52, 132, 9), 34)],
    "pogromca": [(0, (66, 69, 4), (20, 98, 20), 24), (11, (61.8, 71.6, 4.5), (20, 98, 20), 24)],
    "sprawa_zalatwiona": [(0, (55, 84, 24), (20, 96, 20), 50), (4, (55, 84, 24), (20, 96, 20), 50), (11, (55, 84, 24), (15, 90, 19), 50)],
    "w_te_sama_strone": [(0, (24, 12, 8), (24, 100, 24), 25), (19, (24, 4, 8), (24, 100, 24), 25)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
