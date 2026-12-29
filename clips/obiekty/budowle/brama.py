# ABOUTME: Gate 11 metres high in the form of a leather guitar body: a tunnel below, a drum of layers on top.
# ABOUTME: brama_piszczalki is the slanting bundle of pipes, brama_oko the round hole with the spring, brama_beben the drum.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 96dfab985bfaccd8_3.jpg: skórzany korpus jak gitara, łuk przejazdu, koliste ornamenty wokół otworu, warstwowy bęben, ukośny pęk rur z kolcami"
SIZE = (10.86, 5.44, 11.03)  # metres: x, y, z
PARTS = (
    "brama_piszczalki",
    "brama_oko",
    "brama_beben",
    "brama_galka_0",
    "brama_galka_1",
)
PLATE = (
    (385, 205), (470, 212), (540, 242), (585, 325), (598, 430), (640, 520), (662, 600), (642, 668), (580, 700),
    (502, 700), (482, 650), (432, 604), (375, 590), (315, 606), (270, 650), (238, 700), (178, 696), (132, 655),
    (128, 590), (163, 520), (186, 420), (190, 320), (222, 245), (300, 212),
)  # fmt: skip
EYE = (377, 395)


def spot(x, y):
    return (x - 385) / 62, (700 - y) / 62


def tunnel(width):
    """The plate with a passage of another width."""
    points = [spot(*q) for q in PLATE]
    for i in range(9, 16):  # the points of the passage
        x, w = points[i]
        points[i] = (width * (x + 0.2) - 0.2, w * (0.4 + 0.6 * width))
    return d.outline(points, 300)


def figure():
    root = k.empty("brama")
    leather = d.carved(
        "brama_skora",
        ["#2E1C10", "#5A3A20", "#86603A"],
        "#9A7A46",
        "#120A08",
        scale=2.4,
        rings=0,
        depth=0.07,
        rough=0.5,
    )
    wine = k.paint(
        "brama_bordo",
        ["#1E0C0E", "#4A1E1C", "#7A3A2E"],
        scale=0.8,
        wrinkles=0.7,
        rough=0.4,
        coat=0.2,
    )
    layer = k.paint(
        "brama_warstwy",
        ["#1C1820", "#3C3240", "#645058"],
        scale=0.7,
        wrinkles=0.6,
        patches=("#5A2A1C", 0.3),
        rough=0.55,
    )
    brass = k.paint(
        "brama_mosiadz", ["#3A2A14", "#76582E", "#B4945C"], rough=0.35, metal=0.3
    )
    bone = k.paint("brama_kosc", ["#7C6A50", "#BCA884", "#E8DCBC"], rough=0.4, coat=0.2)
    black = k.paint("brama_czern", ["#050404", "#100C0A"], rough=0.8)
    line = d.outline([spot(*q) for q in PLATE], 300)
    centre = spot(385, 420)
    k.add(
        "brama_plyta",
        d.board(line * 0.96 + (0, 0.16), -2.1, -1.6, 0.12, centre, 0.25),
        leather,
        root,
    )
    k.add(
        "brama_ramka",
        f.tube(
            [
                (x, -2.05, w, 0.09)
                for x, w in np.vstack([line, line[:1]]) * 0.96 + (0, 0.16)
            ],
            400,
            10,
        ),
        brass,
        root,
    )
    k.add("brama_korpus", d.board(tunnel(0.85), -1.9, 0.2, 0.35, centre), wine, root)
    k.add(
        "brama_tyl",
        d.board(tunnel(0.68) * 1.03 + (-0.6, 0.0), 0.0, 2.2, 0.35, centre),
        wine,
        root,
    )
    seam = tunnel(0.85)
    seams = [
        f.tube(
            [(x, y, w, 0.05) for x, w in np.vstack([seam, seam[:1]]) * 1.004], 400, 8
        )
        for y in (-1.0, -0.2)
    ]
    k.add("brama_szwy", f.gather(seams), brass, root)

    eye = k.empty("brama_oko", root, (*spot(*EYE)[:1], -2.4, spot(*EYE)[1]))
    rims = [
        f.tube(f.ring(q, q, r, n=49), 90, 12, closed=True, hint=(0, 1, 0))
        for q, r in ((0.62, 0.1), (0.8, 0.13), (0.98, 0.06))
    ]
    k.add("brama_oko_rant", f.gather(rims), brass, eye)
    k.add("brama_oko_dno", f.ball((0.6, 0.06, 0.6), (0, 0.0, 0)), black, eye)
    k.add(
        "brama_oko_sprezyna",
        m.ribbed([(0, -0.1, -0.35, 0.17), (0, -0.1, 0.33, 0.17)], 9, 0.25),
        bone,
        eye,
    )
    dots = []
    for i in range(13):
        q = 1.2 + 0.24 * i
        for a in np.arange(0, f.TAU, 0.17 / q):
            x, w = spot(*EYE)[0] + q * np.cos(a), spot(*EYE)[1] + q * np.sin(a)
            near = np.linalg.norm(line - (x, w), axis=1).min()
            way = np.arctan2(line[:, 1] - w, line[:, 0] - x)
            if (
                near > 0.35
                and abs(np.diff(np.unwrap(np.append(way, way[0]))).sum()) > 3
                and int(a * q) % 4
            ):
                size = np.linalg.norm((x - centre[0], w - centre[1])) / 5.0
                dots.append(
                    f.ball(
                        (0.055, 0.05, 0.055),
                        (x, -2.13 - 0.25 * max(1 - size**2, 0), w),
                        5,
                        7,
                    )
                )
    surface = lambda x, w: (
        -2.12 - 0.25 * max(1 - (np.hypot(x - centre[0], w - centre[1]) / 5.0) ** 2, 0)
    )
    loops = []
    for a in np.arange(12) * f.TAU / 12 + 0.13:  # large loops that spread from the eye
        for far, long, wide in ((2.2, 0.85, 0.42), (3.35, 0.6, 0.5)):
            t = np.linspace(0, f.TAU, 25)
            u, v = far + long * np.cos(t), wide * np.sin(t)
            px = spot(*EYE)[0] + u * np.cos(a) - v * np.sin(a)
            pw = spot(*EYE)[1] + u * np.sin(a) + v * np.cos(a)
            inside = all(
                np.linalg.norm(line * 0.96 + (0, 0.16) - q, axis=1).min() > 0.2
                for q in zip(px, pw, strict=True)
            )
            turn = np.unwrap(
                np.arctan2(
                    np.append(line[:, 1], line[0, 1]) - pw.mean(),
                    np.append(line[:, 0], line[0, 0]) - px.mean(),
                )
            )
            if inside and abs(turn[-1] - turn[0]) > 3:
                loops.append(
                    f.tube(
                        [
                            (x, surface(x, w), w, 0.05)
                            for x, w in zip(px, pw, strict=True)
                        ],
                        70,
                        8,
                    )
                )
    k.add("brama_petle", f.gather(loops), brass, root)
    k.add("brama_paciorki", f.gather(dots), brass, root)
    for i, (x, y, r) in enumerate(((236, 296, 0.5), (178, 592, 0.42))):
        knob = k.empty(f"brama_galka_{i}", root, (*spot(x, y)[:1], -2.3, spot(x, y)[1]))
        form = [
            (-0.45, 0.02),
            (-0.3, 0.55 * r),
            (-0.5, 0.6 * r),
            (-0.55, 0.8 * r),
            (-0.4, 0.95 * r),
            (0.2, r),
            (0.3, 1.1 * r),
            (0.35, 0.02),
        ]
        k.add(
            f"brama_galka_{i}_forma",
            f.turned(f.lathe(form, 60, 44), 90, 2),
            bone if i == 0 else brass,
            knob,
        )

    drum = k.empty("brama_beben", root, (0, 0.2, 7.0))
    side = [
        (0, 0.02),
        (0.02, 3.0),
        (0.5, 2.98),
        (0.9, 2.9),
        (0.95, 2.75),
        (1.7, 2.7),
        (1.75, 2.62),
        (2.4, 2.6),
        (2.45, 2.68),
        (3.1, 2.45),
        (3.6, 1.8),
        (3.85, 0.9),
        (3.9, 0.02),
    ]
    turns = f.upright(
        f.lathe(
            side,
            200,
            110,
            relief=lambda s, t: 0.012 * np.sin(38 * s) + 0.01 * np.sin(3 * t),
        )
    )
    turns.verts[:, 1] *= 0.7
    k.add("brama_warstwy", turns, layer, drum)
    ropes = [
        f.tube(
            [
                (q * np.cos(a), 0.7 * q * np.sin(a), w, 0.045)
                for a in np.linspace(0, f.TAU, 41)
            ],
            120,
            8,
        )
        for q, w in ((3.0, 0.3), (2.85, 0.95), (2.72, 1.75), (2.72, 2.45))
    ]
    k.add("brama_opaski", f.gather(ropes), brass, drum)

    low, high = np.array(spot(490, 598)), np.array(spot(712, 70))
    way = f.unit(high - low)
    lean = np.degrees(np.arctan2(way[0], way[1]))
    pipes = k.empty("brama_piszczalki", root, (low[0], -2.75, low[1]), (0, lean, 0))
    long = np.linalg.norm(high - low)
    reeds = [
        m.ribbed(
            [
                (-0.42, 0, 0, 0.13),
                (-0.35, 0, 0.55 * long, 0.12),
                (0.05, 0, long, 0.07),
                (-0.1, 0, long + 0.35, 0.04),
            ],
            2.2,
            0.08,
            16,
        )
    ]
    reeds.append(
        f.tube(
            [
                (-0.05, -0.05, 0, 0.11),
                (0.0, -0.05, 0.6 * long, 0.1),
                (0.12, 0, 0.93 * long, 0.07),
                (0.35, 0, long, 0.03),
            ],
            50,
            14,
        )
    )
    reeds.append(
        f.tube(
            [
                (0.4, 0, 0, 0.1),
                (0.45, 0, 0.55 * long, 0.09),
                (0.4, 0, 0.88 * long, 0.07),
                (0.8, 0, 0.97 * long, 0.03),
            ],
            50,
            14,
        )
    )
    silver = k.paint(
        "brama_srebro", ["#5C6068", "#A4A8AC", "#ECECE8"], rough=0.25, metal=0.5
    )
    gold = k.paint(
        "brama_zloto", ["#6A4414", "#B8842C", "#ECC468"], rough=0.35, metal=0.3
    )
    k.add("brama_rura_zlota", reeds[0], gold, pipes)
    k.add("brama_rury", f.gather(reeds[1:]), silver, pipes)
    k.add(
        "brama_uchwyty",
        f.gather(
            [
                f.tube([(x, -0.05, w, 0.09), (x, 0.7, w, 0.11)], 5, 12)
                for w in (0.35, 2.3)
                for x in (-0.3, 0.3)
            ]
        ),
        brass,
        pipes,
    )
    pins = []
    for i, w in enumerate(np.linspace(0.5 * long, 0.95 * long, 10)):
        pins.append(
            f.tube(
                [
                    (-0.95, -0.1, w + 0.28, 0.006),
                    (-0.4, -0.18, w + 0.05, 0.07),
                    (0.5, -0.12, w, 0.06),
                ],
                14,
                9,
            )
        )
    pins += [
        f.tube([(-0.6, -0.16, w, 0.04), (0.6, -0.16, w, 0.04)], 5, 8)
        for w in np.linspace(-0.3, 0.75, 7)
    ]
    pins += [
        f.tube([(x, -0.2, -0.5, 0.035), (x, -0.2, 0.8, 0.035)], 8, 8)
        for x in np.linspace(-0.55, 0.55, 8)
    ]
    pins += [
        m.ribbed([(x, -0.1, -0.2, 0.07), (1.1 * x, -0.1, -0.85, 0.05)], 7, 0.12, 12)
        for x in (-0.35, -0.12, 0.12, 0.35)
    ]
    k.add("brama_kolce", f.gather(pins), bone, pipes)
    return root
