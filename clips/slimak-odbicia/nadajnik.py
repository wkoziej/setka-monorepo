# ABOUTME: The clip "Nadajnik": a child sends a message through cable, castle, pyramid and machine.
# ABOUTME: Red light is only for the message: two short flashes and a long one.
import numpy as np

import budowle
import filmy
import rzezba  # noqa: F401
import dziecko
import forma as f
import glowy
import kit as k
import ruch as r
import swiat
import sygnal
import wspolne as w

FILM = "nadajnik"
LOOK = {"brush": 3, "grain": 0.02}
BIG = 2.6  # size of the ramp
TURN = -38  # the ramp shows its side with the plug and its slope
RINGS = (
    0.011,
    0.011,
    0.024,
)  # two short flashes and a long one: the last ring is thick
PARK = -11.6  # where the hero waits
DUST = "#D8B27A"


def dusk(near=60, end=260, dunes=0.3, scroll=None):
    far = "#D9B98A"
    k.sky(
        [
            (0, far),
            (0.035, "#D8AE98"),
            (0.09, "#A98FA6"),
            (0.2, "#6C86A2"),
            (0.42, "#4E7A8C"),
        ],
        fill="#8A9AB4",
        fill_strength=0.45,
    )
    k.ground(
        ["#8A6434", "#B88C4C", "#DDB878"],
        far,
        near=near,
        end=end,
        dunes=dunes,
        bump=0.06,
        scroll=scroll,
    )


def child(last, stage, size, shine):
    """The child on an empty; its horns flash with the message. shine(frame): the front of the message in beats."""
    root = dziecko.figure()
    root.parent = stage
    root.scale = (size,) * 3
    for j, points in enumerate(dziecko.HORNS):
        for name in (f"horn_{j}", f"fuzz_{j}"):
            o = k.obj(name)
            v = k.places(o)
            far = np.linalg.norm(v - np.array(points[0][:3]), axis=1)
            o.data.materials[0] = sygnal.carry(
                o.data.materials[0].copy(),
                lambda i: 8 * shine(i),
                last,
                unit=8,
                strength=2.0,
            )
            k.pour(o, s=far)
            k.bend(
                o,
                "swing",
                (k.ease(far, 0.2, 3.2))[:, None] * np.array((0.5, 0.35, 0)),
                lambda i, j=j: r.wave(i, 2, 11 * j),
                last,
            )
    k.shrink(root, size)
    return root


def place():
    """The ramp with its cable, in the dusk. Returns the empty of the ramp."""
    dusk()
    root = budowle.ramp()
    root.rotation_euler, root.scale = (0, 0, np.radians(TURN)), (BIG,) * 3
    k.shrink(root, BIG)
    out = plug_place()
    line = [
        out,
        out + (-1.0, -1.2, -1.2),
        out + (-3.2, -2.2, 0.08 - out[2]),
        (-9, -9.5, 0.1),
        (-15, -7.6, 0.1),
        (-22, -10, 0.1),
        (-34, -8.5, 0.1),
        (-60, -12, 0.1),
    ]
    budowle.cable("cable", [tuple(map(float, q)) for q in line], 0.17)
    grit = k.paint("grit", ["#5A3E22", "#A07840", "#D8B880"], scale=2)
    k.add("pebbles", f.pebbles(5200, (-34, 34, -30, 60), (0.03, 0.3), seed=8), grit)
    rocks = [
        f.ball((q, 0.8 * q, 0.6 * q), (x, y, 0.3 * q), 14, 14)
        for x, y, q in (
            (-6, -13, 0.8),
            (-3.4, -14, 0.55),
            (2.5, -14.5, 0.9),
            (13, -12, 0.6),
            (-10, -13.6, 0.35),
        )
    ]
    k.add(
        "rocks",
        glowy.rough(
            f.gather(
                [
                    f.Shape(q.verts, [g for g in q.faces if len(g) == 4], q.s, q.c)
                    for q in rocks
                ]
            ),
            0.12,
            1.5,
        ),
        grit,
    )
    w.stars(260)
    k.lamp("sun", (30, -34, 26), (0, 0, 5), 25000, "#FFDDA6", 7)
    k.lamp("sky_light", (-26, -26, 22), (0, 0, 5), 7000, "#A8BCE0", 14)
    k.lamp("back", (6, 34, 26), (0, 0, 8), 12000, "#F0B8A8", 10)
    return root


def world_of(root, p):
    """Place in the axes of the ramp to a place in the world."""
    a = np.radians(TURN)
    x, y, z = np.array(p) * BIG
    return np.array((x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a), z))


def plug_place():
    return world_of(None, budowle.PLUG)


GRIP = (
    -0.75,
    0.0,
    budowle.TOP + 0.5,
)  # the hinge of the handle, in the axes of the ramp
SEAT = (-0.3, 0.0, budowle.TOP + 0.52)
DOWN = 78  # degrees
FIRST = (
    (3.0, -52.0, 5.0),
    (0.2, 0.0, 9.2),
)  # camera of the first and of the last picture
LENS = 46


def on_grip(angle):
    """Middle of the grip when the handle has turned."""
    a = np.radians(angle)
    return np.array(GRIP) + (0.74 * np.sin(a), 0, 0.74 * np.cos(a))


def rampa():
    last = filmy.length(FILM, "rampa")
    root = place()
    stage = k.empty("child_stage", root, SEAT)
    child(last, stage, 0.17, lambda i: (i - w.beat(8)) / r.BEAT)
    k.act(
        stage,
        last,
        loc=lambda i: tuple(
            np.array(SEAT)
            + (0, 0, 0.05 * abs(np.sin(np.pi * (i - 1) / r.BEAT)) * r.ease(i, 100, 120))
        ),
        rot=lambda i: (0, 0, 180 + 14 * r.wave(i, 1)),
    )
    w.rider(last, lambda i: PARK, -9)
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: r.between(
            i,
            [
                (100, (0, 0, 0)),
                (130, (0, -22, 25)),
                (215, (0, -22, 25)),
                (240, (0, 0, 0)),
            ],
        ),
    )
    cam = k.camera(*FIRST, LENS)
    go = lambda i: r.ease(i, 20, last + 60)
    k.film(
        cam,
        last,
        lambda i: tuple(np.array(FIRST[0]) + np.array((-2.0, 9, 1.5)) * go(i)),
        lambda i: tuple(np.array(FIRST[1]) + np.array((-1.6, 0, 0.6)) * go(i)),
    )
    return LOOK


def uchwyt():
    last = filmy.length(FILM, "uchwyt")
    root = place()
    LEAP, LAND = w.beat(1), w.beat(2)
    angle = lambda i: DOWN * r.pop(i, LAND, 4) if i < LAND + 60 else DOWN
    k.act(k.obj("lever"), last, rot=lambda i: (0, angle(i), 0))
    stage = k.empty("child_stage", root, SEAT)
    child(last, stage, 0.17, lambda i: (i - LAND) / r.BEAT)

    def spot(i):
        t = np.clip((i - LEAP) / (LAND - LEAP), 0, 1)
        end = on_grip(angle(i)) + (0, 0, 0.08)
        crouch = 0.06 * r.ease(i, 3, LEAP - 3) * (1 - r.ease(i, LEAP - 3, LEAP))
        return tuple(
            np.array(SEAT) * (1 - t) + end * t + (0, 0, 4 * 0.75 * t * (1 - t) - crouch)
        )

    k.act(
        stage,
        last,
        loc=spot,
        rot=lambda i: (0, 12 * r.ring_down(i, [(LAND, 1.0)], 10), 180),
    )
    tools = k.obj("tools").data.materials
    tools[0] = sygnal.carry(
        tools[0], lambda i: 1.7 * (i - w.beat(3)) / r.BEAT, last, unit=1.7, strength=1.5
    )
    eye, aim = world_of(root, (3.6, -4.3, 6.9)), world_of(root, (-0.5, 0, 6.25))
    eye2, aim2 = world_of(root, (7.6, -4.6, 5.2)), world_of(root, (1.7, 0, 2.5))
    go = lambda i: r.ease(i, w.beat(4) - 5, last - 12)
    cam = k.camera(tuple(eye), tuple(aim), 36)
    k.film(
        cam,
        last,
        lambda i: tuple(eye + (eye2 - eye) * go(i)),
        lambda i: tuple(aim + (aim2 - aim) * go(i)),
    )
    return LOOK


def kabel():
    last = filmy.length(FILM, "kabel")
    # the camera drives with the hero; the world goes back with his speed
    dusk(34, 130, 0.0, (-r.ROAD, 0))
    ahead = lambda i: r.between(i, [(1, 1.0), (90, 3.2), (last, -4.5)])
    w.rider(last, ahead, 0.0)
    for wheel, radius in (("wheel_rear", r.REAR), ("wheel_front", r.FRONT)):
        o = k.obj(f"{wheel}_root")
        o.animation_data_clear()
        k.act(
            o,
            last,
            rot=lambda i, q=radius: (
                0,
                360 * (ahead(i) + r.V * (i - 1)) / (r.TAU * q),
                0,
            ),
        )
    import jazda

    jazda.clouds(k.obj("frame"), DUST)
    land = k.empty("land")
    k.act(land, last, loc=lambda i: (-r.V * (i - 1), 0, 0))
    grit = k.paint("grit", ["#5A3E22", "#A07840", "#D8B880"], scale=2)
    k.add(
        "pebbles", f.pebbles(9000, (-26, 96, -13, 50), (0.02, 0.16), seed=8), grit, land
    )
    BACK = 40.0
    x = np.arange(-BACK, 110, 2.5)
    line = [
        (
            q,
            -4.6 + 0.7 * np.sin(q * 0.23) + 0.35 * np.sin(q * 0.61),
            0.13 + 0.1 * max(np.sin(q * 0.37), 0),
        )
        for q in x
    ]
    cable = budowle.cable("cable", line, 0.17, land, 900)
    long = k.places(cable)[:, 0] + BACK
    k.pour(cable, s=long)
    front = lambda i: (
        -14 + 0.165 * i + 0.00012 * i * i
    )  # of the message, relative to the camera
    sygnal.carry(
        cable.data.materials[0],
        lambda i: front(i) + r.V * (i - 1) + BACK,
        last,
        unit=5.0,
        strength=1.6,
    )
    glow = k.lamp("red", (0, -4.6, 1.6), (0, -4.6, 0), 0, sygnal.RED, 1.5)
    k.act(glow, last, loc=lambda i: (front(i) - 1.2, -4.8, 1.7))
    k.move(glow.data, "energy", lambda i: 320.0, None, last)
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: r.between(
            i,
            [
                (60, (0, 0, 0)),
                (95, (0, 18, -48)),
                (150, (0, 12, -30)),
                (200, (0, 0, 0)),
            ],
        ),
    )
    castle = budowle.castle()
    castle.location, castle.scale = (70, 190, 34), (5.6,) * 3
    k.act(castle, last, loc=lambda i: (71 - 0.07 * i, 190, 27 + 0.8 * r.wave(i, 1)))
    k.shrink(castle, 5.6)
    w.stars(260)
    k.lamp("key", (-6, -14, 15), (0, 0, 3), 5200, "#FFE0AE", 5)
    k.lamp("rim", (-10, 10, 8), (0, 0, 4), 2200, "#F0B8A8", 5)
    k.lamp("cold", (12, -10, 9), (0, 0, 3), 900, "#A8BCE0", 6)
    k.lamp("far", (30, 60, 90), (60, 150, 34), 260000, "#FFD8A0", 40)
    cam = k.camera((1.5, -26, 3.4), (1.5, 0, 4.0), 42)
    k.film(
        cam,
        last,
        lambda i: (1.5 + 2.5 * r.ease(i, 90, last), -26 + 2 * r.ease(i, 1, 120), 3.4),
        lambda i: (
            1.5 + 3.5 * r.ease(i, 90, last),
            0,
            4.0 + 1.2 * r.ease(i, 150, last),
        ),
    )
    return LOOK


CASTLE = 4.2


def twierdza():
    last = filmy.length(FILM, "twierdza")
    far = "#E2BE8C"
    k.sky(
        [
            (0, far),
            (0.05, "#D8B49A"),
            (0.14, "#AEA2A6"),
            (0.28, "#7FA0C0"),
            (0.5, "#4E86BC"),
        ],
        fill="#A8B4C8",
        fill_strength=0.5,
    )
    k.ground(
        ["#A07A46", "#C89C5E", "#E6C48C"], far, near=60, end=230, dunes=0.3, bump=0.06
    )
    HIGH = 21.0
    castle = budowle.castle()
    castle.scale = (CASTLE,) * 3
    k.shrink(castle, CASTLE)
    UP, IN = (
        w.beat(4),
        w.beat(9),
    )  # the message leaves the ground; it comes into the castle
    lift = lambda i: 1.6 * r.ease(i, IN + 30, IN + 75) + 0.35 * r.wave(i, 1)
    k.act(
        castle,
        last,
        loc=lambda i: (0, 0, HIGH + lift(i)),
        rot=lambda i: (0, 0, -4 + 8 * i / last),
    )
    windows = k.obj("castle_lights").data.materials
    windows[0] = sygnal.carry(
        windows[0], lambda i: 1.6 * (i - IN) / r.BEAT, last, unit=2.0, strength=2.0
    )
    masts = k.obj("castle_masts")
    v = k.places(masts)
    k.pour(masts, s=v[:, 2])
    masts.data.materials[0] = sygnal.carry(
        masts.data.materials[0],
        lambda i: 1.3 * (i - IN) / r.BEAT,
        last,
        unit=1.3,
        strength=1.5,
    )
    foot = np.array((0.2 * CASTLE, 0, HIGH - 2.6 * CASTLE))
    line = [
        (-70, -16, 0.12),
        (-46, -12, 0.12),
        (-30, -14, 0.12),
        (-18, -10, 0.12),
        (-9, -7, 0.3),
        (-3, -3.5, 3.2),
        (0.3, -0.8, 7.0),
        (0.75, 0, 9.4),
        tuple(foot + (0, 0, 1.0)),
    ]
    cable = budowle.cable("cable", line, 0.2, steps=700)
    s = np.array([q.value for q in cable.data.attributes["s"].data])
    ground = s[np.argmin(np.abs(k.places(cable)[:, 0] + 9))]
    top = s.max()
    speed = (top - ground) / (IN - UP)
    sygnal.carry(
        cable.data.materials[0],
        lambda i: ground + speed * (i - UP),
        last,
        unit=speed * r.BEAT,
        strength=1.6,
    )
    tip = lambda i: (1.1 * CASTLE, 0.2 * CASTLE, HIGH + 5.35 * CASTLE + lift(i))
    for j, (a, _) in enumerate(sygnal.FLASHES):
        at = round(IN + r.BEAT * (4.4 + a))
        w.halo(f"halo_{j}", last, tip(at), at, 0.55, life=160, thick=RINGS[j])
    sun = swiat.disc(
        "sun",
        9,
        (-62, 200, 92),
        ["#F0B030", "#F8CC58", "#FFE48C"],
        streaks=0.5,
        strength=1.15,
    )
    sun.rotation_euler = (np.radians(-14), 0, np.radians(17))
    moon = swiat.disc(
        "moon", 5.6, (66, 200, 96), ["#A8A088", "#C8C2A8", "#D8D4C0"], streaks=0.6
    )
    moon.rotation_euler = (np.radians(-14), 0, np.radians(-17))
    way = lambda i: -44 + 0.24 * i
    w.rider(last, way, -15)
    w.trail(last, way, -15, "#E2C08C")
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: r.between(
            i, [(70, (0, 0, 0)), (110, (0, -34, 40)), (260, (0, -30, 60))]
        ),
    )
    k.lamp("sun_light", (-46, -44, 58), (0, 0, HIGH), 92000, "#FFE0A4", 10)
    k.lamp("sky_light", (44, -30, 30), (0, 0, HIGH), 26000, "#9CBCE8", 16)
    k.lamp("ground_light", (0, -20, 3), (0, 0, HIGH - 4), 9000, "#F0C084", 14)
    eye = lambda i: r.between(
        i,
        [
            (1, (-11.0, -40.0, 3.0)),
            (UP + 10, (-10.0, -42.0, 3.2)),
            (IN + 60, (2.0, -86.0, 9.0)),
            (last, (4.0, -92.0, 11.0)),
        ],
    )
    aim = lambda i: r.between(
        i,
        [
            (1, (-11.0, 0.0, 4.6)),
            (UP + 10, (-8.0, 0.0, 5.5)),
            (IN + 60, (1.0, 0.0, 25.5)),
            (last, (1.0, 0.0, 27.0)),
        ],
    )
    cam = k.camera(eye(1), aim(1), 44)
    k.film(cam, last, eye, aim)
    return LOOK


def piramida():
    last = filmy.length(FILM, "piramida")
    far = "#A8A6A8"
    k.sky(
        [
            (0, "#C8C8D0"),
            (0.02, far),
            (0.07, "#A8925E"),
            (0.16, "#8C8C70"),
            (0.3, "#566A70"),
            (0.5, "#2A3A44"),
        ],
        fill="#8A8E9A",
        fill_strength=0.35,
    )
    k.ground(
        ["#6A3216", "#A85A2A", "#CC8244"], far, near=70, end=300, dunes=0.3, bump=0.06
    )
    S = 2.0
    root = budowle.pyramid()
    root.scale = (S,) * 3
    k.shrink(root, S)
    MEET, START = w.beat(12), w.beat(14)
    push = lambda i: 1 - r.ease(i, 25, MEET)
    k.act(
        k.obj("moon_black"),
        last,
        loc=lambda i: (-1.15 - 9.5 * push(i), 0.2, 11.6 - 2.5 * push(i) ** 2),
    )
    k.act(
        k.obj("moon_gold"),
        last,
        loc=lambda i: (1.15 + 9.5 * push(i), 0.9, 11.6 - 2.5 * push(i) ** 2),
        rot=lambda i: (0, 0, 30 * i / last),
    )
    ring = k.obj("sun_ring_body")
    v = k.places(ring)
    q = np.hypot(v[:, 0], v[:, 2])
    inside = np.clip(q, 5.12, 6.02) / np.maximum(q, 1e-6)
    hidden = np.where((q > 6.2) | (q < 5.0), inside, 1.0)[:, None] * (1, 1, 1)
    hidden[:, 1] = np.where((q > 6.2) | (q < 5.0), 0.1, 1.0)
    third = (
        np.digitize(np.degrees(np.arctan2(v[:, 2], v[:, 0])) % 360, (0, 120, 240)) - 1
    )
    for j in range(3):  # a third of the thorns on each beat
        k.bend(
            ring,
            f"thorns_{j}",
            (v * hidden - v) * (third == j)[:, None],
            lambda i, j=j: 1 - r.pop(i, MEET + r.BEAT * j, 6),
            last,
        )
    ring.data.materials[0] = sygnal.carry(
        ring.data.materials[0],
        lambda i: 45 * (i - START) / r.BEAT,
        last,
        unit=45,
        strength=1.25,
        color="#FF1408",
    )
    k.act(
        k.obj("sun_ring"),
        last,
        size=lambda i: (
            0.9
            + 0.1 * r.ease(i, 30, MEET)
            + 0.012 * r.ring_down(i, [(MEET + r.BEAT * j, 1) for j in range(3)], 10)
        ),
    )
    for j, (a, _) in enumerate(
        sygnal.FLASHES
    ):  # the message comes with the wind; later it goes on
        w.halo(
            f"halo_in_{j}",
            last,
            (-60, 30, 52),
            round(w.beat(0) + r.BEAT * a),
            0.75,
            life=130,
            thick=RINGS[j],
        )
        w.halo(
            f"halo_out_{j}",
            last,
            (0, -7.6, 36.2),
            round(START + r.BEAT * (4 + a)),
            0.55,
            life=150,
            thick=RINGS[j],
        )
    way = lambda i: -46 + 0.25 * (i - 60)
    w.rider(last, way, -17)
    w.trail(last, way, -17, "#C88A5A")
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: r.between(
            i,
            [
                (150, (0, 0, 0)),
                (185, (0, -30, 45)),
                (300, (0, -26, 80)),
                (340, (0, 0, 0)),
            ],
        ),
    )
    k.lamp("gold", (58, -46, 46), (0, 0, 12), 210000, "#FFC478", 10)
    k.lamp("blue", (-50, -40, 26), (0, 0, 14), 9000, "#5A6AB0", 16)
    k.lamp("behind", (0, 40, 40), (0, 0, 20), 60000, "#FF8A4A", 14)
    cam = k.camera((0, -96, 4.0), (0, 0, 17.6), 44)
    k.film(
        cam,
        last,
        lambda i: (0, -96 + 20 * r.ease(i, 1, last), 4.0 + 1.5 * r.ease(i, 1, last)),
        lambda i: (0, 0, 17.4 + 1.6 * r.ease(i, 1, last)),
    )
    return LOOK


def odbiornik():
    last = filmy.length(FILM, "odbiornik")
    far = "#E2CC92"
    k.sky(
        [
            (0, far),
            (0.06, "#D2C09A"),
            (0.16, "#A8A09C"),
            (0.3, "#74789A"),
            (0.5, "#4A4E7C"),
        ],
        fill="#9094A4",
        fill_strength=0.45,
    )
    k.ground(
        ["#35504E", "#5E7A72", "#94A48C"], far, near=40, end=190, dunes=0.2, bump=0.05
    )
    GET, SHOW = w.beat(5), w.beat(9)  # first a whole bar of silence
    bronze = k.paint(
        "rods",
        ["#14100A", "#3E3020", "#6E5636", "#A4875A"],
        scale=1.6,
        wrinkles=1.0,
        rough=0.55,
        metal=0.15,
    )
    sygnal.carry(
        bronze, lambda i: 1.25 * (i - GET) / r.BEAT, last, unit=1.25, strength=1.7
    )
    S, AT = 3.6, np.array((3.0, 0, 15.0))
    root = glowy.machine_19(bronze)
    root.scale = (S,) * 3
    k.shrink(root, S)
    blows = [(SHOW + r.BEAT * a, 1.0) for a, _ in sygnal.FLASHES]
    k.act(
        root,
        last,
        loc=lambda i: tuple(
            AT + (0, 0, 0.4 * r.wave(i, 1) + 0.25 * r.ring_down(i, blows, 9))
        ),
        rot=lambda i: (0, 1.2 * r.ring_down(i, blows, 9), 5 * np.cos(np.pi * i / last)),
    )
    # the answer in the visor: the red horns of the child
    red = k.shader("answer")
    red(
        "ShaderNodeOutputMaterial",
        {0: red("ShaderNodeEmission", {0: k.rgba("#C01808"), 1: 0.9})},
    )
    glasses = k.obj("glasses")
    shown = k.empty("answer", glasses, (-0.03, -0.1, -0.25))
    tubes = []
    for points in dziecko.HORNS:
        q = f.tube([(x, 0, z - 3.0, 1.15 * t) for x, _, z, t in points], 60, 14)
        q.s[:] = 0
        tubes.append(q)
    horns = k.add(
        "answer_horns",
        f.gather(tubes),
        sygnal.carry(red.material, lambda i: (i - SHOW) / r.BEAT, last, strength=1.8),
        shown,
        loc=(-0.15, 0, 0),
        size=(0.21, 0.02, 0.19),
    )
    k.show(horns, last, SHOW - 2)
    k.act(shown, last, size=lambda i: 0.02 + 0.98 * r.pop(i, SHOW - 2, 5))
    way = lambda i: r.between(i, [(-120, -70.0), (170, -9.0)])
    w.rider(last, way, -8)
    w.trail(last, way, -8, "#C8C09A", lambda i: 1 - r.ease(i, 100, 165))
    k.act(
        k.obj("gaze"),
        last,
        rot=lambda i: r.between(
            i, [(120, (0, 0, 0)), (160, (0, -30, 34)), (last, (0, -32, 40))]
        ),
    )
    red_light = k.lamp("red", (4.5, -11, 16), (4.5, -3, 15), 0, sygnal.RED, 2)
    k.move(
        red_light.data,
        "energy",
        lambda i: 1500.0 * sygnal.lit((i - SHOW) / r.BEAT),
        None,
        last,
    )
    k.lamp("key", (-22, -34, 38), (2, 0, 12), 42000, "#FFE6BC", 8)
    k.lamp("rim", (26, 20, 28), (2, 0, 14), 26000, "#F2D49A", 8)
    k.lamp("cold", (24, -22, 6), (2, 0, 10), 6000, "#7E8CC8", 8)
    cam = k.camera((0, -62, 5.0), (0, 0, 12.0), 46)
    go = lambda i: r.ease(i, 60, last + 20)
    k.film(
        cam,
        last,
        lambda i: (1.0 * go(i), -62 + 25 * go(i), 5.0 + 5 * go(i)),
        lambda i: (3.0 * go(i), 0, 12.0 + 2.0 * go(i)),
    )
    return LOOK


def cisza():
    last = filmy.length(FILM, "cisza")
    root = place()
    RISE = w.beat(3)
    angle = lambda i: DOWN * (1 - r.pop(i, RISE, 6)) if i < last - 50 else 0.0
    k.act(k.obj("lever"), last, rot=lambda i: (0, angle(i), 0))
    stage = k.empty("child_stage", root, SEAT)
    child(last, stage, 0.17, lambda i: -5.0)
    HOP = 14

    def spot(i):
        t = np.clip((i - RISE) / HOP, 0, 1)
        start = on_grip(angle(i)) + (0, 0, 0.08)
        return tuple(
            start * (1 - t) + np.array(SEAT) * t + (0, 0, 4 * 0.8 * t * (1 - t))
        )

    k.act(
        stage,
        last,
        loc=spot,
        rot=lambda i: (
            0,
            8
            * r.ring_down(i, [(RISE + HOP, 1.0)], 8)
            * (1 - r.ease(i, last - 40, last - 10)),
            180,
        ),
    )
    tools = k.obj("tools").data.materials
    # the last long flash runs back up the rows and dies
    tools[0] = sygnal.carry(
        tools[0],
        lambda i: (
            budowle.ROWS + 2.0 - 1.7 * (i - 1) / r.BEAT if i < w.beat(8) else -20.0
        ),
        last,
        unit=-1.7,
        strength=1.4,
    )
    way = lambda i: PARK - 30 * (1 - r.ease(i, -70, 128))
    w.rider(last, way, -9)
    w.trail(last, way, -9, DUST, lambda i: 1 - r.ease(i, 50, 118))
    k.camera(*FIRST, LENS)
    return LOOK


SHOTS = {name: globals()[name] for name in filmy.FILMS[FILM]}
