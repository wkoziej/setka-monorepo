# ABOUTME: The film "Pod wiatr": the snail beats the wind behind a slab, and one gust sends it back into its own track, with the flag of the finish.
# ABOUTME: One timeline for all shots; metres of the world, the road runs to +y.
import olbrzym as o  # opens the way to the library
import numpy as np

import ciag
import fabula
import forma as f
import kamien
import kit as k
import plyta
import scena as z
import swiat_traba
import wiatr
import zielnik

T, track, steady = ciag.tick, ciag.track, ciag.steady


def way(*keys):
    """Way of the snail through (beat of the film, (x, y)): even speed between the keys."""
    x, y = (steady(*[(beat, place[n]) for beat, place in keys]) for n in (0, 1))
    return lambda frame: (x(frame), y(frame))


A, B, C, D, E = (-3, -30), (-1.5, -15), (-2.6, -26), (1.5, -17), (3, 0)
F, G, H, TOP = (-4.2, 10), (5, 18), (7, 37), (7, 54)

PLACE = way(
    (T(2), A), (T(3), (-2.2, -18)), (T(6, 3), B), (T(7, 3), B), (T(8, 2), C), (T(11, 4), C), (T(13, 2), D), (T(15, 3), (2.5, -7)), (T(16, 4), E), (T(19, 3), (4, 8)),
    (T(21, 2), F), (T(22, 4), (0.5, 13)), (T(24), G), (T(26, 3), (5.1, 19)), (T(27, 3), (5.3, 20)), (T(28, 2), (5.8, 24)), (T(29, 3), (6.4, 30)), (T(30, 3), H), (T(31, 3), (7, 43)),
    (T(32, 4), (7, 50)), (T(33, 3), TOP), (T(37), TOP), (T(37, 2), (5, 46)), (T(37, 4), (2, 26)), (T(38), (0, 7)), (T(38, 2), B), (T(38, 4), (-3, -29)), (T(39), A),
)  # fmt: skip
# course from +y, + to +x
COURSE = track((T(1), 6), (T(11, 3), 6), (T(11, 4), 26), (T(13, 2), 8), (T(19, 3), 6), (T(20, 3), -12), (T(21, 4), 38), (T(23, 3), 17), (T(24, 3), 6), (T(30, 3), 0), (T(33, 3), 6), (T(37, 2), 12), (T(38, 2), 5), (T(39), 6))  # fmt: skip
ROLL = track((T(19, 3), 0), (T(20), -5), (T(21, 2), -3), (T(22, 2), 4), (T(23, 3), 0), (T(37), 0), (T(37, 2), -4), (T(38, 2), 3), (T(39), 0))  # fmt: skip
# head: up and to the right
HEAD = track(
    (T(1), (0, 0)), (T(1, 3), (18, 0)), (T(2), (4, 0)), (T(6), (4, 0)), (T(7), (-28, 0)), (T(8, 2), (-12, 0)), (T(8, 4), (10, 32)), (T(10, 4), (10, 32)), (T(11), (0, 0)),
    (T(11, 2), (0, 0)), (T(11, 3), (-15, 28)), (T(13, 2), (-5, 0)), (T(14, 3), (-23, 0)), (T(15, 3), (8, 0)), (T(17, 2), (19, 0)), (T(19, 3), (-15, 0)), (T(20, 4), (-27, -58)),
    (T(21, 4), (-12, 42)), (T(23, 3), (0, 0)), (T(24, 3), (12, 0)), (T(26, 3), (8, 12)), (T(27), (-30, 0)), (T(31, 2), (-30, 0)), (T(31, 3), (-36, 0)), (T(32), (-14, 0)),
    (T(33, 3), (-14, 0)), (T(34, 3), (34, 0)), (T(35), (20, 125)), (T(35, 2), (20, 125)), (T(35, 3), (30, 0)), (T(36, 2), (30, 0)), (T(36, 4), (-35, 0)), (T(37), (-35, 0)),
    (T(37, 2), (-25, 12)), (T(38, 4), (-32, -10)), (T(39), (-8, 0)), (T(39, 4), (-8, 0)), (T(40, 1), (-8, 0)), (T(40, 2.5), (22, -62)), (T(41, 3), (22, -62)), (T(42), (-34, 0)),
)  # fmt: skip
HOP = track(
    (T(34), 0), (T(34, 1.5), 1.7), (T(34, 2), 0), (T(34, 2.5), 1.7), (T(34, 3), 0)
)  # joy at the finish

# --- the flag of the finish: place of its foot, and its turns; the big gust takes it along and drops it beside the snail ---
FLAG = track(
    (T(37), (12, 58, 0)), (T(37, 2), (12, 50, 6)), (T(37, 4), (12, 30, 9)), (T(38, 2), (10, 4, 10)), (T(38, 4), (-4, -20, 12)), (T(39, 4.4), (-8.5, -25.5, 24)), (T(40, 1), (-8.5, -25.5, 0)),
)  # fmt: skip
SPIN = track((T(37), 4), (T(39), 372), (T(39, 4), 372), (T(40, 1), 368), (T(40, 1.4), 378), (T(40, 2), 372))  # fmt: skip
FUNNEL = steady((T(1), 0), (T(42), 410))


# gusts: middle of the front and its power
FRONT = track((T(5), (7, 55, 3)), (T(6), (-1, -13, 3)), (T(6, 4), (-5, -42, 3)))
BACK = track((T(7), (3, 10, 3)), (T(7, 3), (-1.5, -16, 3)), (T(8, 3), (-7, -44, 3)))
PASS = track((T(14), (-6, 22, 3)), (T(15, 3), (-11, -32, 3)))
TONGUE = track((T(19), (8, 10, 2.5)), (T(19, 3), (5, 8, 2.5)), (T(20, 4), (-2, 8, 2.5)), (T(22, 2), (-8, 8, 2.5)))  # fmt: skip
WEAK = track((T(31), (7, 62, 3)), (T(32, 2), (5, 30, 3)))
WALL = track((T(36), (13, 70, 4)), (T(37), (7, 59, 4)), (T(37, 2), (6, 58, 4)), (T(37, 4), (3, 40, 4)), (T(38, 2), (0, 1, 4)), (T(38, 4), (-2, -15, 4)), (T(39, 3), (-4, -42, 4)), (T(40), (-5, -55, 4)))  # fmt: skip
LAST = track((T(41), (1, -18, 6.5)), (T(42), (-8, -44, 6.5)))


def bump(a, b, c, d):
    """0, then 1 between the beats b and c, then 0 again."""
    return track((a, 0), (b, 1), (c, 1), (d, 0))


def air(first):
    pale = zielnik.light("streak", "#E8D4B0", 0.95)
    rust = zielnik.light("streak_red", "#A8583A", 0.8)
    grain = zielnik.light("speck", "#FFF2D0", 1.3)
    leaf = k.paint("leaf", ["#4A1408", "#8C3416", "#C07028"], scale=2, rough=0.9)
    dust = zielnik.light("wall", "#B0603C", 0.55)
    wiatr.streaks("streaks", 1200, 2, pale, first, 0.055)
    wiatr.streaks("streaks_red", 450, 3, rust, first, 0.065)
    wiatr.leaves("leaves", 230, 4, leaf, first)
    wiatr.specks("specks", 800, 5, grain, first)
    wiatr.gust("front", 600, 6, pale, first, FRONT, bump(T(5), T(5, 2), T(6, 3), T(7)), (8, 4, 3))  # fmt: skip
    wiatr.gust("back", 600, 7, pale, first, BACK, bump(T(7), T(7, 2), T(8, 2), T(8, 4)), (8, 4, 3))  # fmt: skip
    wiatr.gust("pass", 900, 8, pale, first, PASS, bump(T(13, 4), T(14, 2), T(15, 2), T(16)), (3.5, 5, 3))  # fmt: skip
    wiatr.gust("tongue", 900, 9, pale, first, TONGUE, bump(T(19), T(19, 2), T(21, 2), T(22, 2)), (8, 3.5, 4.5), (-1, -0.15, 0), 1.1, 0.045, 14)  # fmt: skip
    wiatr.gust("weak", 280, 10, pale, first, WEAK, bump(T(31), T(31, 2), T(32), T(32, 3)), (6, 4, 3))  # fmt: skip
    wiatr.gust("wall", 30000, 11, dust, first, WALL, bump(T(35, 4), T(36, 3), T(39, 2), T(40, 2)), (17, 7, 13), long=0.6, wide=0.13, pace=12)  # fmt: skip
    wiatr.gust("wall_pale", 1500, 12, pale, first, WALL, bump(T(35, 4), T(36, 3), T(39, 2), T(40, 2)), (16, 7, 11), long=1.3, wide=0.05)  # fmt: skip
    wiatr.gust("last", 90, 13, pale, first, LAST, bump(T(40, 4), T(41, 2), T(41, 4), T(42)), (3, 3, 1), long=2.0, wide=0.05)  # fmt: skip


def flat(name, faces, material):
    """Flat polygons on the road."""
    import bpy

    mesh = bpy.data.meshes.new(name)
    verts = [q for face in faces for q in face]
    start, cells = 0, []
    for face in faces:
        cells.append(tuple(range(start, start + len(face))))
        start += len(face)
    mesh.from_pydata(verts, [], cells)
    mesh.materials.append(material)
    bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, mesh))


def on_track(along, side, high):
    """A place of the start field in the axes of the snail at A."""
    a = np.radians(6)
    return (A[0] + along * np.sin(a) + side * np.cos(a), A[1] + along * np.cos(a) - side * np.sin(a), high)  # fmt: skip


def line(points, wide, high):
    """A band of quads along (along, side) points."""
    p = np.array(points, float)
    way_ = np.gradient(p, axis=0)
    way_ /= np.linalg.norm(way_, axis=1)[:, None]
    across = np.stack([-way_[:, 1], way_[:, 0]], -1) * wide / 2
    return [[on_track(*(p[i] + s * across[i]), high) for i, s in ((n, 1), (n + 1, 1), (n + 1, -1), (n, -1))] for n in range(len(p) - 1)]  # fmt: skip


def start_field():
    """Red dust with the pressed track of the snail, and the pale stone beside it."""
    red = k.paint("red_dust", ["#6A1C0C", "#98341A", "#B85030"], scale=0.6, wrinkles=0.4, rough=1.0)  # fmt: skip
    pressed = k.paint("pressed", ["#1E0602", "#2E0C06"], scale=1.0, rough=1.0)
    rim = k.paint("rim", ["#D88858", "#ECA878"], scale=1.0, rough=1.0)
    a = np.linspace(0, 2 * np.pi, 90, endpoint=False)
    edge = 1 + 0.08 * np.sin(5 * a) + 0.05 * np.sin(11 * a + 2)
    flat("red_field", [[on_track(8.5 * q * np.cos(s), 6 * q * np.sin(s), 0.15) for s, q in zip(a, edge, strict=True)]], red)  # fmt: skip
    # the outline of the foot: a little larger than the vehicle, so it frames the snail at the end
    t = np.linspace(0, 2 * np.pi, 80)
    round_ = lambda x: np.sign(x) * np.abs(x) ** 0.7
    outline = np.stack([HALF[0] * round_(np.cos(t)), HALF[1] * round_(np.sin(t))], -1)
    flat("print_rim", line(outline * 1.09, 0.22, 0.158), rim)
    flat("print_edge", line(outline, 0.45, 0.166), pressed)
    # the swirl of the shell behind the foot, seen also below the parked snail
    q = np.linspace(0, 1, 120)
    swirl = np.stack([-HALF[0] - 1.3 + 1.2 * q * np.cos(5 * np.pi * q), 1.2 * q * np.sin(5 * np.pi * q)], -1)  # fmt: skip
    flat("print_swirl", line(swirl, 0.24, 0.17), pressed)
    for s in (0.1, 1.3):
        flat("print_rut", line([(x, s) for x in np.linspace(-2.5, 1.8, 12)], 0.4, 0.17), pressed)  # fmt: skip
    pale = k.paint("stone", ["#B8AC90", "#E4DCC0", "#FFF6DC"], scale=1.5, wrinkles=0.8, rough=0.9)  # fmt: skip
    form = f.ball((1.0, 0.8, 0.65), (0, 0, 0), 48, 48)
    form.verts += kamien.rough(1.6, 0.16, 3)(form.verts)[:, None]
    k.add("stone", form, pale, None, loc=(-7, -32, 0.45))


# the vehicle is 10 m long, 4.2 m wide and 8.2 m high; its wheels stand from -2.5 to 1.8 m and a bit to the right
HALF = (5.4, 2.8)  # half length and half width of the print


def snail(last, now):
    heading = lambda i: 90 - COURSE(i)
    hero = z.driver(last, now(PLACE), now(heading))
    hero.animation_data_clear()
    k.act(hero, last, loc=now(lambda i: (*PLACE(i), HOP(i))), rot=now(lambda i: (ROLL(i), 0, heading(i))))  # fmt: skip
    twitch = lambda i: 3 * np.sin(2 * np.pi * (i - 15 * T(37)) / 5) if 0 <= i - 15 * T(37) < 10 else 0  # fmt: skip
    k.act(k.obj("gaze"), last, rot=now(lambda i: (0, -HEAD(i)[0] + twitch(i), -HEAD(i)[1])))  # fmt: skip


def flag(last, now):
    """A pole with a checked cloth that flies with the wind to -y."""
    root = k.empty("flag")
    k.act(root, last, loc=now(FLAG), rot=now(lambda i: (SPIN(i), 0, 0)))
    k.add("flag_pole", f.tube([(0, 0, -0.5, 0.17), (0, 0, 10.5, 0.13)], 12, 12), k.paint("flag_pole", ["#6A4A28", "#A87C48", "#D8B070"], rough=0.8), root)  # fmt: skip
    dark = zielnik.light("flag_dark", "#1A0E0A", 0.25)
    pale = zielnik.light("flag_pale", "#FFF4D8", 1.0)
    cells = [k.empty(f"flag_strip_{n}", root) for n in range(6)]
    for n, strip in enumerate(cells):
        for row in range(4):
            form = f.box((0.05, 1.02, 1.0), (0, -0.5, 7.0 + row))
            k.add(f"flag_{n}_{row}", form, dark if (n + row) % 2 else pale, strip)
        # each strip swings a bit later than the one before it
        wave = lambda i, n=n: 0.16 * n * np.sin(i / 2.6 - 0.9 * n)
        k.act(strip, last, loc=now(lambda i, n=n, wave=wave: (wave(i), -float(n), 0)), rot=now(lambda i, n=n, wave=wave: (0, 0, np.degrees(np.arctan(wave(i, n + 1) - wave(i))))))  # fmt: skip


def stage(last, now, shot):
    first = now(lambda i: i)(1)
    swiat_traba.figure()
    swiat_traba.mood()
    z.move_part("swiat_traba_lej", last, rot=now(lambda i: (0, 0, FUNNEL(i))))
    z.put(plyta, (19, 44, 0))
    start_field()
    snail(last, now)
    flag(last, now)
    air(first)
    k.lamp("slab", (-30, 0, 30), (15, 40, 8), 22000, "#FFE0C0", 12)
    return z.LOOK


# the first picture of the track comes back at the end
TRACK_VIEW = [(0, (-18, -44, 19), (-3, -31.5, 2.2), 35)]
CAMERAS = {
    "ruszamy": [(0, (-22, -45, 10), (-3, -30, 4), 35), (4, (-22, -45, 10), (-3, -30, 4), 35), (8, (-22, -45, 10), (-2.6, -25, 4), 35)],
    "wlasny_slad": TRACK_VIEW,
    "droga_do_traby": [(0, (-27, -54, 25), (11, 28, 7), 28), (12, (-25, -49, 23.5), (11, 28, 7), 28)],
    "odrzut": [(0, (-22, -10, 7), (-1.5, -15, 4), 35), (2, (-22, -10, 7), (-1.5, -15, 4), 35), (5, (-22, -16, 7), (-2.6, -26, 4), 35)],
    "dwa_powietrza": [(0, (-11, -44, 13), (-1.5, -16, 3), 36), (8, (-12, -48, 15), (-1, -13, 3), 36)],
    "decyzja": [(0, (-19, -13, 9), (-2.6, -25.5, 4.2), 36)],
    "przeciecie_wiatru": [(0, (-25, -42, 17), (-1, -23, 3), 35), (8, (-25, -38, 17), (2, -15, 3), 35)],
    "pierwszy_test": [(0, (-18, -6, 7), (1.5, -13, 4), 36), (8, (-16, 0, 7), (3, -7, 4), 36)],
    "za_zaslona": [(0, (-25, -15, 17), (3, 5, 4), 34), (12, (-25, -10, 21), (6, 17, 4), 34)],
    "wylom": [(0, (-18, 18, 7), (2, 8, 3.5), 40)],
    "ku_krawedzi": [(0, (-21, -10, 18), (2, 9, 2.5), 48), (8, (-22, -7, 18), (-3, 11, 2.5), 48)],
    "ostatni_metr": [(0, (-20, 25, 11), (-4, 10, 2.5), 38), (3, (-20, 25, 11), (-4, 10.5, 2.5), 38), (8, (-20, 25, 11), (0.5, 13.5, 3), 38)],
    "koniec_pasa": [(0, (-17, 2, 17), (6, 20, 4), 35), (4, (-17, 2, 18), (7, 26, 5), 35), (8, (-17, 2, 18), (8, 30, 6), 35)],
    "rozbieg": [(0, (-15, 33, 9), (5, 19, 4), 40), (8, (-15, 33, 9), (5.3, 20, 4), 40), (12, (-15, 39, 9), (6, 25, 4), 40)],
    "sprint": [(0, (-24, 14, 18), (6.4, 27, 5), 30), (8, (-24, 18, 18), (7, 40, 5), 30)],
    "poza_oslona": [(0, (-22, 46, 8), (8, 44, 5), 27), (12, (-20, 54, 8), (9, 54, 5.5), 27)],
    "wygralem": [(0, (-13, 47, 6), (9, 57, 6.5), 28), (8, (-12, 48, 6), (9, 57, 6.5), 28)],
    "sciana": [(0, (-13, 33, 10), (10, 63, 5), 30)],
    "ekspres_powrotny": [(0, (-44, 4, 26), (6, 50, 3), 42), (2, (-44, 4, 26), (3, 34, 3), 42), (4, (-44, 4, 26), (0, 7, 3), 42), (6, (-44, 4, 26), (-3, -27, 2), 42), (8, (-44, 4, 26), (-3, -30, 2), 42)],
    "idealnie": [*TRACK_VIEW, (3, *TRACK_VIEW[0][1:]), (7, (-20, -47, 19), (-4.5, -30, 3.4), 30)],
}  # fmt: skip


def shake(frame):
    """The blow of the big gust."""
    t = frame - (1 + 15 * T(37))
    return np.array((0, 0, 0.5 * np.exp(-t / 8) * np.sin(1.7 * t))) if t >= 0 else np.zeros(3)  # fmt: skip


globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, shake, fabula.JUMPS))
