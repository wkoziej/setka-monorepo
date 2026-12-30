# ABOUTME: The film "Najdłuższy krok": the hero hides from the rain below the lifted foot of a giant who wants to put it down.
# ABOUTME: One timeline for all shots. u is across the road (to the right), v along it; road() turns them into places of the world.
import olbrzym as o  # opens the way to the library
import numpy as np

import ciag
import fabula
import kit as k
import piechur
import scena as z
import swiat_szosa
import woda
import zielnik

T, track = ciag.tick, ciag.track
TURN = 97.125  # direction of the road here, in degrees
SIZE = 8.5  # the giant is 60 m high
BODY = (-10.7, -12.0)  # u, v of the giant when his way is 0
LANE = 1.0  # u of the hero and of the lifted foot
SOLE = 7.1  # from the giant to the middle of his lifted sole
PUDDLE = 14.0  # v of its middle; the place below the lifted sole stays dry


def road(u, v, height=0.0):
    a = np.radians(TURN)
    return (2.375 + u * np.sin(a) + v * np.cos(a), -14 - u * np.cos(a) + v * np.sin(a), height)  # fmt: skip


# --- the giant: way to the front in metres ---
FOOT = track((T(5, 3), -8), (T(8, 4), 7.5), (T(18, 1.5), 7.5), (T(19, 2), -2), (T(22, 2), -2), (T(24), 9.5), (T(25, 3), 9.5), (T(26), 8.0), (T(26, 2), 8.0), (T(26, 4), 9.0), (T(33), 8.6), (T(38), 8.6), (T(39), 14))  # fmt: skip
LIFT = track((T(5, 2), 0), (T(6, 4), 9), (T(7, 3), 11), (T(13, 3), 11), (T(14, 4), 8.9), (T(15, 3), 8.9), (T(16, 3), 11.3), (T(19, 2), 11), (T(20, 2), 10.6), (T(21), 8.9), (T(21, 3), 8.9), (T(22, 2), 11.4), (T(24), 11.4), (T(24, 4), 9.4), (T(25, 3), 10.6), (T(31), 10.2), (T(31, 2.5), 8.6), (T(32, 1.5), 11.0), (T(33, 2), 9.6), (T(38), 9.6), (T(38, 3), 10.2), (T(39, 1), 7.5), (T(39, 3), 7.5), (T(40, 1.6), 0))  # fmt: skip
WALK = track((T(5), -1), (T(8), -1), (T(11), 1), (T(18), 1), (T(19, 2), 0), (T(22), 0), (T(24), 3), (T(38), 3), (T(40, 3), 7))  # fmt: skip
DOWN = track((T(31), 0), (T(31, 2.5), 2.4), (T(32, 1.5), 0.5), (T(33, 2), 1.2), (T(38), 1.2), (T(40), 0.9), (T(40, 3), 2.2), (T(42), 0.8))  # fmt: skip
STAND = 1.0  # way of the other foot, it never moves
LEAN = track((T(13), 0), (T(14, 4), 9), (T(16), -6), (T(17), 27), (T(17, 4), 27), (T(18, 4), 2), (T(21), 10), (T(22), 2), (T(22, 4), -17), (T(24), 6), (T(25), 10), (T(26), 4), (T(27, 2), 26), (T(29, 2), 27), (T(30, 3), 8), (T(31, 2.5), 24), (T(32, 1.5), -14), (T(33, 2), 14), (T(36), 16), (T(38), 24), (T(40), 4), (T(41), 4), (T(42), 24))  # fmt: skip
ARMS = track((T(13), 0), (T(16), 14), (T(18), 6), (T(21), 10), (T(22), 14), (T(22, 4), 64), (T(24), 30), (T(25), 48), (T(27), 30), (T(30, 3), 34), (T(31, 2.5), 78), (T(32), 40), (T(32, 3), 66), (T(33, 3), 44), (T(37), 40), (T(39), 26), (T(40, 2), 8))  # fmt: skip


def tremble(frame):
    """The effort of a leg that hangs in the air for so long."""
    power = track((T(24), 0), (T(26), 1), (T(28), 0.4), (T(30), 1.4), (T(35), 1.8), (T(38), 0))(frame)  # fmt: skip
    return power * (0.6 * np.sin(frame / 3.1) + 0.4 * np.sin(frame / 1.9))


def sole(frame):
    """u, v and height of the middle of the lifted sole."""
    return LANE, BODY[1] + SOLE + FOOT(frame), LIFT(frame)


# --- the hero ---
HERO = track((T(1), -58), (T(3), -47), (T(5), -38), (T(7), -38), (T(8, 3), -28), (T(11, 1.5), -28), (T(12, 4), 2.4), (T(18, 3), 2.4), (T(18, 4), 2.8), (T(19, 3), 2.8), (T(20, 2), -7.2), (T(22, 4), -7.2), (T(24, 1), 4.4), (T(26, 1), 4.4), (T(26, 2.5), 2.4), (T(26, 3), 2.4), (T(26, 4.5), 4.1), (T(27, 3), 4.1), (T(28, 1), 11), (T(28, 2.5), 11), (T(28, 4), 4.1), (T(35, 3), 4.1), (T(37), 24))  # fmt: skip
NOD = track((T(1), 4), (T(1, 4), 4), (T(2, 2), -34), (T(3), -30), (T(3, 3), 16), (T(7), 16), (T(8, 2), 4), (T(10, 1), 4), (T(10, 2), -30), (T(10, 4), -34), (T(11, 2), 8), (T(12, 3), 2), (T(13, 1), -8), (T(13, 3), 6), (T(14), 0), (T(14, 3), -30), (T(15, 3), -36), (T(18), -20), (T(18, 4), -38), (T(19, 3), 18), (T(20, 2), 2), (T(21, 1), -34), (T(22, 4), -30), (T(23, 1), 4), (T(24, 3), -26), (T(26), 0), (T(27, 3), -4), (T(28, 1), -18), (T(28, 1.6), -40), (T(28, 2.4), 24), (T(29, 1), 6), (T(30), 0), (T(31, 1), -4), (T(31, 2.5), 26), (T(32, 1), 26), (T(32, 3), -26), (T(33, 3), -10), (T(34, 1), -6), (T(34, 3), -40), (T(35, 1), -40), (T(35, 1.8), 14), (T(35, 2.6), -14), (T(35, 3.4), 6), (T(37), -4), (T(40, 1), -4), (T(40, 3), 22), (T(41), 24), (T(41, 3), 24), (T(42, 1), -38))  # fmt: skip
YAW = track((T(3, 2), 0), (T(3, 3), -40), (T(4), 40), (T(4, 2), -40), (T(4, 3), 30), (T(5), 0), (T(8), 0), (T(9), -20), (T(10, 1), -20), (T(10, 2), 0), (T(14), 0), (T(14, 3), 50), (T(15, 1), -55), (T(16), 0), (T(18, 4), 0), (T(19, 3), -150), (T(20, 2), -150), (T(21), -20), (T(22, 4), 0), (T(23, 1), 25), (T(24), 0), (T(29), 0), (T(30), 70), (T(31), 70), (T(31, 2.5), 0), (T(33), 0), (T(33, 3), -70), (T(34, 1), 0), (T(37), 0), (T(37, 4), -150), (T(39, 3), -150), (T(40, 3), -120), (T(41, 2), -30), (T(41, 3), -30), (T(42, 1), -130))  # fmt: skip
TILT = track((T(3, 2), 0), (T(3, 3.5), 5), (T(4, 1.5), -3), (T(4, 3), 4), (T(5), 0), (T(12, 2), 0), (T(12, 4), 6), (T(13, 2), 0), (T(19, 3), 0), (T(20), -5), (T(20, 2), 6), (T(20, 4), 0), (T(22, 4), 0), (T(23, 2), -5), (T(24, 1), 7), (T(24, 3), 0), (T(31, 1), 0), (T(31, 2.5), 5), (T(32), 5), (T(32, 2), 0), (T(35, 1), 0), (T(35, 1.8), -5), (T(35, 2.6), 3), (T(35, 3.4), 0), (T(40, 1), 0), (T(40, 2), -9), (T(41), 0))  # fmt: skip

RAIN = track((T(1), 0.006), (T(2, 3), 0.03), (T(3, 1), 0.1), (T(4), 1), (T(32, 3), 1), (T(34, 1), 0.2), (T(35), 0.0))  # fmt: skip
BLOW = 1 + round(T(40, 1.6) * 15)  # frame of the film when the sole hits the puddle


def roof(frame):
    u, v, height = sole(frame)
    x, y, _ = road(u, v)
    return (x, y), 6.6, 4.9, height, TURN


def water(last, now, shot, first):
    drop = zielnik.light("rain", "#B4D0D8", 0.75)
    ring = zielnik.light("rain_ring", "#A8CCD8", 0.8)
    foam = zielnik.light("splash", "#C4E0E8", 0.85)
    middle = road(LANE, -34 if shot in ("pierwsza_kropla", "oberwanie_chmury") else 0)
    if shot == "pierwsza_kropla":
        middle = road(LANE, -50)
    wide = 34 if shot not in ("przeciwwaga", "parasol") else 60
    rain = woda.Rain(5200, middle[:2], wide, 60, RAIN, roof)
    woda.show_rain(rain, first, drop, ring, 0.028 if wide == 34 else 0.06, near=NEAR.get(shot, 9))  # fmt: skip
    glass = k.paint("puddle", ["#1E2C32", "#2C4048", "#4A666E"], scale=0.2, wrinkles=0.1, rough=0.42)  # fmt: skip
    a = np.linspace(0, 2 * np.pi, 60, endpoint=False)
    r = 1 + 0.13 * np.sin(3 * a + 1) + 0.09 * np.sin(5 * a)
    edge = [road(LANE - 0.5 + 6.4 * q * np.cos(s), PUDDLE + 5 * q * np.sin(s), 0.255) for s, q in zip(a, r, strict=True)]  # fmt: skip
    puddle(edge, glass)
    if first > 15 * T(5):
        dry(last, now, r, a)
    if shot in ("fontanna", "suchutko"):
        x, y, _ = road(LANE, sole(BLOW)[1])
        a = np.radians(TURN)
        big = woda.Splash(26000, BLOW, (x, y), (5, 6.5), (np.cos(a), np.sin(a)), 19)
        big.size *= 0.35  # big drops near the camera look like broken glass
        woda.show_splash(big, first, foam, near=11)
    if shot == "suchutko":
        drip(first, foam)


# no rain nearer to the camera than this: only the rain behind and beside the sole shows where it is dry
NEAR = {"moze_blizej": 45, "znowu_tutaj": 21, "na_granicy": 3.5, "cisza_na_wodzie": 5, "przeciwwaga": 92, "parasol": 92}  # fmt: skip


def puddle(edge, material):
    import bpy

    mesh = bpy.data.meshes.new("puddle")
    mesh.from_pydata(edge, [], [tuple(range(len(edge)))])
    mesh.materials.append(material)
    bpy.context.scene.collection.objects.link(bpy.data.objects.new("puddle", mesh))


def dry(last, now, r, a):
    """The pale dry asphalt below the lifted sole. It comes after the sole when he moves it."""
    import bpy

    pale = k.paint("dry", ["#8E8A7E", "#A8A294", "#BEB8A8"], scale=0.3, wrinkles=0.3, rough=0.95)  # fmt: skip
    mesh = bpy.data.meshes.new("dry")
    start = np.array(road(0, 0))
    mesh.from_pydata([tuple(np.array(road(5 * q * np.cos(s), 6.6 * q * np.sin(s), 0.235)) - start) for s, q in zip(a, r, strict=True)], [], [tuple(range(len(a)))])  # fmt: skip
    mesh.materials.append(pale)
    patch = bpy.data.objects.new("dry", mesh)
    bpy.context.scene.collection.objects.link(patch)
    k.act(patch, last, loc=now(lambda i: road(*sole(max(min(i, 15 * T(38)) - 20, 1))[:2])))  # fmt: skip


def drip(first, material):
    """Water that runs down from the wet hero."""
    rng = np.random.default_rng(4)
    n = 240
    along, side = rng.uniform(-3.4, 3.6, n), rng.uniform(-1.7, 1.7, n)
    top, phase = rng.uniform(1.4, 5.6, n), rng.random(n)
    until = rng.uniform(T(40, 3), T(43), n) * 15

    def make(i):
        t = np.modf(phase + i / 26)[0] * 26 / 24
        high = top - 4.9 * t * t
        on = (high > 0.2) & (i > BLOW + 8) & (i < until)
        spot = np.array([road(LANE + s, HERO(i) + q, w) for q, s, w in zip(along[on], side[on], high[on], strict=True)]).reshape(-1, 3)  # fmt: skip
        long = np.stack([0 * t[on], 0 * t[on], 0.08 + 0.35 * t[on]], -1)
        return woda.needles(spot, long, 0.035)

    woda.show("drips", n, 6, woda.NEEDLE, make, first, material)


def stage(last, now, shot):
    first = now(lambda i: i)(1)
    swiat_szosa.figure()
    swiat_szosa.mood(light=1.0 if first < 15 * T(34) else 1.3)
    if shot == "pierwsza_kropla":  # the lamps of the world are far from here
        k.lamp("start", road(26, -30, 24), road(LANE, -52, 3), 26000, "#D8ECF0", 12)
    place = road(*BODY)
    feet = {"l": now(lambda i: (FOOT(i), LIFT(i))), "p": lambda i: (STAND, 0.0)}
    o.giant(piechur, last, place, TURN, SIZE, now(WALK), feet, now(DOWN))
    fringe = k.obj("piechur_fredzle")
    fringe.hide_render = fringe.hide_viewport = True
    z.move_part("piechur_tulow", last, rot=now(lambda i: (LEAN(i) + tremble(i), 0.5 * tremble(i), 0)))  # fmt: skip
    z.move_part("piechur_czapa", last, rot=now(lambda i: (0.5 * LEAN(i - 12), 0, 0)))
    z.move_part("piechur_ramie_l", last, rot=now(lambda i: (-0.4 * ARMS(i), ARMS(i) + 2 * tremble(i), 0)))  # fmt: skip
    z.move_part("piechur_ramie_p", last, rot=now(lambda i: (0.4 * ARMS(i), -ARMS(i) + 2 * tremble(i), 0)))  # fmt: skip
    hero = z.driver(last, now(lambda i: road(LANE, HERO(i))[:2]), lambda i: TURN)
    hero.animation_data_clear()
    k.act(hero, last, loc=now(lambda i: road(LANE, HERO(i))), rot=now(lambda i: (0, TILT(i), TURN)))  # fmt: skip
    k.act(k.obj("gaze"), last, rot=now(lambda i: (0, NOD(i), YAW(i))))
    water(last, now, shot, first)
    return z.LOOK


def cam(beat, place, aim, lens):
    return beat, road(*place), road(*aim), lens


CAMERAS = {
    "pierwsza_kropla": [cam(0, (12, -50, 11), (1, -57.6, 4), 40), cam(8, (12, -40, 6.5), (1, -46.6, 4.8), 50)],
    "oberwanie_chmury": [cam(0, (3.6, -36, 0.9), (1, -47, 3.4), 20), cam(8, (4.4, -27, 0.9), (1, -38, 3.4), 20)],
    "oderwanie": [cam(0, (38, -17, 2.4), (1, -13, 2.6), 55), cam(2, (38, -17, 2.4), (1, -13, 2.6), 55), cam(8, (38, -10, 3.4), (0, -5, 12), 42)],
    "droga": [cam(0, (66, -13, 6), (0, -13, 8), 38)],
    "cisza_na_wodzie": [cam(0, (3.5, -19, 5.5), (0.8, 4, 4.2), 27)],
    "pomysl": [cam(0, (9, -17, 3.2), (1, -28, 5), 42), cam(4, (8, -18.5, 3.2), (1, -28, 5.4), 48)],
    "pod_dach": [cam(0, (16, -20, 1.3), (1, -24, 4.5), 24), cam(8, (15, 3, 1.3), (1, 3, 5.5), 24)],
    "zaraz_zgniecie": [cam(0, (6.5, -11, 1.2), (0.5, 3.5, 6), 22)],
    "widzi_go": [cam(0, (-46, 48, 8), (-6, -4, 21), 28), cam(7, (-42, 43, 8), (-6, -4, 20), 28)],
    "moze_blizej": [cam(0, (52, -3, 7), (1, -2.6, 7), 40)],
    "znowu_tutaj": [cam(0, (25, -4, 5.6), (1, -6.6, 7.2), 56)],
    "przeciwwaga": [cam(0, (100, -24, 5), (-6, -5, 27), 37)],
    "na_granicy": [cam(0, (11.5, 12, 1.8), (0.5, 2.4, 4.8), 27)],
    "rozumie": [cam(0, (40, 10, 34), (-3, 3, 12), 34), cam(6, (36, 12, 27), (0, 6, 6.5), 40)],
    "parasol": [cam(0, (100, -24, 5), (-6, -5, 27), 37), cam(4, (100, -24, 5), (-6, -5, 27), 37), cam(12, (72, -12, 5), (-3, -1, 18), 37)],
    "po_deszczu": [cam(0, (13, 14, 3.4), (1, 4.4, 5.2), 34), cam(4, (13, 14, 3.4), (1, 4.4, 5.2), 34), cam(10, (13, 32, 3), (1, 20, 5), 30)],
    "nareszcie": [cam(0, (44, 13.5, 5.4), (0.5, 13.5, 6), 38)],
    "fontanna": [cam(0, (6.5, 35.5, 2.2), (0.8, 14.5, 4.6), 24)],
    "suchutko": [cam(0, (15, 31.5, 4.6), (0.6, 22.1, 4.2), 50)],
}  # fmt: skip


def shake(frame):
    """The ground trembles when the foot comes down."""
    t = frame - BLOW
    return np.array((0, 0, 0.5 * np.exp(-t / 9) * np.sin(1.6 * t))) if t >= 0 else np.zeros(3)  # fmt: skip


globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, shake))
