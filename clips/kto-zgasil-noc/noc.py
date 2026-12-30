# ABOUTME: The shots of the clip "Kto zgasil noc?": the lamp rider lights the world until nobody can sleep.
# ABOUTME: Each function builds one shot and returns its look (brush, grain).
import numpy as np

import plan_nocy as plan
import swiatlo_nocy as s  # adds the library to the path
import bpy

import banka
import dziecko
import forma as f
import glowica
import jajonosz
import jazda
import kamienie
import kit as k
import olbrzym as giant
import petla
import profil
import ruch as r
import sadzonka
import swiat
import swiat_gaj
import swiat_namiot
import swiat_rownina
import swiat_sciana
import wspolne as w
import zarnik
import zyrandol

LOOK = {"brush": 3, "grain": 0.02}
NIGHT, PETROL, DUSK = "#111D2B", "#203B40", "#57495D"
TIP = np.array((8.0, -0.6, 14.2))  # end of the rod, in the axes of the rider
CORD = 4.6
BULB = CORD - 1.86  # how far the middle of the bubble is below the end of the rod


def beat(n):
    return 1 + n * r.BEAT


def lamp_rider(last, way, side=0.0, power=lambda i: 9000.0, name="hero", back=0.0):
    """The rider with the bubble on his fishing rod. The bubble swings in two bars.

    back: how far the rod leans away from the camera. The shadow of the rider then falls towards the camera."""
    root = w.rider(last, way, side, name)
    cane = k.paint(
        "rod",
        ["#3A2A1C", "#7A5C3A", "#B09468"],
        scale=2,
        ribs=0.7,
        rib_rate=5,
        rough=0.6,
    )
    x, y, z = TIP + (0, back, 0)
    path = [
        (-0.4, 0.2, 4.6, 0.13),
        (1.4, 0.2 * back, 9.5, 0.1),
        (4.6, 0.6 * back - 0.3, 13.6, 0.07),
        (x, y, z, 0.045),
    ]
    rod = k.add("rod", f.tube(path, 80, 12), cane, root)
    rod.visible_shadow = False
    hook = k.empty("hook", root, (x, y, z - CORD))
    swing = banka.build("banka", hook, top=CORD, disc=False)
    k.act(
        swing,
        last,
        rot=lambda i: (4 * r.wave(i, 1, 10), 9 * np.cos(np.pi * (i - 1) / plan.BAR), 0),
    )
    for o in s.family(swing):
        o.visible_shadow = False
    s.point("glow", power, last, swing, (0, 0, -BULB))
    return root


def night_plain(near=60, end=420, dunes=0.25):
    k.air("#2A3142", 60, 420, 1.0)  # far things melt into the night
    k.sky(
        [(0, "#2A3142"), (0.05, "#242E40"), (0.16, "#1A2838"), (0.45, NIGHT)],
        fill="#5A74A0",
        fill_strength=0.12,
    )
    k.ground(
        ["#2C3A3C", "#5A5C50", "#947C5D"],
        "#2A3142",
        near=near,
        end=end,
        dunes=dunes,
        bump=0.06,
    )
    # the camera goes 760 m away: the plain must reach behind it
    for v in k.obj("ground").data.vertices:
        for q in (0, 1):
            if abs(v.co[q]) > 14:
                v.co[q] += np.sign(v.co[q]) * 5 * (abs(v.co[q]) - 14)
    w.stars(260)
    s.moon()


def only(light, things):
    """The light falls on these things and on nothing else."""
    group = bpy.data.collections.new(f"{light.name}_receivers")
    for o in things:
        group.objects.link(o)
    light.light_linking.receiver_collection = group


FAR, NEAR = 760.0, 40.0


def dolly(cam, last, share, x, height=3.2, aim=6.6, near=None):
    """share(frame): 1 = the lamp is one point far away, 0 = the rider fills the picture. x(frame): where he is.

    near: height of the camera close to the rider; without it the height is constant."""
    up = lambda i: height + ((near or height) - height) * (1 - share(i))
    away = lambda i: NEAR * (FAR / NEAR) ** share(i)
    k.film(
        cam, last, lambda i: (x(i) + 3, -away(i), up(i)), lambda i: (x(i) + 3, 0, aim)
    )
    cam.data.clip_end = 3000


def iskra():
    last = plan.length("iskra")
    night_plain()
    way = lambda i: -20 + 0.13 * i
    lamp_rider(last, way)
    w.trail(last, way, 0, "#6A6458")
    grit = k.paint("grit", ["#2C2A26", "#5E5A4E", "#947C5D"], scale=2)
    k.add("pebbles", f.pebbles(5000, (-60, 60, -36, 40), (0.03, 0.3), seed=4), grit)
    dolly(
        k.camera((0, -40, 3), (0, 0, 6), 40),
        last,
        lambda i: 1 - r.ease(i, 10, last - 30),
        way,
    )
    return LOOK


def rozruch():
    last = plan.length("rozruch")
    night_plain()
    way = lambda i: -30 + 0.17 * i
    lamp_rider(last, way, 6)
    w.trail(last, way, 6, "#6A6458")
    SIZE = 1.25
    root = zarnik.figure()
    root.scale = (SIZE,) * 3
    k.shrink(root, SIZE)
    wake = {
        1: beat(8),
        0: beat(12),
        2: beat(16),
    }  # from left to right, when the bubble is near
    whole = lambda i: np.mean([r.ease(i, t, t + 12) for t in wake.values()])
    s.glow(
        [o for o in s.family(root) if not o.parent.name.startswith("zarnik_kula")],
        whole,
        last,
    )
    for n, t in wake.items():
        ball = k.obj(f"zarnik_kula_{n}")
        foot, late = np.array(ball.location), n == 2
        s.glow(s.family(ball), lambda i, t=t: r.ease(i, t - 4, t + 10), last)
        s.point(
            f"ember_{n}",
            lambda i, t=t: 1500 * r.ease(i, t - 4, t + 10),
            last,
            ball,
            (0, -0.4, 1.2),
            s.WAX,
            0.9,
        )
        high, fly = (4.4, 3 * r.BEAT) if late else (1.3, 2 * r.BEAT)

        def place(i, foot=foot, t=t, high=high, fly=fly, late=late):
            q = np.clip((i - t) / fly, 0, 1)
            up = 4 * high * q * (1 - q) + (1.2 if late else 0.12) * abs(
                r.ring_down(i, [(t + fly, 1)], 16 if late else 9)
            )
            return tuple(foot + (0, 0, up))

        k.act(ball, last, loc=place, rot=lambda i, t=t, fly=fly, late=late: (0, (27 if late else 4) * r.ring_down(i, [(t + fly, 1)], 15 if late else 10), 0))  # fmt: skip
    cam = k.camera((-4, -36, 3), (0, 0, 5), 38)
    k.film(
        cam,
        last,
        lambda i: (-7 + 0.03 * i, -36, 3.0),
        lambda i: (-5 + 0.028 * i, 0, 6.2),
    )
    return LOOK


def world(module, light, last):
    """A world of the library; its lamps, sky and far ground follow light(frame)."""
    before = {o for o in bpy.data.objects}
    root = module.figure()
    mine = {o for o in [root, *root.children_recursive]}
    module.mood()
    for o in set(bpy.data.objects) - before - mine:
        if o.type == "LIGHT":
            k.move(
                o.data, "energy", lambda i, q=o.data.energy: q * light(i), None, last
            )
    s.daylight(
        light,
        last,
        [o for o in set(bpy.data.objects) - before - mine if o.type == "MESH"],
    )
    s.moon()
    return root


def put(module, loc, size=1.0, turn=0.0):
    """An object of the library in the scene."""
    root = module.figure()
    root.location, root.scale, root.rotation_euler = (
        loc,
        (size,) * 3,
        (0, 0, np.radians(turn)),
    )
    k.shrink(root, size)
    return root


def below(name):
    return s.family(k.obj(name))


def child(last, place, lean, size=1.15):
    """The child at place(frame). lean(frame): 0 = awake, 1 = asleep on its side."""
    stage = k.empty("child_stage")
    figure = dziecko.figure()
    figure.parent, figure.scale = stage, (size,) * 3
    k.shrink(figure, size)
    k.act(
        stage,
        last,
        loc=place,
        rot=lambda i: (0, -40 * lean(i) + 1.5 * r.wave(i, 1) * (1 - lean(i)), 0),
    )
    for j, points in enumerate(dziecko.HORNS):
        for name in (f"horn_{j}", f"fuzz_{j}"):
            o = k.obj(name)
            far = np.linalg.norm(k.places(o) - np.array(points[0][:3]), axis=1)
            k.bend(
                o,
                "sleep",
                k.ease(far, 0.2, 3.2)[:, None] * np.array((-0.9, 0.2, -0.7)),
                lean,
                last,
            )
    return stage


def wiosna():
    last = plan.length("wiosna")
    MOSS, TURN = beat(8), beat(22)
    light = lambda i: 0.07 + 0.85 * r.ease(i, MOSS, beat(20))
    world(swiat_gaj, light, last)
    for n in range(6):
        t = beat(13 + n)
        s.glow(
            below(f"swiat_gaj_lampa_{n}_wahadlo"),
            lambda i, t=t: r.ease(i, t, t + 10),
            last,
        )
        k.act(
            k.obj(f"swiat_gaj_lampa_{n}_wahadlo"),
            last,
            rot=lambda i, n=n: (0, 3 * r.wave(i, 1, 23 * n), 0),
        )
    s.glow(below("swiat_gaj_ognik"), lambda i: r.ease(i, beat(19), beat(21)), last)
    plant = put(sadzonka, (3, 0, 0), 1.7)
    s.glow(s.family(plant), lambda i: 0.03 + 0.97 * r.ease(i, MOSS, MOSS + 20), last)
    s.point(
        "moss",
        lambda i: 2600 * r.ease(i, MOSS, MOSS + 20),
        last,
        plant,
        (0, -1.2, 3.4),
        "#ABC16D",
        0.8,
    )
    for n in range(6):  # pairs, from below
        o, t = k.obj(f"sadzonka_lisc_{n}"), beat(10 + 2 * (n // 2))
        full = np.array(o.scale)
        k.move(
            o,
            "scale",
            lambda i, t=t, q=full: tuple(q * (0.12 + 0.88 * r.pop(i, t, 5))),
            None,
            last,
        )
    way = lambda i: r.between(i, [(-60, -40.0), (MOSS, -12.0)])
    lamp_rider(last, way, -4)
    # who sits on an egg wants to sleep
    root = k.empty("sitter", loc=(15, -1, 0))
    turn = k.empty("sitter_turn", root, rot=(0, 0, -jazda.HEADING))
    jajonosz.figure().parent = turn
    turn.scale = (1.3,) * 3
    k.shrink(turn, 1.3)
    k.act(root, last, loc=lambda i: (15, -1, 0.1 * abs(r.wave(i, 2))), rot=lambda i: (0, 1.5 * r.wave(i, 1) + 14 * r.ease(i, TURN - 15, TURN - 5) * (1 - r.ease(i, TURN + 8, TURN + 25)), 180 * (1 - r.ease(i, TURN, TURN + 25))))  # fmt: skip
    cam = k.camera((0, -44, 8), (2, 0, 9), 36)
    go = lambda i: r.ease(i, 1, last)
    k.film(
        cam,
        last,
        lambda i: (-5 + 5 * go(i), -44 + 6 * go(i), 7),
        lambda i: (-3 + 5 * go(i), 0, 8.5),
    )
    return LOOK


EYE = np.array((5.0, 13.0, 0.0))  # the stone head
BIG = 2.3
WINDOW = EYE + np.array((0.0, -3.6, 3.75 * BIG))


def stones(last, shut):
    """The swarm before the window. shut(frame, place in the row 0..1): 0 = a ring round the window, 1 = a lid."""
    root = kamienie.figure()
    parts = [k.obj(name) for name in kamienie.PARTS]
    k.shrink(root, 2.0)
    order = sorted(range(len(parts)), key=lambda n: -max(parts[n].dimensions))
    rng = np.random.default_rng(5)
    for j, n in enumerate(order):
        a = j * 2.39996
        small = j == len(order) - 1
        lid = 0.0 if small else 2.5 + 2.6 * np.sqrt(j / len(order))
        ring = 6.6 + 3.2 * rng.random()
        deep, spin = rng.uniform(-0.5, 0.5), rng.uniform(-60, 60)
        turn = 13.0 if small else 2.0

        def place(i, a=a, lid=lid, ring=ring, deep=deep, j=j, small=small):
            q = shut(i, 1.0 if small else 0.9 * j / len(order), small)
            far = ring + (lid - ring) * q
            b = a + 0.9 * (1 - q) + 0.0025 * i * (1 - q)
            x, z = far * np.cos(b), 1.1 * far * np.sin(b)
            return tuple(
                WINDOW
                + (
                    x,
                    deep - 0.6 * (1 - q),
                    max(z, 0.9 - WINDOW[2]) + 0.15 * r.wave(i, 1, 13 * j),
                )
            )

        k.act(
            parts[n],
            last,
            loc=place,
            rot=lambda i, q=spin: (0, q * i / last, 0),
            size=lambda i, q=turn: q,
        )


def stone_eye(last, light, lamp):
    world(swiat_sciana, light, last)
    head = put(glowica, tuple(EYE), BIG)
    s.glow(s.family(head), lamp, last)
    k.act(
        k.obj("glowica_wahadlo"),
        last,
        rot=lambda i: (0, 17 * lamp(i) * np.cos(np.pi * (i - 9) / plan.BAR), 0),
    )
    s.point(
        "eye",
        lambda i: 9000 * lamp(i),
        last,
        k.obj("glowica_wahadlo"),
        (0, 0, -2.2),
        s.WAX,
        0.5,
    )


def oko():
    last = plan.length("oko")
    WAKE = beat(5)
    lamp = lambda i: r.ease(i, WAKE, WAKE + 15)
    stone_eye(last, lambda i: 0.05 + 0.45 * r.ease(i, WAKE, last), lamp)
    stones(
        last,
        lambda i, row, small: (
            1 - r.ease(i, WAKE + 60 * (1 - row), WAKE + 60 * (1 - row) + 40)
        ),
    )
    way = lambda i: r.between(i, [(-60, -40.0), (WAKE + 20, -15.0)])
    lamp_rider(last, way, -2)
    cam = k.camera((0, -44, 6), (0, 0, 9), 36)
    go = lambda i: r.ease(i, beat(10), last + 25)
    k.film(cam, last, lambda i: tuple(np.array((-2, -44, 6)) * (1 - go(i)) + (WINDOW + (0, -5, 0)) * go(i)), lambda i: tuple(np.array((-1, 0, 9)) * (1 - go(i)) + (WINDOW + (0, 20, 0)) * go(i)))  # fmt: skip
    return LOOK


def zacmienie():
    last = plan.length("zacmienie")
    LATE = beat(17)
    left = lambda i: (
        1 - 0.75 * r.ease(i, beat(2), beat(12)) - 0.22 * r.ease(i, LATE, LATE + 14)
    )
    stone_eye(
        last,
        lambda i: 0.05 + 0.75 * left(i),
        lambda i: 1 - 0.95 * r.ease(i, LATE - 6, LATE + 4),
    )

    def shut(i, row, small):
        t = LATE - 22 if small else beat(1 + round(10 * row / 0.9))
        return r.ease(i, t, t + (24 if small else 32))

    stones(last, shut)
    way = lambda i: -15 + 1.5 * r.ease(i, 20, 60)
    lamp_rider(last, way, -2, lambda i: 5000.0)
    cam = k.camera((0, -40, 7), (1, 0, 9), 36)
    go = lambda i: r.ease(i, 1, last)
    k.film(
        cam,
        last,
        lambda i: (-2 + 1 * go(i), -44 + 5 * go(i), 6 + 1.0 * go(i)),
        lambda i: (-1 + 1 * go(i), 0, 8.8),
    )
    return LOOK


def swieto():
    last = plan.length("swieto")
    first = beat(4)
    light = lambda i: 0.06 + 0.2 * r.ease(i, first, beat(20))
    world(swiat_namiot, light, last)
    SIZE = 2.1
    lamp = put(zyrandol, (8, 16, 12.5), SIZE)
    discs = {o for name in zyrandol.PARTS for o in below(name)}
    s.glow(
        [o for o in s.family(lamp) if o not in discs],
        lambda i: r.ease(i, first, beat(12)),
        last,
    )
    for n in range(7):
        t, o = beat(4 + 2 * n), k.obj(f"zyrandol_tarcza_{n}")
        s.glow(s.family(o), lambda i, t=t: r.ease(i, t, t + 8), last)
        k.act(o, last, rot=lambda i, t=t, n=n: (3 * r.ease(i, t, t + 20) * r.wave(i, 1, 9 * n), 13 * r.ease(i, t, t + 30) * r.wave(i, 1, 6 * n), 0))  # fmt: skip
        x, y, z = zyrandol.DISCS[n][0]
        s.point(
            f"paper_{n}",
            lambda i, t=t: 900 * r.ease(i, t, t + 8),
            last,
            lamp,
            (x, y - 1.2, z),
            s.WAX,
            0.6,
        )
    way = lambda i: r.between(i, [(-90, -34.0), (beat(6), -5.0)])
    lamp_rider(last, way, 0, lambda i: 14000 - 9000 * r.ease(i, beat(6), beat(12)))
    # a low lamp throws his shadow on the cloth; it sways, so the shadow dances
    low = s.point(
        "dance", lambda i: 42000 * r.ease(i, beat(6), beat(12)), last, size=0.3
    )
    k.move(low, "location", lambda i: (way(i) + 7 + 3.0 * r.wave(i, 1) * r.ease(i, beat(6), beat(12)), -11, 1.6 + 1.2 * abs(r.wave(i, 1))), None, last)  # fmt: skip
    only(low, [k.obj("swiat_namiot_sciany"), k.obj("swiat_namiot_sufit")])
    for o in s.family(lamp):
        o.visible_shadow = False
    cam = k.camera((0, -44, 8), (0, 0, 9), 32)
    a = lambda i: np.radians(24 - 40 * r.ease(i, 30, last + 20))
    k.film(
        cam,
        last,
        lambda i: (44 * np.sin(a(i)), -44 * np.cos(a(i)), 7),
        lambda i: (-1 + 2 * r.ease(i, 1, last), 4, 10.5),
    )
    return LOOK


def poludnie():
    last = plan.length("poludnie")
    FLAME, ARC, SUN = beat(5), beat(8), beat(10)
    light = lambda i: (
        0.1 + 0.25 * r.ease(i, FLAME, ARC) + 1.5 * r.ease(i, SUN, beat(20))
    )
    world(swiat_rownina, light, last)
    face = put(profil, (-17, 8, 0), 1.8, 12)
    s.glow(s.family(face), lambda i: r.ease(i, FLAME, FLAME + 12), last)
    k.act(
        k.obj("profil_plomien"),
        last,
        size=lambda i: 0.05 + 1.55 * r.pop(i, FLAME, 6),
        rot=lambda i: (
            0,
            6 * r.wave(i, 3) - 45 * (1 - r.ease(i, FLAME + 8, FLAME + 32)),
            0,
        ),
    )
    s.point(
        "candle",
        lambda i: 3000 * r.ease(i, FLAME, FLAME + 12),
        last,
        k.obj("profil_plomien"),
        (0, -0.9, 0.3),
        "#FFB060",
        0.4,
    )
    SIZE = 2.7
    loop = put(petla, (18, 22, 0), SIZE)
    s.glow(s.family(loop), lambda i: r.ease(i, ARC, SUN), last)
    arc = k.obj("petla_luk")
    rest = np.array(arc.location)
    k.act(arc, last, loc=lambda i: tuple(rest + (0.3 * r.ease(i, ARC, SUN), 0, 1.5 * r.ease(i, ARC, SUN + 20))), rot=lambda i: (0, 16 * r.ease(i, ARC, SUN + 20), 0))  # fmt: skip
    for name, out, t in (
        ("gora", (1.6, 0, 3.4), SUN),
        ("dol", (-3.6, -0.5, 5.6), SUN + 30),
    ):
        sun = k.obj(f"petla_slonce_{name}")
        home = np.array(sun.location)
        go = lambda i, t=t: r.ease(i, t, t + 120)
        k.act(
            sun,
            last,
            loc=lambda i, h=home, o=out, go=go: tuple(h + np.multiply(o, go(i))),
            size=lambda i, go=go: 1 + 3.4 * go(i),
        )
        s.point(
            f"sun_{name}",
            lambda i, go=go: 26000 * go(i),
            last,
            sun,
            (0, -0.8, 0),
            "#FFE8B8",
            0.6,
        )
    way = lambda i: r.between(i, [(-60, -26.0), (beat(8), -4.0)])
    lamp_rider(last, way, -6)
    cam = k.camera((0, -40, 5), (0, 0, 9), 36)
    go = lambda i: r.ease(i, beat(4), last)
    k.film(
        cam,
        last,
        lambda i: (-6 + 6 * go(i), -36 - 24 * go(i), 5 + 2 * go(i)),
        lambda i: (-7 + 7 * go(i), 0, 8 + 6 * go(i)),
    )
    return LOOK


def bezsennosc():
    last = plan.length("bezsennosc")
    tent = world(swiat_namiot, lambda i: 0.12, last)
    for o in s.family(tent):
        o.visible_shadow = False  # the white lamp is above the cloth
    SIZE, N, HIGH_UP = 2.4, 0, 14.5
    lamp = put(zyrandol, (0, 0, 0), SIZE)
    x, y, z = zyrandol.DISCS[N][0]
    lamp.location = (-x * SIZE, 4 - y * SIZE, HIGH_UP - z * SIZE)
    for o in s.family(lamp):
        # one disc is enough: the others would hide the child
        o.hide_render = o not in below(f"zyrandol_tarcza_{N}")
    TURN = beat(22)
    # the shadow waits, the child lies down, the shadow runs away; three times, faster and faster
    REST = [(beat(6), -30.0), (beat(8), 30.0), (beat(13), 30.0), (beat(15), -22.0), (beat(18), -22.0), (beat(19), 0.0)]  # fmt: skip
    swing = lambda i: r.between(i, REST) + 1.5 * r.wave(i, 1)
    k.act(
        k.obj(f"zyrandol_tarcza_{N}"),
        last,
        rot=lambda i: (0, swing(i), 90 * r.ease(i, TURN, TURN + 24)),
    )
    top = np.array((0.0, -9.0, 32.0))
    s.point("white", lambda i: 80000.0, last, None, tuple(top), "#FFF0D0", 0.25)
    cord = (zyrandol.TOP - z) * SIZE

    def shade(i):
        """Where the shadow of the disc lies on the ground."""
        a = np.radians(swing(i))
        d = np.array((-cord * np.sin(a), 4.0, HIGH_UP + cord * (1 - np.cos(a))))
        return top + (d - top) * top[2] / (top[2] - d[2])

    # the child stays visible in the shadow
    soft = s.point("soft", lambda i: 5000.0, last, None, (-8, -26, 12), "#FFE0B8", 2)
    TRIES = [
        (beat(2), beat(6) + 4),
        (beat(10), beat(13) + 4),
        (beat(16), beat(18) + 4),
        (beat(20), TURN + 8),
    ]
    asleep = lambda i: sum(
        0.9 * r.ease(i, a, a + 22) * (1 - r.ease(i, b, b + 9)) for a, b in TRIES
    )
    child(
        last,
        lambda i: (
            shade(i - 15)[0],
            shade(i)[1] - 1.0,
            0.85 * abs(np.sin(np.pi * i / 10)) * (abs(swing(i) - swing(i - 15)) > 3.5),
        ),
        asleep,
        1.5,
    )
    only(soft, [o for o in s.family(k.obj("child_stage")) if o.type == "MESH"])
    put(profil, (-23, 17, 0), 2.0, 20)
    cam = k.camera((0, -32, 7), (0, 6, 7.2), 30)
    k.film(cam, last, lambda i: (0, -32, 7), lambda i: (0, 6, 7.2))
    return LOOK


HOME = (-10.0, 0.0, 0.0)  # where the child sleeps
OPEN, SHUT = 6.0, -4.8  # the rider: far from the child, and with his shadow on it
SIDE, BACK = (
    2.5,
    3.6,
)  # he rides behind the child, the lamp hangs behind him: his shadow falls on the child
ABOVE = ((-1, -37, 16), (-1, 0, 5.4))  # the camera sees the shadow on the ground


def covered(way):
    """How much of the child is in the shadow of the rider at x = way(frame). The child is a little late."""
    return lambda i: 1 - r.ease(way(i - 8), SHUT + 1.0, SHUT + 6.5)


def child_light(last, way):
    """The child is bright when the shadow of the rider at x = way(frame) is not on it."""
    lamp = s.point("awake", lambda i: 60 + 5000 * r.ease(way(i), SHUT + 0.5, SHUT + 5.5), last, None, (-6, -20, 13), "#FFDCA8", 2)  # fmt: skip
    only(lamp, [o for o in s.family(k.obj("child_stage")) if o.type == "MESH"])


def look_back(last, *spans):
    """The rider turns his head to the child between the frames of each span."""
    turn = lambda i: sum(
        r.ease(i, a, a + 12) * (1 - r.ease(i, b, b + 12)) for a, b in spans
    )
    k.act(k.obj("gaze"), last, rot=lambda i: (0, 18 * turn(i), -150 * turn(i)))


def proba():
    last = plan.length("proba")
    world(swiat_namiot, lambda i: 0.09, last)
    way = lambda i: r.between(i, [(beat(3), OPEN), (beat(6), SHUT), (beat(10), SHUT), (beat(12), OPEN), (beat(16), OPEN), (beat(19), SHUT), (beat(22), SHUT), (beat(24), OPEN)])  # fmt: skip
    lamp_rider(last, way, SIDE, lambda i: 16000.0, back=BACK)
    child(last, lambda i: HOME, covered(way))
    child_light(last, way)
    look_back(last, (beat(12), beat(16)), (beat(20), beat(22)), (beat(24), beat(28)))
    k.camera(*ABOVE, 36)
    return LOOK


def koldra():
    last = plan.length("koldra")
    world(swiat_namiot, lambda i: 0.05, last)
    way = lambda i: r.between(i, [(20, OPEN - 1), (120, SHUT)])
    lamp_rider(last, way, SIDE, lambda i: 16000.0, back=BACK)
    child(last, lambda i: HOME, lambda i: covered(way)(i - 15))
    child_light(last, way)
    face = put(profil, (-19, 14, 0), 1.5, 15)
    s.glow(s.family(face), lambda i: 0.6, last)
    # the profile lies down first, the child does the same
    k.act(face, last, rot=lambda i: (0, -50 * r.ease(i, 40, 78), 15))
    k.act(
        k.obj("profil_plomien"),
        last,
        rot=lambda i: (0, 18 * r.ease(i, 90, 150) + 3 * r.wave(i, 1), 0),
    )
    cam = k.camera(*ABOVE, 36)
    go = lambda i: r.ease(i, 125, last + 40)
    k.film(cam, last, lambda i: tuple(np.array(ABOVE[0]) + np.array((-9, 13, -5)) * go(i)), lambda i: tuple(np.array(ABOVE[1]) + np.array((-9, 0, -1)) * go(i)))  # fmt: skip
    return LOOK


def dyzur():
    last = plan.length("dyzur")
    night_plain()
    way = lambda i: r.between(i, [(15, SHUT), (52, OPEN), (80, OPEN), (125, SHUT)])
    lamp_rider(
        last, way, SIDE, lambda i: 16000 - 7000 * r.ease(i, 130, last), back=BACK
    )
    child(last, lambda i: HOME, covered(way))
    child_light(last, way)
    look_back(last, (55, 90))
    grit = k.paint("grit", ["#2C2A26", "#5E5A4E", "#947C5D"], scale=2)
    k.add("pebbles", f.pebbles(5000, (-60, 60, -36, 40), (0.03, 0.3), seed=4), grit)
    dolly(k.camera((0, -40, 3), (0, 0, 6), 40), last, lambda i: r.ease(i, 130, last), lambda i: SHUT - 3 * (1 - r.ease(i, 130, last)), near=14)  # fmt: skip
    return LOOK


def olbrzym():
    last = plan.length("olbrzym")
    far = "#D8B884"
    k.sky(
        [(0, far), (0.06, "#D0A078"), (0.2, "#8E7C78"), (0.5, "#4A5A68")],
        fill="#B8A890",
        fill_strength=0.5,
    )
    k.ground(
        ["#5A4A3A", "#94805E", "#C8B084"], far, near=60, end=260, dunes=0.1, bump=0.04
    )
    shore = k.empty("shore")
    swiat.sea(shore, far, near=8)
    FIRST, SECOND = beat(12), beat(18)
    left = lambda i: (
        1 - 0.55 * r.ease(i, FIRST - 20, FIRST) - 0.27 * r.ease(i, SECOND - 20, SECOND)
    )
    s.daylight(left, last, [o for o in bpy.data.objects if o.type == "MESH"])
    loop = petla.figure()
    loop.location, loop.scale = (10, 95, -20), (6.5,) * 3
    k.shrink(loop, 6.5)
    s.glow([o for o in s.family(loop) if "slonce" not in o.parent.name], left, last)
    # the two suns stay as big as at noon
    for name, out in (("gora", (0.8, 0, 2.0)), ("dol", (-2.2, -0.5, 3.4))):
        sun = k.obj(f"petla_slonce_{name}")
        sun.location, sun.scale = np.array(sun.location) + out, (3.4,) * 3
    body = giant.figure()
    rise = k.empty("rise")
    body.parent = rise
    k.act(
        rise,
        last,
        loc=lambda i: (13, 62, -52 * (1 - r.ease(i, 20, SECOND))),
        size=lambda i: 5.2,
    )
    k.move(
        k.lamp("sun", (30, -40, 50), (0, 20, 10), 90000, "#FFE0A8", 8).data,
        "energy",
        lambda i: 90000 * left(i),
        None,
        last,
    )
    night = k.lamp("night", (50, 0, 60), (13, 62, 15), 1, "#8AA4D8", 10)
    k.move(
        night.data,
        "energy",
        lambda i: 90000 * r.ease(i, SECOND - 20, SECOND),
        None,
        last,
    )
    way = lambda i: -20 + 0.02 * i
    lamp_rider(last, way, -6)
    cam = k.camera((0, -52, 6), (0, 0, 13), 34)
    k.film(
        cam,
        last,
        lambda i: (-4 + 0.02 * i, -52, 6),
        lambda i: (-2 + 0.015 * i, 0, 13.5),
    )
    return LOOK


SHOTS = {name: globals()[name] for name in plan.SHOTS if name in globals()}
