# ABOUTME: The clip "Jezdziec na glowie": the slowest traveller takes along those who raced and stopped.
# ABOUTME: The giant head glides to +x; its eyes are 3 sizes above the ground.
import numpy as np

import budowle
import filmy
import rzezba  # noqa: F401
import forma as f
import jajonosz
import jezdziec_glowy as jg
import kit as k
import ruch as r
import wiertacz
import wspolne as w
import zakapturzony

FILM = "jezdziec"
LOOK = {"brush": 3, "grain": 0.02}
S = 7.0  # size of the head
TALL = 5.8 * S  # from the ground to the highest spine
MIST = "#7FA398"
WHEELS = {c: [f"{c}_rear", f"{c}_front"] for c in "wjzd"}


def evening(near=60, end=330, scroll=None):
    far = "#DDB184"
    k.sky(
        [
            (-0.05, far),
            (0, far),
            (0.05, "#E2A878"),
            (0.15, "#BC8468"),
            (0.3, "#84645E"),
            (0.5, "#51474E"),
        ],
        fill="#8E8A92",
        fill_strength=0.42,
    )
    k.ground(
        ["#3E5E56", "#64877A", "#93AE98"],
        far,
        near=near,
        end=end,
        dunes=0.3,
        bump=0.08,
        streaks=0.25,
        scroll=scroll,
    )


def lights(x=0.0, power=1.0):
    k.lamp("key", (x + 40, -60, 52), (x, 0, 24), 125000 * power, "#FFD6A2", 12)
    k.lamp("rim", (x - 40, 30, 44), (x, 0, 28), 62000 * power, "#FF9E68", 12)
    k.lamp("cold", (x - 50, -44, 20), (x, 0, 18), 30000 * power, "#7FB8B0", 16)


def mist(last, x=0.0, wide=26.0, seed=1, count=26, strength=0.5):
    """Mist round the neck of the giant."""
    rng = np.random.default_rng(seed)
    puffs = []
    for i in range(count):
        a = r.TAU * i / count
        place = (
            x + wide * np.cos(a) * rng.uniform(0.7, 1.15),
            0.55 * wide * np.sin(a) * rng.uniform(0.7, 1.15) - 3,
            rng.uniform(-1.5, 1.5),
        )
        size = rng.uniform(0.8, 1.4) * np.array((9.0, 6.0, 2.6))
        puffs.append(
            (place, size, (rng.uniform(-6, 2), rng.uniform(-1, 1), rng.uniform(0, 1.2)))
        )
    w.cloud("mist", last, puffs, MIST, strength)


def giant(last, x, z=lambda i: 0.0, turn=lambda i: 0.0, wave=1.0):
    """The head and its rider. x, z, turn: functions of the frame."""
    root = jg.figure(S)
    k.act(
        root,
        last,
        loc=lambda i: (x(i), 0, z(i) + 0.35 * r.wave(i, 1)),
        rot=lambda i: (0, 0.8 * r.wave(i, 1, 30), turn(i)),
    )
    # the rider moves on the beat, his spines answer later
    body = k.obj("rust_rider")
    k.sway(
        body,
        loc=lambda i: (0, 0, 0.012 * r.thump(i)),
        rot=lambda i: (
            1.2 * r.wave(i, 2, 9),
            1.8 * wave * r.wave(i, 2) + 0.8 * r.thump(i),
            3 * wave * r.wave(i, 1),
        ),
    )
    spines = k.obj(jg.SPINES)
    s = np.array([q.value for q in spines.data.attributes["s"].data])[:, None]
    chance = np.array([q.value for q in spines.data.attributes["c"].data])[:, None]
    k.bend(
        spines,
        "back",
        s**1.6 * np.array((-0.16, 0, -0.12)),
        lambda i: r.drag(i, 5) - 0.5,
    )
    k.bend(
        spines,
        "side",
        s**1.6 * np.hstack([0 * chance, 0.3 * (chance - 0.5), 0.12 * (0.5 - chance)]),
        lambda i: r.wave(i, 5, 4),
    )
    threads = k.obj("r_threads")
    s = np.array([q.value for q in threads.data.attributes["s"].data])[:, None]
    k.bend(
        threads,
        "side",
        s**1.4 * np.array((0.05, 0.22, 0.08)),
        lambda i: r.wave(i, 3, 8),
    )
    return root


def breath(last, bars=2.0, strength=1.0, start=1):
    """One slow breath of the mask in two bars: 0 = empty, 1 = full."""
    return lambda i: strength * 0.5 * (1 - np.cos(r.TAU * (i - start) / (bars * r.BAR)))


# the camera of the first and of the last picture
EYE, AIM, LENS = (4.0, -118.0, 9.0), (4.0, 0.0, 22.0), 42


def wzgorze():
    last = filmy.length(FILM, "wzgorze")
    evening()
    rise = lambda i: -(TALL + 2) * (1 - r.ease(i, -30, last + 14))
    giant(last, lambda i: -6 + 0.03 * i, rise)
    mist(last, 0, 24, count=30, strength=0.6)
    lights()
    cam = k.camera(EYE, AIM, LENS)
    go = lambda i: r.ease(i, 30, last + 40)
    k.film(
        cam,
        last,
        lambda i: tuple(np.array(EYE) + np.array((6, 34, -2)) * go(i)),
        lambda i: tuple(np.array(AIM) + np.array((1, 0, 2.5)) * go(i)),
    )
    return LOOK


def wedrowka():
    last = filmy.length(FILM, "wedrowka")
    evening(scroll=(-22, 0))
    giant(last, lambda i: 0.0)
    mist(last, 0, 24, 3)
    lights()
    # far hills of roots, slower than the ground
    k.air("#DDB184", 100, 380, 0.88)
    far = k.paint("tower_far", ["#6A4A3A", "#8C6850"], scale=0.2, rough=0.9)
    k.air()
    for i, (x, y, h) in enumerate(
        ((-60, 210, 26), (44, 240, 34), (150, 220, 24), (96, 260, 46))
    ):
        o = k.add(
            f"far_{i}",
            f.upright(
                f.lathe(
                    [(0, 1.0), (0.3, 0.45), (0.7, 0.26), (0.9, 0.3), (1.0, 0.0)],
                    50,
                    30,
                    relief=f.folds(5, 0.2, i),
                )
            ),
            far,
            None,
            size=(0.4 * h, 0.4 * h, h),
        )
        k.act(o, last, loc=lambda j, x=x, y=y, h=h: (x - 0.05 * j, y, -0.22 * h))
    cam = k.camera((26, -82, 18), (3, 0, 24), 42)
    k.film(
        cam,
        last,
        lambda i: r.between(
            i, [(1, (28.0, -84.0, 15.0)), (last + 30, (2.0, -80.0, 24.0))]
        ),
        lambda i: r.between(i, [(1, (3.0, 0.0, 23.0)), (last + 30, (1.0, 0.0, 25.0))]),
    )
    return LOOK


def wyscig():
    last = filmy.length(FILM, "wyscig")
    evening()
    giant(last, lambda i: -12 + 0.05 * i)
    mist(last, 0, 24, 5)
    lights()
    cam = k.camera((10, -72, 3.4), (6, 0, 17), 34)
    V = r.V * 1.35
    way = lambda at, speed=1.0: lambda i: V * speed * (i - at)
    hero = way(150, 0.95)
    w.rider(last, hero, -27)
    w.trail(last, hero, -27, "#C6BC9C")
    w.racer(wiertacz, last, way(70, 1.1), -21, WHEELS["w"])
    w.racer(jajonosz, last, way(215, 1.0), -23, WHEELS["j"])
    w.racer(zakapturzony, last, way(262, 1.2), -30, WHEELS["z"])
    grit = k.paint("grit", ["#3A4A40", "#7A8A78", "#B8B89C"], scale=2)
    k.add("pebbles", f.pebbles(6000, (-60, 70, -52, 20), (0.03, 0.3), seed=4), grit)
    k.film(
        cam,
        last,
        lambda i: (10 + 4 * r.ease(i, 1, last), -72, 3.4),
        lambda i: (6 + 4 * r.ease(i, 1, last), 0, 17),
    )
    return LOOK


def oddech():
    last = filmy.length(FILM, "oddech")
    evening(scroll=(-22, 0))
    giant(last, lambda i: 0.0)
    full = breath(last)
    for name in ("mask_can", "mask_grille", "mask_dark", "mask_rims"):
        o = k.obj(name)
        k.bend(o, "breath", k.places(o) * (0.035, 0.05, 0.035), full, last)
    face = k.obj("g_face")
    v = k.places(face)
    neck = (
        np.exp(-(((v[:, 2] + 1.5) / 0.6) ** 2))[:, None]
        * (v - (0, 0.4, 0))
        * (0.06, 0.06, 0)
    )
    k.bend(face, "breath", neck, full, last)
    # dust goes in through the grille and comes out slower
    rng = np.random.default_rng(4)
    air = k.haze("breath_air", "#B8AE98")
    ball = f.ball(1.0, steps=20, sides=20)
    k_mouth = np.array((0.9 * S + 0.72 * S, 0, 3 * S - 0.55 * S))
    for j in range(30):
        o = k.add(f"breath_{j}", ball, air, None, rot=rng.uniform(0, 360, 3))
        o.visible_shadow = False
        spread = rng.normal(0, 1, 3) * (2, 3.2, 3.0) + (rng.uniform(4, 13), 0, 0)

        def far(i, j=j):
            """0 = at the grille, 1 = far away."""
            return np.clip(1 - 1.25 * full(i + 3 * (j % 7) - 9), 0, 1)

        k.act(
            o,
            last,
            loc=lambda i, q=spread, d=far: tuple(k_mouth + q * d(i)),
            size=lambda i, d=far: 0.5 + 1.9 * d(i),
        )
        k.move(
            o,
            "color",
            lambda i, d=far: (
                1,
                1,
                1,
                0.2 * r.ease(d(i), 0.02, 0.3) * (1 - 0.75 * r.ease(d(i), 0.5, 1)),
            ),
            None,
            last,
        )
    lights()
    k.lamp("glass_light", (34, -30, 34), (9, 0, 20), 16000, "#BFE8F0", 6)
    cam = k.camera((30, -34, 19), (7, 0, 19), 50)
    k.film(
        cam,
        last,
        lambda i: r.between(
            i, [(1, (33.0, -30.0, 16.0)), (last + 40, (17.0, -39.0, 21.0))]
        ),
        lambda i: r.between(i, [(1, (8.0, 0.0, 18.6)), (last + 40, (4.5, 0.0, 20.5))]),
    )
    return LOOK


def cien():
    last = filmy.length(FILM, "cien")
    evening(70, 380)
    giant(last, lambda i: -34 + 0.115 * i, turn=lambda i: 0.0)
    k.act(
        k.obj("r_arm_-1"),
        last,
        rot=lambda i: (
            0,
            -118 * r.ease(i, 120, 150) * (1 - r.ease(i, 235, 265))
            + 9 * r.wave(i, 16) * r.ease(i, 140, 150) * (1 - r.ease(i, 230, 240)),
            0,
        ),
    )
    mist(last, -10, 26, 7, 30)
    castle = budowle.castle()
    castle.scale = (5.6,) * 3
    k.shrink(castle, 5.6)
    k.act(
        castle,
        last,
        loc=lambda i: (24 - 0.05 * i, 12, 62 + 0.9 * r.wave(i, 1, 40)),
        rot=lambda i: (0, 0, 14 - 10 * i / last),
    )
    roots = [f.tube([(x, 0, 1.0, 0.1), (x + 0.1, 0, -0.6, 0.07), (x - 0.1, 0.1, -2.0 - q, 0.03), (x, 0, -2.6 - q, 0.005)], 80, 10, relief=f.folds(7, 0.3, i))
             for i, (x, q) in enumerate(((-0.45, 0.3), (0.0, 0.9), (0.3, 0.1), (0.62, 0.6)))]  # fmt: skip
    k.add(
        "castle_roots",
        f.gather(roots),
        k.obj("castle_trunks").data.materials[0],
        castle,
        loc=(0, 0, -1.6),
    )
    # who raced, has stopped here
    for module, args, x, y, z, turn, lean in (
        (wiertacz, (False,), 6, -36, 0.7, 24, 76),
        (jajonosz, (False, False), 27, -34, -0.7, 160, -20),
    ):
        parked = module.figure(*args)
        parked.location, parked.rotation_euler = (x, y, z), np.radians((lean, 0, turn))
    grit = k.paint("grit", ["#3A4A40", "#7A8A78", "#B8B89C"], scale=2)
    k.add("pebbles", f.pebbles(6000, (-50, 70, -66, 10), (0.03, 0.3), seed=4), grit)
    lights(4, 0.9)
    k.lamp("up", (10, -84, 3), (20, 20, 66), 60000, "#E8B088", 20)
    cam = k.camera((12, -112, 5), (6, 0, 39.5), 25)
    k.film(
        cam,
        last,
        lambda i: (8 + 3 * r.ease(i, 1, last), -114 + 8 * r.ease(i, 1, last), 5),
        lambda i: (4 + 4 * r.ease(i, 1, last), 0, 39.5),
    )
    return LOOK


def ratunek():
    last = filmy.length(FILM, "ratunek")
    evening(70, 380)
    STOP, HOLD, UP = 70, 150, 176
    come = lambda i: r.between(i, [(-60, -58.0), (150, -21.0), (last + 60, -17.0)])
    giant(last, come)
    mist(last, -22, 24, 9)
    hang = lambda i: r.ease(i, UP, last - 12)
    way = lambda i: r.between(i, [(-60, -26.0), (STOP, 9.0)])
    hero = w.rider(last, way, -14)
    # the last metres with a sick engine; then the rider lifts him up
    path = [
        (9.0, -14, 0),
        (7.0, -17, 7),
        (1.0, -21, 19),
        (-13.0, -22, 33),
        (-28.0, -9, 37),
    ]
    line = f.curve(path, 200)
    spot = lambda i: line[min(int(hang(i) * 199), 199)]
    hero.animation_data_clear()
    k.act(hero, last, loc=lambda i: (way(i), -14, 0) if i < UP else tuple(spot(i)),
          rot=lambda i: (5 * np.sin(0.09 * i) * hang(i), -13 * r.ease(i, UP, UP + 20) + 6 * r.ring_down(i, [(STOP, 1)], 9), 0))  # fmt: skip
    machine = k.obj("machine")
    machine.animation_data_clear()
    k.act(
        machine,
        last,
        loc=lambda i: (
            0,
            0,
            r.heave(i) * (1 - r.ease(i, STOP - 25, STOP + 5))
            + 0.12 * r.ring_down(i, [(24, 1), (39, 1), (54, 1)], 5, 1.1),
        ),
    )
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: r.between(
            i,
            [
                (STOP, (0, 0, 0)),
                (STOP + 16, (0, 26, 0)),
                (118, (0, 26, 0)),
                (146, (0, -32, 105)),
                (last, (0, -30, 105)),
            ],
        ),
    )
    w.trail(last, way, -14, "#C6BC9C", lambda i: 1 - r.ease(i, 20, STOP))
    smoke = [
        (
            (8.0 + 0.6 * np.sin(j), -13.2, 3.2 + 0.0 * j),
            (0.8, 0.8, 0.7),
            (-3.0 - j * 0.35, 1, 6 + 1.4 * j),
        )
        for j in range(12)
    ]
    w.cloud("smoke", last, smoke, "#5A554E", 0.5)
    for j in range(12):
        o = k.obj(f"smoke_{j}")
        k.act(
            o,
            last,
            size=lambda i, j=j: (
                0.1 + 2.0 * r.ease(i, STOP - 30 + 6 * j, STOP + 70 + 6 * j)
            ),
        )
    # one long spine comes down like a rope; its end follows the hook on the machine
    dark = k.obj(jg.SPINES).data.materials[0]
    n = 90
    form = f.tube(
        [(0, 0, 0, 0.36), (0, 0, 1, 0.3), (0, 0, 2, 0.22), (0, 0, 3, 0.16)],
        n,
        14,
        relief=f.folds(9, 0.12, 3),
    )
    rope = k.add("rope", form, dark)
    rest = k.places(rope).copy()
    t = np.clip(rest[:, 2] / 3, 0, 1)
    top = lambda i: np.array((come(i) - 0.5 * S, -0.4 * S, 5.0 * S + 1.0))

    def hook(i):
        if i >= HOLD:
            return (np.array((way(i), -14, 0.0)) if i < UP else np.array(spot(i))) + (
                1.2,
                0,
                4.2,
            )
        reach = r.ease(i, 88, HOLD)
        return (
            (top(i) + (-7, -3, 9)) * (1 - reach)
            + np.array((way(i), -14, 0.0)) * reach
            + np.array((1.2, 0, 4.2)) * reach
        )

    # shape keys on some frames, melted into each other
    rope.shape_key_add(name="rest")
    marks = list(range(1, last + 1, 6)) + [last]
    for m in marks:
        a, b = top(m), hook(m)
        middle = (a + b) / 2 + (0, -3, 5 * (1 - hang(m)) + 3)
        q = (
            (1 - t)[:, None] ** 2 * a
            + (2 * t * (1 - t))[:, None] * middle
            + (t**2)[:, None] * b
        )
        q = q + (rest - np.stack([0 * t, 0 * t, 3 * t], -1)) * (1, 1, 0) @ np.array(
            [[1, 0, 0.4], [0, 1, 0.4], [0, 0, 1]]
        )
        key = rope.shape_key_add(name=f"at_{m}")
        key.points.foreach_set("co", q.astype(np.float32).ravel())
    for j, m in enumerate(marks):
        before, later = marks[max(j - 1, 0)], marks[min(j + 1, len(marks) - 1)]

        def share(i, m=m, before=before, later=later):
            if i <= m:
                return 1.0 if m == before else max(1 - (m - i) / (m - before), 0.0)
            return 1.0 if m == later else max(1 - (i - m) / (later - m), 0.0)

        k.move(rope.data.shape_keys, f'key_blocks["at_{m}"].value', share, None, last)
    k.show(rope, last, 84)
    grit = k.paint("grit", ["#3A4A40", "#7A8A78", "#B8B89C"], scale=2)
    k.add("pebbles", f.pebbles(6000, (-50, 60, -52, 10), (0.03, 0.3), seed=4), grit)
    lights(-8, 0.9)
    k.lamp("hero_light", (16, -40, 18), (8, -14, 3), 9000, "#FFD6A2", 6)
    cam = k.camera((10, -52, 3.2), (6, -14, 5), 36)
    k.film(cam, last, lambda i: r.between(i, [(1, (9.0, -50.0, 3.0)), (STOP, (9.0, -48.0, 3.0)), (HOLD, (8.0, -76.0, 6.0)), (last, (2.0, -92.0, 14.0))]),
           lambda i: r.between(i, [(1, (4.0, -14.0, 5.0)), (STOP, (6.0, -14.0, 5.0)), (HOLD, (-6.0, 0.0, 19.0)), (last, (-10.0, 0.0, 26.0))]))  # fmt: skip
    return LOOK


def razem():
    last = filmy.length(FILM, "razem")
    evening()
    x = lambda i: 8 + 0.03 * i
    sink = lambda i: -(TALL + 2) * r.ease(i, 60, last + 12)
    root = giant(last, x, sink)
    # they all sit round the rider: the hero and all who raced
    import jazda
    import jezdziec

    for figure, place, lean in (
        (jezdziec.figure, (-0.9, -0.2, 3.98), -36),
        (wiertacz.figure, (-1.3, 0.1, 3.42), -64),
        (jajonosz.figure, (0.6, -0.22, 3.8), 34),
        (zakapturzony.figure, (1.45, -0.1, 3.05), 4),
    ):
        seat = k.empty("guest", root, place, rot=(0, lean, 0), size=1 / S)
        spin = k.empty("guest_turn", seat, rot=(0, 0, -jazda.HEADING))
        figure().parent = spin
    mist(last, 10, 25, 11, 32, 0.6)
    lights(6)
    k.camera(EYE, AIM, LENS)
    return LOOK


SHOTS = {name: globals()[name] for name in filmy.FILMS[FILM]}
