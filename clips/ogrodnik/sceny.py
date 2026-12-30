# ABOUTME: The film "Ogrodnik": a giant on four brooms finds small shining flowers below his feet and takes one careful step.
# ABOUTME: One timeline for all shots: tracks of his body, of each broom and of each flower.
import olbrzym as o  # opens the way to the library
import bpy
import numpy as np

import ciag
import fabula
import forma as f
import kit as k
import miotlarz
import scena as z
import swiat_aleja
import zielnik

T, track = ciag.tick, ciag.track
SIZE, BODY = 4.6, (-2.0, 0.0, 0.0)  # he is 43 m high
# brooms: 0 front left (-5.4, 11.3), 1 front right (7.7, 8.1), 2 rear left (-7.1, -8), 3 rear right (4.2, -6.4)
FLOWERS = {"a": (-1.0, 14.6), "b": (3.2, 11.3), "c": (-2.9, -2.5)}
REACH = ciag.Range(1.75, 1.2, 1.6)

COME = track(
    (T(1), -8), (T(3), 0)
)  # he walks in; only his upper part is in the picture
WALK = track((T(15, 2), 0), (T(16, 4), 3.7))
STEP = {
    0: track((T(5), 0), (T(7, 4), 4.0), (T(15, 2), 4.0), (T(16, 4), 7.8)),
    1: track((T(22, 2), 0), (T(24, 3), 7.8)),
    2: track((T(31), 0), (T(32, 3), 5.0), (T(37), 5.0), (T(38, 2), 0)),
    3: lambda i: 0.0,
}
LIFT = {
    0: track((T(5), 0), (T(6, 2), 4.0), (T(8), 4.0), (T(10, 1), 2.4), (T(10, 2.5), 2.9), (T(11), 2.8), (T(12, 2), 4.2), (T(14), 4.2), (T(14, 3), 2.7), (T(15), 2.7), (T(15, 3), 4.0), (T(16, 2), 4.0), (T(17, 3), 0), (T(47, 2), 0), (T(49), 3.4)),
    1: track((T(22), 0), (T(22, 4), 4.2), (T(24, 2), 4.2), (T(25, 2), 1.2), (T(26, 3), 0)),
    2: track((T(29), 0), (T(30, 2), 3.0), (T(32, 2), 3.0), (T(33, 2), 2.4), (T(33, 3), 2.8), (T(34), 2.8), (T(36), 3.4), (T(38), 3.4), (T(39, 1), 0)),
    3: lambda i: 0.0,
}  # fmt: skip
BEND = track((T(3), 2), (T(5), 0), (T(9), 1), (T(10, 1), 4), (T(11), 1), (T(13), 7), (T(14), 3), (T(14, 4), 7), (T(15, 1), 7), (T(16), 2), (T(17), 2), (T(19), 0), (T(20, 3), 7), (T(22), 2), (T(27), 3), (T(28, 2), 2), (T(30), 9), (T(30, 2), 7.5), (T(32), 10), (T(34), 10), (T(36), 4), (T(38), 3), (T(40), 5), (T(41, 2), 7), (T(42, 3), -3), (T(46), -3), (T(47, 2), -1), (T(49), 5))  # fmt: skip
DOWN = track((T(4), 0.3), (T(13), 1.0), (T(14, 2), 1.0), (T(16, 3), 2.2), (T(28), 2.2), (T(30), 2.6), (T(34), 2.6), (T(37), 2.2), (T(41, 2), 2.4), (T(42, 3), 1.6), (T(48), 1.8))  # fmt: skip
CAP = track((T(9, 4), 0), (T(10, 2), 9), (T(11), -5), (T(12), 0), (T(29), 0), (T(31), 8), (T(34), 6), (T(36), 0), (T(41, 3), 5), (T(43), -7), (T(44, 2), 0))  # fmt: skip
OPEN = {
    "a": track((T(8, 2), 0), (T(9, 4), 0.75), (T(17), 0.75), (T(18, 3), 1)),
    "b": track((T(21), 0.0), (T(21, 3), 0.15), (T(23), 0.15), (T(25), 1)),
    "c": track((T(33), 0), (T(33, 3), 0.7), (T(38, 2), 0.7), (T(39, 4), 1)),
}


def bounce(frame):
    """The gait of the first steps."""
    return (
        (1 - ciag.track((T(2, 3), 0), (T(3), 1))(frame)) * 0.6 * abs(np.sin(frame / 9))
    )


# --- the flowers ---
def looks():
    leaf = zielnik.leaf_paint("flower_leaf", ["#2C5C1C", "#5C9430", "#A4C850"], "#D8E878", 0.4)  # fmt: skip
    return leaf, zielnik.light("flower_heart", "#FFF2B8", 2.4), zielnik.halo("flower_shine", "#FFE890", 1.5)  # fmt: skip


def blade(seed=0):
    return zielnik.leaf(1.9, 0.95, 0.35, 0.25, 0.7, seed=seed, nu=12, nv=7)


def flower(name, place, look, last, opening):
    """opening(frame): 0 = a closed bud, 1 = open. The heart shines when it is open."""
    leaf, heart, shine = look
    root = k.empty(f"flower_{name}", None, (*place, 0.2))
    for j in range(6):
        side = k.empty(f"flower_{name}_{j}", root, (0, 0, 0.25), (0, 0, 60 * j + 11))
        hinge = k.empty(f"flower_{name}_{j}_hinge", side)
        k.add(f"flower_{name}_{j}_leaf", blade(j), leaf, hinge)
        k.act(hinge, last, rot=lambda i, j=j: (0, -86 + 58 * opening(i - 4 * j) + 1.5 * np.sin(i / 11 + j), 0))  # fmt: skip
    ball = k.empty(f"flower_{name}_heart", root, (0, 0, 1.15))
    k.add(f"flower_{name}_ball", f.ball(0.45, steps=20, sides=20), heart, ball)
    k.add(f"flower_{name}_halo", f.ball(1.5, steps=20, sides=20), shine, ball).visible_shadow = False  # fmt: skip
    k.act(ball, last, size=lambda i: 0.12 + 0.88 * opening(i))
    lamp(f"flower_{name}_lamp", (*place, 1.9), last, lambda i: 30 + 1100 * opening(i))


def lamp(name, place, last=None, power=None, strength=0.0):
    data = bpy.data.lights.new(name, "POINT")
    data.color, data.energy, data.shadow_soft_size = (1, 0.86, 0.5), strength, 0.5
    thing = bpy.data.objects.new(name, data)
    thing.location = place
    bpy.context.scene.collection.objects.link(thing)
    if power:
        k.move(data, "energy", power, None, last)


def garden(look):
    """Hundreds of open flowers up to the pillar of light, in groups with narrow ways between them."""
    leaf, heart, shine = look
    rng = np.random.default_rng(12)
    leaves = f.gather([f.turned(f.turned(blade(j), -30, 1), 60 * j, 2) for j in range(6)])  # fmt: skip
    first = [k.add("garden_leaf", leaves, leaf), k.add("garden_ball", f.ball(0.45, steps=12, sides=12), heart, None, (0, 0, 0.9)), k.add("garden_halo", f.ball(1.6, steps=12, sides=12), shine, None, (0, 0, 0.9))]  # fmt: skip
    groups = [(rng.uniform(-13, 13), y) for y in np.arange(29, 175, 4.2)]
    spots = [(3.0, 27.5)]
    for x, y in groups:
        spots += [(x + rng.normal(0, 3.4), y + rng.normal(0, 1.9)) for _ in range(8)]
    for n, (x, y) in enumerate(spots):
        size, turn = rng.uniform(0.75, 1.25), rng.uniform(0, 360)
        for source in first:
            copy = source if n == 0 else source.copy()
            if n:
                bpy.context.scene.collection.objects.link(copy)
            up = 0.0 if "leaf" in source.name else 0.9 * size
            copy.location, copy.rotation_euler, copy.scale = (x, y, 0.4 + up), (0, 0, np.radians(turn)), (size,) * 3  # fmt: skip
            copy.visible_shadow = False
    for n, (x, y) in enumerate(groups[::3]):
        lamp(f"garden_lamp_{n}", (x, y, 3.5), strength=5200)


def prints(material):
    """Round marks of the brooms on the stones."""
    a = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    r = 5.1 + 0.25 * np.sin(9 * a) + 0.2 * np.sin(23 * a)
    mesh = bpy.data.meshes.new("print")
    mesh.from_pydata([(q * np.cos(s) - 7.1, q * np.sin(s) - 8.0, 0.12) for s, q in zip(a, r, strict=True)], [], [tuple(range(40))])  # fmt: skip
    mesh.materials.append(material)
    bpy.context.scene.collection.objects.link(bpy.data.objects.new("print", mesh))


def dust(last, now):
    """Dust that a broom throws up when it stops or lands: (beat, place)."""
    hits = ((T(10, 1), (-4, 15.5)), (T(17, 3), (-5.4, 19)), (T(26, 2), (7.7, 16)), (T(33, 2), (-6, -3)), (T(39, 1), (-7.1, -8)))  # fmt: skip
    air = k.haze("dust", "#C89070")
    rng = np.random.default_rng(3)
    for n, (beat, (x, y)) in enumerate(hits):
        start = 1 + round(beat * 15)
        if not now(lambda i: i)(1) - 50 < start < now(lambda i: i)(last):
            continue
        for j in range(36):
            a, far = 2 * np.pi * j / 36 + rng.uniform(-0.2, 0.2), rng.uniform(3.5, 6)
            puff = k.add(f"dust_{n}_{j}", f.ball(1.0, steps=12, sides=12), air)
            puff.visible_shadow = False
            age = lambda i, start=start: np.clip((i - start) / 50, 0, 1)
            k.act(puff, last, loc=now(lambda i, a=a, far=far, x=x, y=y, age=age: (x + np.cos(a) * (4 + far * age(i) ** 0.5), y + np.sin(a) * (4 + far * age(i) ** 0.5), 0.5 + 1.6 * age(i))), size=now(lambda i, age=age: 0.01 + 1.1 * age(i) ** 0.5 * (1 - age(i))))  # fmt: skip


def stage(last, now, shot):
    swiat_aleja.figure()
    swiat_aleja.mood(light=0.85)
    look = looks()
    for name, place in FLOWERS.items():
        flower(name, place, look, last, now(OPEN[name]))
    if shot in ("do_samego_konca", "nastepny_krok"):
        garden(look)
    prints(k.paint("print", ["#5A4638", "#7A6250", "#94785E"], scale=0.6, wrinkles=0.8, rough=0.95))  # fmt: skip
    dust(last, now)
    feet = {n: now(lambda i, n=n: (COME(i) + STEP[n](i), LIFT[n](i))) for n in range(4)}  # fmt: skip
    o.giant(miotlarz, last, BODY, 90, SIZE, now(lambda i: COME(i) + WALK(i)), feet, now(lambda i: DOWN(i) + bounce(i)), now(BEND), REACH)  # fmt: skip
    z.move_part("miotlarz_czapka", last, rot=now(lambda i: (0, CAP(i) + 1.2 * np.sin(i / 13), CAP(i))))  # fmt: skip
    k.lamp("face", (18, 56, 30), (-2, 8, 16), 26000, "#FFD8A8", 14)
    return z.LOOK


CAMERAS = {
    "cel": [(0, (9, -52, 40), (-2, 180, 54), 44), (8, (6, -44, 40), (-2, 180, 54), 44)],
    "cien_na_lisciu": [(0, (2.0, 10.0, 1.2), (-1.0, 14.8, 1.9), 30), (3, (1.7, 10.5, 1.2), (-1.0, 14.8, 1.9), 30)],
    "las_wlosia": [(0, (6, 21, 1.1), (-4, 12, 4), 20), (11, (3.6, 23.5, 1.1), (-3.6, 14, 3.4), 20)],
    "pierwszy_pak": [(0, (7, 19.5, 1.7), (-1.4, 14.6, 1.7), 45)],
    "o_wlos": [(0, (6.5, 16.5, 1.5), (-1.6, 14.7, 1.9), 42)],
    "co_to_jest": [(0, (4, 27, 1.7), (-1.6, 14.6, 2.6), 24), (3, (4, 28, 1.7), (-1.6, 14.6, 3), 24), (10, (6, 37, 3), (-2.4, 9, 17), 24)],
    "nad_kwiatem": [(0, (0.6, -3, 1.6), (-1.2, 14.6, 6), 22), (11, (0.4, 4, 1.6), (-1.2, 15, 5), 22)],
    "pierwsze_ladowanie": [(0, (9, 23, 1.8), (-2.6, 16.4, 2.4), 36)],
    "sprawdzam": [(0, (14, 37, 18), (0, 10, 5.5), 26), (7, (14, 35, 16), (0.5, 10.5, 5), 28)],
    "nauka": [(0, (25, 24, 5), (0.5, 12, 5.6), 27), (10, (25, 28, 5), (0.5, 14, 5.6), 27)],
    "na_samym_skraju": [(0, (0.8, 2.5, 1.6), (4.6, 12.6, 2.4), 38)],
    "za_daleko": [(0, (40, -30, 8), (-1, 4, 18), 29)],
    "ratunek": [(0, (-17, -9, 1.3), (-7, -7, 3.4), 23), (7, (-14, 2.5, 1.3), (-5, -3, 2.6), 23)],
    "trzeci_pak": [(0, (3.6, 2.4, 1.5), (-3.4, -2.8, 1.7), 45)],
    "nie_ma_gdzie": [(0, (18, -36, 3), (-1, 2, 16), 24), (8, (9, -39, 3), (-1, 2, 16), 24)],
    "powrot_po_sladzie": [(0, (-27, -23, 6), (-5.6, -5, 3.4), 30)],
    "udalo_sie": [(0, (9, 41, 2.6), (-1, 9, 6), 26), (4, (9, 41, 2.6), (-1, 9, 6), 26), (9, (10, 48, 5), (-1.6, 4, 19), 26)],
    "do_samego_konca": [(0, (-2, -34, 37), (-2, 34, 30), 25), (3, (-2, -34, 37), (-2, 34, 30), 25), (11, (-2, -26, 53), (-2, 120, 22), 25)],
    "nastepny_krok": [(0, (17, 32, 2.6), (-2, 19.5, 4.6), 32)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
