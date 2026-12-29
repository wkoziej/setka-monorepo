# ABOUTME: Test frame "jezdziec": the hero in a helmet on a rusty machine that is his shell.
# ABOUTME: The machine points to local +x; the whole group is turned towards the viewer.
import numpy as np

import forma as f
import jazda
import kit as k
import ruch

HORIZON = "#D3C38E"
TREAD = 0.08  # height of a knob, relative to the thickness of the tyre


def wheel(name, radius, knobs, width, parent, loc, rubber, metal, brass):
    """The wheel turns round the local y axis of its empty."""
    root = k.empty(name + "_root", parent, loc)
    r = radius * 0.24
    middle = radius - r * (
        1 + TREAD
    )  # the knobs, not the tyre under them, touch the road

    def tread(s, t):
        knob = np.sin(s * knobs / middle + 1.2 * np.sign(np.sin(t))) > 0
        return TREAD * knob * (np.cos(t) > 0.35)

    rim = f.ring(middle, middle, r, n=61)
    tyre = f.tube(
        rim,
        steps=432,
        sides=40,
        wide=width / r,
        relief=tread,
        hint=(1, 0, 0),
        closed=True,
    )
    k.add(name, tyre, rubber, root)
    a = radius * 0.72
    w = width
    side = [
        (0.55, 0.0),
        (0.6, 0.3),
        (0.35, 0.36),
        (0.3, 0.62),
        (0.55, 0.7),
        (0.55, 0.8),
        (0.3, 0.88),
        (0.3, 1.0),
    ]
    disc = [(-w * x, a * q) for x, q in side] + [
        (w * x, a * q) for x, q in reversed(side)
    ]
    k.add(name + "_disc", f.lathe(disc, steps=160), metal, root, rot=(0, 0, 90))
    hub = f.shell(radius * 0.3, turns=5, growth=1.8, spire=0.8)
    k.add(name + "_hub", hub, brass, root, loc=(0, -w * 0.72, 0))
    return root


def figure():
    """The hero on his machine, with his endless ride. Returns the empty that rides on the road."""
    rust = k.paint(
        "rust",
        ["#3F4139", "#6B5A47", "#96694C", "#B98E6B"],
        scale=0.9,
        wrinkles=0.9,
        patches=("#565F59", 0.42),
        low=("#333C35", 1.2, 3.0),
        rough=0.5,
        metal=0.2,
        coat=0.2,
    )
    lip = k.paint(
        "lip",
        ["#1C2629", "#2E3E42", "#48595A"],
        scale=1.2,
        wrinkles=0.7,
        rough=0.5,
        coat=0.15,
    )
    rubber = k.paint(
        "rubber", ["#20282A", "#38464A", "#55686C"], scale=1.6, wrinkles=0.5, rough=0.7
    )
    metal = k.paint(
        "metal",
        ["#33382F", "#5A5F4E", "#7C7B62"],
        scale=1.5,
        wrinkles=0.5,
        patches=("#6A452F", 0.2),
        rough=0.42,
        metal=0.3,
    )
    cloth = k.paint(
        "cloth",
        ["#24271D", "#454936", "#68694C", "#87855F"],
        scale=1.4,
        ribs=0.35,
        rib_rate=26,
        wrinkles=0.7,
        rough=0.85,
        sheen=0.2,
    )
    trousers = k.paint(
        "trousers",
        ["#22281A", "#444C2C", "#697040"],
        scale=1.4,
        wrinkles=0.7,
        rough=0.85,
        sheen=0.2,
    )
    leather = k.paint(
        "leather",
        ["#2A1F17", "#574330", "#8A6B49"],
        scale=1.8,
        ribs=0.6,
        rib_rate=12,
        wrinkles=0.7,
        rough=0.5,
        coat=0.15,
    )
    dome = k.paint(
        "dome",
        ["#4F7A84", "#7FAAB0", "#B4D0CD"],
        scale=0.9,
        wrinkles=0.3,
        patches=("#7D7A62", 0.14),
        low=("#6C5A40", 4.95, 5.75),
        rough=0.28,
        coat=0.5,
        bump=0.5,
    )
    horny = k.paint(
        "horny",
        ["#2E2D2D", "#5B382D", "#86503D", "#A26A52"],
        scale=1.2,
        ribs=0.7,
        rib_rate=11,
        wrinkles=0.8,
        patches=("#4E5A5E", 0.16),
        rough=0.5,
        coat=0.1,
    )
    brass = k.paint(
        "brass", ["#5E5330", "#94834A", "#C9B878"], scale=3, rough=0.35, metal=0.4
    )
    black, dark_glass = k.glass("black", "#030303", 0.9), k.glass("dark_glass")

    # the wheels stay on the road; the machine moves on its springs
    frame = k.empty("frame", rot=(0, 0, jazda.HEADING))
    root = k.empty("machine", frame)

    # --- the machine ---
    profile = [
        (-2.7, 0),
        (-2.5, 0.62),
        (-1.4, 1.15),
        (0.3, 1.38),
        (1.9, 1.6),
        (3.0, 1.36),
        (3.6, 0.75),
        (3.78, 0),
    ]
    centre = np.array([0, 0, 1.95])
    hull = k.add("hull", f.lathe(profile, steps=140, sides=96), rust, root, loc=centre)
    line = f.curve(profile, 400)

    def on_hull(x, angle, out=0.0):
        r = np.interp(x, line[:, 0], line[:, 1]) + out
        a = np.radians(angle)  # 0 = top, 90 = the viewer's side
        return centre + np.array([x, -r * np.sin(a), r * np.cos(a)])

    def rivet(x, angle, size=0.045):
        ball = f.lathe(
            [(-1, 0), (-0.7, 0.7), (0, 1), (0.7, 0.7), (1, 0)], steps=12, sides=12
        )
        k.add("rivet", ball, brass, root, loc=on_hull(x, angle), size=size)

    # seams: the nose plate and the side door
    nose = [
        (3.42, 40),
        (3.2, 62),
        (2.8, 78),
        (2.2, 92),
        (1.6, 106),
        (1.1, 122),
        (0.8, 140),
    ]
    door = [(0.75, 40), (0.85, 65), (0.8, 90), (0.95, 110), (1.3, 125)]
    for sign in (1, -1):
        for seam in (nose, door):
            k.add(
                "seam",
                f.tube(
                    [(*on_hull(x, sign * a, 0.005), 0.028) for x, a in seam], sides=10
                ),
                metal,
                root,
            )
        for x, a in f.curve(nose, 12):
            rivet(x - 0.12, sign * (a - 7))
        for x, a in f.curve(door, 6):
            rivet(x - 0.14, sign * a)
    # the mouth of the machine
    mouth = k.empty("mouth", root, loc=(2.88, 0, 1.42), rot=(0, 8, 0))
    k.add(
        "lip",
        f.tube(f.ring(0.92, 0.66, 0.26), steps=140, sides=48, hint=(0, 1, 0)),
        lip,
        mouth,
        loc=(0.42, 0, 0),
        rot=(0, 0, 90),
    )
    egg = [(-1, 0), (-0.7, 0.7), (0, 1), (0.7, 0.7), (1, 0)]
    throat = k.add(
        "throat", f.lathe(egg), black, mouth, loc=(0.3, 0, 0), size=(1.5, 0.8, 0.54)
    )
    k.cut(hull, throat)

    wheel(
        "wheel_rear",
        ruch.REAR,
        ruch.REAR_KNOBS,
        0.34,
        frame,
        (-1.75, -1.25, ruch.REAR),
        rubber,
        metal,
        brass,
    )
    wheel(
        "wheel_front",
        ruch.FRONT,
        ruch.FRONT_KNOBS,
        0.32,
        frame,
        (1.15, -0.1, ruch.FRONT),
        rubber,
        metal,
        brass,
    )
    fender = f.tube(
        f.ring(1.42, 1.42, 0.2, 10, 190), steps=80, sides=24, wide=2.0, hint=(0, 0, 1)
    )
    k.add("fender", fender, metal, root, loc=(-1.75, -1.1, 1.2))
    pipe = [
        (-1.9, -0.35, 1.5, 0.15),
        (-2.8, -0.55, 1.45, 0.15),
        (-3.3, -0.65, 1.8, 0.17),
        (-3.45, -0.7, 2.6, 0.22),
    ]
    pipe = f.tube(pipe, relief=f.folds(3, 0.05, seed=1), wall=0.25, depth=0.7)
    k.add("exhaust", pipe, leather, root)

    k.add(
        "side_shell",
        f.shell(0.27, turns=5, growth=1.9, spire=0.9),
        brass,
        root,
        loc=(-0.45, -1.45, 2.25),
    )

    # --- the rider ---
    ripple = lambda seed, depth=0.06, rate=3.2: f.folds(rate, depth, seed=seed)
    torso = [
        f.tube(
            [
                (-1.0, 0, 3.0, 0.72),
                (-0.95, 0, 3.7, 0.86),
                (-0.55, 0, 4.5, 0.86),
                (0.0, 0, 5.05, 0.6),
            ],
            sides=80,
            wide=1.1,
            relief=f.cloth(1.7, 0.07, 1),
        ),
        f.tube(
            [
                (-1.1, -0.45, 3.4, 0.55),
                (-1.3, -0.75, 2.8, 0.42),
                (-1.35, -0.95, 2.35, 0.2),
            ],
            relief=ripple(2, 0.05),
        ),
        f.tube(
            [
                (-1.1, 0.45, 3.4, 0.55),
                (-1.3, 0.75, 2.8, 0.42),
                (-1.35, 0.95, 2.35, 0.2),
            ],
            relief=ripple(3, 0.05),
        ),
    ]
    k.merge("coat", [k.add("part", p, cloth, root) for p in torso], 0.022, soften=2)
    k.add(
        "collar",
        f.tube(
            [(-0.05, 0, 4.95, 0.62), (0.15, 0, 5.2, 0.6)], relief=ripple(5, 0.07, 6)
        ),
        cloth,
        root,
    )
    arm = [
        (-0.35, -0.72, 4.72, 0.46),
        (0.1, -1.12, 4.15, 0.42),
        (0.6, -1.02, 3.85, 0.34),
        (1.15, -0.62, 3.95, 0.24),
    ]
    leg = [
        (-0.75, -0.55, 3.25, 0.6),
        (0.05, -1.2, 3.3, 0.56),
        (0.7, -1.6, 2.95, 0.46),
        (0.6, -1.72, 2.4, 0.38),
        (0.35, -1.75, 1.85, 0.33),
    ]
    boot = [
        (0.4, -1.75, 2.0, 0.34),
        (0.2, -1.78, 1.4, 0.27),
        (0.1, -1.8, 1.02, 0.25),
        (0.4, -1.85, 0.85, 0.24),
        (0.72, -1.9, 0.8, 0.2),
    ]
    for i, side in enumerate((lambda p: p, f.mirrored)):
        k.add(
            f"arm_{i}",
            f.tube(side(arm), sides=64, relief=f.cloth(2.6, 0.13, 10 + i), steps=180),
            cloth,
            root,
        )
        k.add(
            f"leg_{i}",
            f.tube(side(leg), sides=64, relief=f.cloth(1.9, 0.1, 20 + i), steps=180),
            trousers,
            root,
        )
        k.add(
            f"boot_{i}",
            f.tube(side(boot), sides=48, relief=ripple(30 + i, 0.07, 6)),
            leather,
            root,
        )
        for j in range(4):
            x, z = 1.22 + 0.11 * j, 4.02 - 0.03 * j
            finger = [
                (x - 0.05, -0.6, z, 0.085),
                (x + 0.02, -0.42, z + 0.09, 0.08),
                (x + 0.05, -0.28, z, 0.07),
            ]
            k.add("finger", f.tube(side(finger), steps=20, sides=16), leather, root)

    # the ribbed steering column and its rods
    k.add(
        "column",
        f.tube(
            [(1.35, 0, 3.2, 0.34), (1.4, 0, 3.98, 0.32)],
            steps=90,
            relief=lambda s, t: 0.09 * np.sin(s * 42),
        ),
        metal,
        root,
    )
    for p in (
        [(1.15, -0.62, 3.95, 0.06), (1.2, -0.85, 3.6, 0.06), (1.2, -0.98, 2.9, 0.06)],
        [(1.1, -0.5, 4.02, 0.07), (1.5, 0, 4.05, 0.07), (1.1, 0.5, 4.02, 0.07)],
    ):
        k.add("rod", f.tube(p, sides=16), metal, root)

    # --- the helmet with one eye ---
    gaze = k.empty("gaze", root, loc=(0.42, 0, 5.85))  # a shot turns it to look round
    head = k.empty("head", gaze, rot=(0, 3, -12))
    k.add(
        "helmet",
        f.lathe(
            [
                (-1.15, 0),
                (-1.02, 0.55),
                (-0.5, 1.0),
                (0.1, 1.08),
                (0.7, 0.88),
                (1.02, 0.5),
                (1.12, 0),
            ],
            steps=90,
            sides=72,
        ),
        dome,
        head,
    )
    k.add(
        "eye_rim",
        f.lathe(
            [(0.62, 0.7), (0.78, 0.76), (0.98, 0.72), (1.02, 0.6), (0.9, 0.55)],
            steps=50,
        ),
        lip,
        head,
    )
    k.add(
        "eye_socket", f.lathe([(0.9, 0), (0.97, 0.66), (1.0, 0.0)], steps=20), lip, head
    )
    k.add(
        "eye",
        f.shell(0.62, turns=5, growth=1.75, deep=0.5, spire=0.35),
        dark_glass,
        head,
        loc=(1.02, 0, 0),
        rot=(0, 0, 90),
    )
    k.add(
        "periscope",
        f.tube(
            [
                (1.0, 0, 0.02, 0.2),
                (1.35, 0, 0.05, 0.13),
                (1.75, 0, 0.02, 0.1),
                (1.95, 0, -0.03, 0.12),
                (2.05, 0, -0.14, 0.15),
            ],
            relief=ripple(40, 0.04, 6),
        ),
        lip,
        head,
    )
    k.add(
        "antenna",
        f.tube(
            jazda.ANTENNA,
            sides=12,
        ),
        leather,
        head,
    )
    k.add(
        "antenna_ball",
        f.shell(0.11, turns=4, growth=1.8, deep=1.4),
        brass,
        head,
        loc=(0.4, 0, 2.28),
    )

    # --- small snails on the back ---
    for i, h in enumerate(jazda.PACKS):
        k.add(f"pack_{i}", f.tube(h, relief=ripple(50 + i, 0.07, 6)), leather, root)
    k.add(
        "tail",
        f.tube(
            jazda.TAIL,
            relief=ripple(60, 0.04, 5),
        ),
        horny,
        root,
    )

    # --- the horned bulb on the nose ---
    bulb = [
        f.lathe(
            [
                (-0.95, 0),
                (-0.8, 0.5),
                (-0.2, 0.82),
                (0.5, 0.75),
                (0.95, 0.35),
                (1.05, 0),
            ],
            relief=f.folds(6, 0.05, seed=70),
        ),
        f.tube(
            jazda.HORNS[0],
            relief=ripple(71, 0.06, 6),
        ),
        f.tube(
            jazda.HORNS[1],
            relief=ripple(72, 0.06, 6),
        ),
    ]
    nose_root = k.empty("nose_root", root, loc=(2.6, 0, 3.72))
    k.merge(
        "horned", [k.add("part", p, horny, nose_root) for p in bulb], 0.022, soften=4
    )

    jazda.animate()
    return frame


def build():
    k.sky(
        [
            (0.0, HORIZON),
            (0.012, "#CCBF92"),
            (0.035, "#8E9480"),
            (0.12, "#6B7770"),
            (0.24, "#4C5B5D"),
            (0.36, "#36454B"),
        ],
        fill="#8E9A92",
        fill_strength=0.36,
    )
    k.ground(
        ["#7D6C52", "#A8956C", "#C6B181"],
        HORIZON,
        scroll=jazda.scroll(),
        near=32,
        end=80,
        dunes=0.0,
        bump=0.05,
    )
    figure()
    jazda.road()

    k.lamp("key", (-4, -10, 15), (0.5, 0, 3.0), 3300, "#FFEBCB", 5)
    k.lamp("rim", (-9, 8, 7), (0, 0, 4), 1200, "#E6DDBE", 5)
    k.lamp("cold", (-9, -7, 8), (0, 0, 4.5), 420, "#A9D2DA", 5)
    k.camera((1.6, -30, 3.6), (1.6, 0, 4.0), 62)
    return {"brush": 3, "grain": 0.018}
