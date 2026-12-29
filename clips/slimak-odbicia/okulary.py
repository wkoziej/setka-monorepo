# ABOUTME: The clip "Okulary": five worlds, each one in the glass of the world before. No cuts.
# ABOUTME: Each function builds one world and returns the camera way into its glass.
import numpy as np
from mathutils import Vector

import czesci as p
import filmy
import rzezba  # noqa: F401
import budowle
import forma as f
import glowy
import jezdziec
import kit as k
import ruch as r
import swiat

FILM = "okulary"
HIGH = 3.0  # the eyes of all heads are at this height
LOOK = {"brush": 3, "grain": 0.02}


def stand(root, turn=0.0, size=1.0):
    """Puts a head into its world."""
    root.location, root.rotation_euler, root.scale = (
        (0, 0, HIGH),
        (0, 0, np.radians(turn)),
        (size,) * 3,
    )
    return root


def window(parent, centre, width):
    """The 16:9 picture that lies in a glass, as four corners in the axes of `parent`: from the upper left, clockwise."""
    x, y, z = centre
    a, b = width / 2, width * 9 / 32
    return [
        parent,
        [(x - a, y, z + b), (x + a, y, z + b), (x + a, y, z - b), (x - a, y, z - b)],
    ]


def enter(shot, screen, wide, start, middle, lens=50.0):
    """The camera way: from the direction `start` at the picture centre `middle` into the picture `screen`."""
    import bpy

    bpy.context.view_layer.update()
    last = filmy.rendered(FILM, shot)
    parent, corners = screen
    corners = [parent.matrix_world @ Vector(c) for c in corners]
    centre = np.array(sum(corners, Vector()) / 4)
    side, up = np.array(corners[1] - corners[0]), np.array(corners[0] - corners[3])
    width = np.linalg.norm(side)
    way = np.cross(side, up)
    way /= -np.linalg.norm(way)
    if way @ np.array(start) < 0:
        way = -way
    near = width * lens / 36
    times = filmy.zoom(last, 0, wide)
    start, middle = np.array(start) / np.linalg.norm(start), np.array(middle, float)

    def share(i):
        """How much of the first composition is left: 1 in the wide picture, 0 in the glass."""
        return min((times[i - 1] - 1) / (wide - 1), 1.0)

    aim = lambda i: centre + (middle - centre) * share(i)

    def eye(i):
        turn = r.ease(1 - np.log(times[i - 1]) / np.log(wide), 0.0, 0.85)
        ray = start * (1 - turn) + way * turn
        return aim(i) + ray / np.linalg.norm(ray) * near * times[i - 1]

    cam = k.camera(tuple(eye(1)), tuple(aim(1)), lens)
    cam.data.clip_start = 0.01
    k.film(cam, last, lambda i: tuple(eye(i)), lambda i: tuple(aim(i)))
    return last


def hero(path, size, start, stop, last):
    """The tiny Pędziwiatr rides over a path of (x, y, z) from the frame `start` to `stop`."""
    import jazda

    line = f.curve(path, 400)
    root = k.empty("tiny_hero", size=size)
    turn = k.empty("tiny_turn", root, rot=(0, 0, -jazda.HEADING))
    jezdziec.figure().parent = turn

    def at(i):
        x = np.clip((i - start) / (stop - start), 0, 1) * 398
        j = int(x)
        return line[j] + (line[j + 1] - line[j]) * (x - j), line[
            min(j + 8, 399)
        ] - line[max(j - 8, 0)]

    k.act(root, last, loc=lambda i: tuple(at(i)[0]),
          rot=lambda i: (8, -np.degrees(np.arctan2(at(i)[1][2], at(i)[1][0])), 0))  # fmt: skip
    k.shrink(root, size)
    return root


def float_by(name, form, material, last, way, turn=(0, 0, 0)):
    """Things that drift through the picture: `way` is their road in the whole shot."""
    o = k.add(name, form, material)
    k.act(
        o,
        last,
        loc=lambda i: np.multiply(way, (i - 1) / last - 0.5),
        rot=lambda i: np.multiply(turn, (i - 1) / last - 0.5),
    )
    return o


def lights(key, rim, cold, power=1.0, size=3.0):
    c = (0, 0, HIGH)
    k.lamp("key", (-5, -8, HIGH + 5), c, 1050 * power, key, size)
    k.lamp("rim", (6, 4, HIGH + 3), c, 600 * power, rim, size)
    k.lamp("cold", (6, -7, HIGH - 1), c, 130 * power, cold, size)


def away_from_way(centre, wide):
    """No stone may fly between the camera and the glass."""
    return lambda v: (
        (np.hypot(v[:, 0] - centre[0], v[:, 2] - centre[2]) < wide) & (v[:, 1] < 0.8)
    )


ROCK = ["#3A241A", "#8A5A3C", "#C89468"]


def twarz():
    last = filmy.rendered(FILM, "twarz")
    k.sky(
        [
            (-0.6, "#1A2630"),
            (-0.2, "#16222E"),
            (0.0, "#122030"),
            (0.3, "#0E1826"),
            (0.7, "#0A101C"),
        ],
        fill="#4A5A78",
        fill_strength=0.3,
    )
    stand(glowy.face_14())
    edge = glowy.outline(0.78, 0.43, 2.5, (0.13, 0.36))
    top = [(x, -1.0, HIGH + 0.06 + h + 0.016) for x, h in edge[8:57:4]][::-1]
    hero(top, 0.042, 60, last - 70, last)
    clear = away_from_way((0, 0, HIGH), 1.5)
    float_by(
        "rocks",
        p.stones(230, (-16, -8, -7), (16, 12, 13), (0.012, 0.17), 3, clear),
        k.paint("rocks", ROCK, scale=3, wrinkles=1.0),
        last,
        (-0.7, 0, 0.25),
    )
    stars = p.stones(420, (-60, 45, -30), (60, 60, 38), (0.03, 0.26), 5, None, 6)
    k.add(
        "stars",
        stars,
        budowle.fire("stars", ["#8AA6C8", "#D8E4E8", "#F6C888", "#F09A50"], 0.05, 1.3),
    )
    lights("#FFD2A0", "#FFB070", "#6A9AD8", 1.0)
    glasses = k.obj("glasses")
    screen = window(glasses, (0, -0.06, 0.17), 0.72)
    enter("twarz", screen, 5.4, (0.12, -1, 0.02), (0, -0.4, HIGH - 0.15))
    return LOOK, [screen]


def deszcz():
    last = filmy.rendered(FILM, "deszcz")
    far = "#B98662"
    k.sky(
        [
            (0, far),
            (0.05, "#A98E78"),
            (0.14, "#7C9494"),
            (0.3, "#4A7C8E"),
            (0.5, "#2C5468"),
        ],
        fill="#8A9CA4",
        fill_strength=0.45,
    )
    k.ground(
        ["#4A4636", "#7A7058", "#A29068"], far, near=16, end=60, dunes=0.3, bump=0.05
    )
    stand(glowy.face_15(), -14)
    tower = budowle.tower()
    tower.location, tower.scale = (-4.2, 10, 0), (0.62,) * 3
    k.shrink(tower, 0.62)
    way = f.unit(np.array((-0.62, 0.0, -0.78)))
    clear = away_from_way((0, 0, HIGH), 0.75)
    rain = lambda n, size, seed, y: p.stones(
        n, (-9, y[0], -3), (14, y[1], 16), size, seed, clear
    )
    clay = k.paint(
        "rain", ["#4A2418", "#A85C38", "#E0A070"], scale=5, wrinkles=0.8, rough=0.5
    )
    dark = k.paint("rain_dark", ["#1E1A18", "#5A5248", "#A89880"], scale=6, rough=0.5)
    float_by("rain_far", rain(520, (0.014, 0.1), 1, (1.2, 9)), dark, last, way * 6)
    float_by(
        "rain_near", rain(150, (0.02, 0.13), 2, (-2.5, 1.0)), clay, last, way * 7.5
    )
    k_lines = k.paint("rain_lines", ["#6A6860", "#B8A890"], scale=2, rough=0.6)
    float_by(
        "rain_lines",
        p.streaks(700, (-10, 1.0, -3), (15, 9, 16), way, 0.42, 0.006, 3),
        k_lines,
        last,
        way * 9,
    )
    lights("#E8F0F0", "#FFA668", "#FF9A60", 1.0)
    glasses = k.obj("glasses")
    bar = np.array(
        [
            (x, -0.012, h + 0.012)
            for x, h in (
                (-0.4, 0.2),
                (-0.2, 0.215),
                (0, 0.222),
                (0.2, 0.215),
                (0.4, 0.2),
            )
        ]
    )
    import bpy

    bpy.context.view_layer.update()
    hero(
        [tuple(glasses.matrix_world @ Vector(q)) for q in bar],
        0.027,
        120,
        last - 45,
        last,
    )
    k.lamp(
        "hero_light", (1.2, 0.5, HIGH + 1.6), (0, -1.2, HIGH + 0.2), 40, "#FFC890", 0.6
    )
    screen = window(glasses, (0.27, -0.03, 0), 0.385)
    other = window(glasses, (-0.27, -0.03, 0), 0.385)
    enter("deszcz", screen, 13.0, (0.05, -1, -0.02), (-0.75, 0, HIGH - 0.65))
    return LOOK, [screen, other]


def over(shapes, angles, centre, y, lift, near=0.25):
    """A way over the top of some forms: for each angle the farthest skin near the plane `y`."""
    v = np.vstack(shapes) - centre
    v = v[np.abs(v[:, 1] - y) < near]
    a, q = np.degrees(np.arctan2(v[:, 2], v[:, 0])), np.hypot(v[:, 0], v[:, 2])
    high = np.array([q[np.abs(a - t) < 4].max() for t in angles])
    soft = np.convolve(np.pad(high, 2, "edge"), np.ones(5) / 5, "valid")
    high = np.maximum(high, soft) + lift
    t = np.radians(angles)
    return [
        tuple(centre + (h * np.cos(b), y, h * np.sin(b)))
        for h, b in zip(high, t, strict=True)
    ]


def skins(*names):
    import bpy

    bpy.context.view_layer.update()
    out = []
    for name in names:
        o = k.obj(name)
        m = np.array(o.matrix_world)
        out.append(k.places(o) @ m[:3, :3].T + m[:3, 3])
    return out


def koral():
    last = filmy.rendered(FILM, "koral")
    k.sky(
        [(-0.6, "#7E665C"), (-0.2, "#8E7468"), (0.1, "#957C70"), (0.5, "#8A7470")],
        fill="#A8948A",
        fill_strength=0.45,
    )
    stand(glowy.face_16(), 24)
    CENTRE = np.array((-0.05, 0.6, HIGH - 0.25))
    ring = glowy.coral_ring()
    ring.location, ring.scale = CENTRE, (0.8,) * 3
    k.shrink(ring, 0.8)
    hole = swiat.disc(
        "hole",
        2.06,
        tuple(CENTRE + (0, 1.6, 0)),
        ["#A8C09A", "#7FB4AC", "#4E9CAE", "#2E86A6", "#2A789C"],
        streaks=0.25,
    )
    hole.name = "blue_hole"
    ball = glowy.urchin("urchin", None, (2.75, 0.2, HIGH + 1.45), 0.26)
    k.act(
        ball,
        last,
        rot=lambda i: (0, 25 * i / last, 40 * i / last),
        loc=lambda i: (2.75 - 0.35 * i / last, 0.2, HIGH + 1.45 + 0.05 * r.wave(i, 1)),
    )
    crumbs = p.stones(
        150,
        (0.9, -0.3, 1.2),
        (4.2, 1.6, 6),
        (0.01, 0.07),
        6,
        away_from_way((0, 0, HIGH), 1.1),
    )
    float_by(
        "crumbs", crumbs, k.obj("coral_ring").data.materials[0], last, (0.5, 0, 0.35)
    )
    threads = k.obj("f16_threads")
    v = k.places(threads)
    s = np.array([q.value for q in threads.data.attributes["s"].data])
    k.bend(
        threads,
        "float",
        (s**2)[:, None]
        * np.stack(
            [np.sin(3 * v[:, 2]), np.cos(4 * v[:, 0]), 0.4 * np.sin(5 * v[:, 0])], -1
        )
        * 0.16,
        lambda i: r.wave(i, 1),
        last,
    )
    lights("#FFE8C8", "#8CD0E0", "#C86A48", 1.0)
    path = over(skins("coral_ring"), np.arange(176, 104, -4.0), CENTRE, 0.0, -0.01)
    hero(path, 0.08, 30, last - 120, last)
    glasses = k.obj("glasses")
    screen = window(glasses, (0.27, -0.03, 0), 0.385)
    other = window(glasses, (-0.27, -0.03, 0), 0.385)
    enter("koral", screen, 13.5, (0.06, -1, 0.03), (0.2, 0, HIGH - 0.3))
    return LOOK, [screen, other]


def helm():
    last = filmy.rendered(FILM, "helm")
    far = "#A8958A"
    k.sky(
        [
            (-0.6, "#6E8C78"),
            (-0.15, "#8A9684"),
            (-0.02, far),
            (0.06, "#C49484"),
            (0.18, "#A88690"),
            (0.35, "#6A749C"),
            (0.55, "#46588C"),
        ],
        fill="#9A98A4",
        fill_strength=0.45,
    )
    stand(glowy.face_17(), 0)
    swing = k.obj("chain")
    k.act(swing, last, rot=lambda i: (3 * r.wave(i, 1, 20), 5 * r.wave(i, 1), 0))
    clear = away_from_way((0, 0, HIGH), 1.7)
    planets = p.stones(70, (-7, 1.0, 0), (8, 10, 9), (0.02, 0.24), 12, clear, 3)
    float_by(
        "planets",
        planets,
        k.paint(
            "planets",
            ["#6A4426", "#C08A4A", "#F0C888"],
            scale=4,
            wrinkles=0.7,
            rough=0.6,
        ),
        last,
        (0.8, 0, 0.1),
    )
    lights("#FFE2C0", "#E8A088", "#7E9AD0", 1.05)
    k.lamp("inside", (0.2, -3.2, HIGH + 0.2), (0, -0.8, HIGH - 0.2), 46, "#FFD8B0", 0.8)
    path = over(
        skins("f17_dome", "f17_collar"),
        np.arange(150, 32, -4.0),
        np.array((0, 0.05, HIGH + 0.35)),
        -0.45,
        0.0,
        0.12,
    )
    hero(path, 0.08, 40, last - 130, last)
    glasses = k.obj("glasses")
    screen = window(glasses, (0.27, -0.03, 0), 0.352)
    other = window(glasses, (-0.27, -0.03, 0), 0.352)
    enter("helm", screen, 16.0, (-0.1, -1, 0.0), (0, 0, HIGH - 0.55))
    return LOOK, [screen, other]


def maszyna():
    last = filmy.rendered(FILM, "maszyna")
    k.sky(
        [
            (-0.5, "#2A3C40"),
            (-0.18, "#4E6A6C"),
            (-0.06, "#8E9C88"),
            (0.02, "#E2CC92"),
            (0.1, "#C8BCA0"),
            (0.24, "#8A889C"),
            (0.45, "#4C5280"),
        ],
        fill="#9094A4",
        fill_strength=0.45,
    )
    root = stand(glowy.machine_19())
    k.act(root, last, loc=lambda i: (0, 0, HIGH), rot=lambda i: (0, 0, 0))
    lights("#FFE6BC", "#F2D49A", "#7E8CC8", 1.35)
    path = over(
        skins("f19_hide"), np.arange(150, 62, -4.0), np.array((0, 0, HIGH)), -0.2, 0.0
    )
    hero(path, 0.1, 40, last - 110, last)
    glasses = k.obj("glasses")
    screen = window(glasses, (0, -0.05, 0), 0.85)
    enter("maszyna", screen, 8.4, (0.05, -1, 0.02), (0, 0, HIGH))
    return LOOK, [screen]


SHOTS = {name: globals()[name] for name in filmy.FILMS[FILM]}
