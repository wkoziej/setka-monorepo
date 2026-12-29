# ABOUTME: Machine cube 15 metres high that hangs in the air with one corner to the viewer: plates, pipes, long drops.
# ABOUTME: twierdza_zar (amber) and twierdza_ekran (blue) glow; twierdza_sople are the drops, twierdza_antena the thin rods.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m
import zielnik as z

PATTERN = "itoito ee66375f526e42db_1.jpg i _6.jpg: sześcian z płyt i rur rogiem do widza, warstwowy dach, świecący bursztynowy klocek, błękitny ekran, sople w dół"
SIZE = (14.33, 13.32, 13.89)  # metres: x, y, z
PARTS = ("twierdza_zar", "twierdza_ekran", "twierdza_sople", "twierdza_antena")
LOW = 6.0  # height of the lower side of the cube


def figure():
    root = k.empty("twierdza")
    turn = k.empty("twierdza_obrot", root, rot=(0, 0, 42))
    steel = m.rust(
        "twierdza_stal", ("#0E1620", "#26384A", "#4E6678"), "#5A2A14", 0.28, 0.7
    )
    rusty = m.rust(
        "twierdza_rdza", ("#30140A", "#74381C", "#AC6438"), "#26323C", 0.35, 0.9
    )
    edge = k.paint(
        "twierdza_rura",
        ["#3C4650", "#7C868C", "#C0BCB0"],
        scale=1.5,
        wrinkles=0.6,
        patches=("#7A3C1C", 0.35),
        rough=0.4,
        metal=0.3,
    )
    amber = z.lit(
        "twierdza_zar", ["#A85810", "#E89420", "#FFD060"], "#FFC040", 1.6, 1.0, 3
    )
    screen = z.lit(
        "twierdza_ekran", ["#2C6C80", "#5CB4C0", "#B8ECEC"], "#D0FCFF", 1.0, 1.0, 1.2
    )
    rng = np.random.default_rng(21)
    k.add(
        "twierdza_szescian",
        m.block(7.4, 7.4, 5.2, (0, 0, LOW), 1.0, 0.12, 0.1),
        steel,
        turn,
    )
    k.add(
        "twierdza_polka",
        m.block(8.6, 8.6, 0.6, (0, 0, LOW + 1.2), 1.0, 0.1, 0.1),
        rusty,
        turn,
    )
    k.add(
        "twierdza_dno",
        m.loft(
            [
                (LOW - 3.4, 0.5, 0.5, 5),
                (LOW - 1.6, 1.7, 1.7, 7),
                (LOW + 0.1, 3.5, 3.5, 14),
            ],
            120,
            60,
            lambda s, t: 0.05 * np.sin(31 * t) + 0.03 * np.sin(57 * t + s),
        ),
        steel,
        turn,
    )
    # plates and rims on the four walls
    plates, rims, extra = [], [], []
    for side in range(4):
        x = -3.5
        while x < 3.2:
            wide = rng.uniform(0.9, 1.9)
            for w, high in ((LOW + 2.0, rng.uniform(2.3, 3.0)), (LOW + 0.05, 1.0)):
                a, b = min(wide, 3.6 - x) - 0.14, high
                if a < 0.5:
                    continue
                line = d.outline(
                    [
                        (-a / 2, 0.15),
                        (-a / 2 + 0.15, 0),
                        (a / 2 - 0.15, 0),
                        (a / 2, 0.15),
                        (a / 2, b - 0.15),
                        (a / 2 - 0.15, b),
                        (0.15 - a / 2, b),
                        (-a / 2, b - 0.15),
                    ],
                    60,
                    soft=False,
                )
                loc = (x + wide / 2, -3.72, w)
                plates.append(
                    f.turned(
                        m.moved(d.board(line, -rng.uniform(0.08, 0.3), 0.1, 0.05), loc),
                        90 * side,
                        2,
                    )
                )
                rims.append(
                    f.turned(
                        m.moved(
                            f.tube(
                                [
                                    (0.84 * q, -0.32, 0.84 * (e - b / 2) + b / 2, 0.05)
                                    for q, e in line
                                ],
                                90,
                                8,
                                closed=True,
                                hint=(0, 1, 0),
                            ),
                            loc,
                        ),
                        90 * side,
                        2,
                    )
                )
            x += wide
        for _ in range(5):
            q, w = rng.uniform(-3.3, 3.3), LOW + rng.uniform(3.4, 5.1)
            long = rng.uniform(1.0, 2.4)
            pipe = [
                (q, -3.6, w, 0.09),
                (q, -4.1, w, 0.09),
                (q + 0.1, -4.15, w - 0.5 * long, 0.09),
                (q + 0.8, -4.15, w - long, 0.09),
                (q + 0.8, -3.6, w - long - 0.1, 0.09),
            ]
            extra.append(f.turned(f.tube(pipe, 60, 10), 90 * side, 2))
    k.add("twierdza_plyty", f.gather(plates), steel, turn)
    k.add("twierdza_obrecze", f.gather(rims + extra), edge, turn)
    # the roof: blocks round a flat screen
    blocks = []
    for _ in range(78):
        x, y = rng.uniform(-3.5, 3.5, 2)
        if max(abs(x), abs(y)) < 1.9 or (
            x < -1.2 and y < -1.2 and x > -3.4 and y > -3.4
        ):
            continue
        a, b, high = rng.uniform(0.5, 1.7), rng.uniform(0.4, 1.0), rng.uniform(0.3, 1.0)
        if rng.random() < 0.5:
            a, b = b, a
        blocks.append(m.block(a, b, high, (x, y, LOW + 5.1), 0.96, 0.05, 0.05))
    k.add("twierdza_dach", f.gather(blocks), rusty, turn)
    a = rng.uniform(-3.4, 3.4, (420, 2))
    a = a[np.abs(a).max(1) > 1.95]
    flat = np.hstack([a, np.full((len(a), 1), LOW + 5.6)])
    k.add(
        "twierdza_osprzet",
        czesci.crust(
            flat,
            np.tile((0, 0, 1.0), (len(a), 1)),
            0.08 + 0.2 * rng.random(len(a)) ** 2,
            5,
        ),
        edge,
        turn,
    )
    panel = m.block(3.4, 3.4, 0.3, (0, 0, LOW + 5.1), 1.0, 0.05, 0.05)
    panel.s = np.linalg.norm(panel.verts[:, :2] - (0.3, 0.4), axis=1) / 2.6
    k.add("twierdza_ekran", panel, screen, turn)
    bars = [
        f.tube([(x, -1.75, LOW + 5.45, 0.09), (x, 1.75, LOW + 5.45, 0.09)], 8, 10)
        for x in (-1.75, 0, 1.75)
    ]
    bars += [
        f.tube([(-1.75, y, LOW + 5.45, 0.09), (1.75, y, LOW + 5.45, 0.09)], 8, 10)
        for y in (-1.75, 1.75)
    ]
    k.add("twierdza_ramy", f.gather(bars), rusty, turn)
    ember = f.gather(
        [
            m.block(1.1, 1.0, 1.5, (-2.6, -2.7, LOW + 5.0), 1.0, 0.06, 0.05),
            m.block(0.8, 1.5, 0.9, (-1.7, -2.4, LOW + 5.0), 1.0, 0.06, 0.05),
        ]
    )
    ember.s = np.clip((LOW + 6.7 - ember.verts[:, 2]) / 1.4, 0, 1)
    k.add("twierdza_zar", ember, amber, turn)
    # two broken bridges, as in the pictures
    arms = [
        m.block(2.0, 5.0, 1.3, (1.0, 5.6, LOW + 3.6), 0.9, 0.1, 0.1),
        f.turned(m.block(1.6, 4.0, 1.1, (0, 5.4, LOW + 3.3), 0.9, 0.1, 0.1), -90, 2),
    ]
    k.add("twierdza_mosty", f.gather(arms), rusty, turn)
    n = 520
    a = rng.uniform(-1, 1, n)
    side = rng.integers(0, 4, n)
    x = np.where(side < 2, 4.2 * a, np.where(side == 2, 4.2, -4.2))
    y = np.where(side == 0, -4.2, np.where(side == 1, 4.2, 4.2 * a))
    drops = [
        m.drips(np.stack([x, y, np.full(n, LOW + 1.25)], -1), 0.4, 4.2, 0.06, 6, 0.03)
    ]
    a = rng.normal(0, 1.3, (220, 2)).clip(-2.9, 2.9)
    drops.append(
        m.drips(
            np.hstack(
                [a, (LOW - 0.3 - 1.0 * (3 - np.abs(a).max(1, keepdims=True)).clip(0))]
            ),
            0.6,
            2.4,
            0.09,
            7,
            0.02,
        )
    )
    form = f.gather(drops)
    form.verts[:, 2] = np.maximum(form.verts[:, 2], 0)
    k.add("twierdza_sople", form, steel, turn)
    rods = [
        czesci.wire(
            [(3.6, -3.6, LOW + 4.8), (5.2, -4.4, LOW + 4.0), (6.6, -5.0, LOW + 3.4)],
            0.035,
            30,
            7,
        ),
        czesci.wire([(-3.4, 3.2, LOW + 5.6), (-3.8, 3.4, LOW + 8.8)], 0.04, 10, 7),
        czesci.wire([(3.2, 3.2, LOW + 5.6), (3.4, 3.5, LOW + 8.0)], 0.03, 10, 7),
    ]
    k.add("twierdza_antena", f.gather(rods), edge, turn)
    return root
