# ABOUTME: Machine cube that hangs in the air with one corner to the viewer: plates, pipes, long drops.
# ABOUTME: twierdza_zar (amber) and twierdza_ekran (blue) glow; twierdza_sople are the drops, twierdza_antena the thin rods.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import mechanika as m
import zielnik as z

PATTERN = "itoito ee66375f526e42db_1.jpg i _6.jpg: sześcian z płyt i rur rogiem do widza, warstwowy dach, świecący bursztynowy klocek, błękitny ekran, sople w dół"
SIZE = (18.57, 18.05, 21.28)  # metres: x, y, z
VIEW = 32  # degrees: the roof with the blue screen must be visible
PARTS = ("twierdza_zar", "twierdza_ekran", "twierdza_sople", "twierdza_antena")
LOW = 6.0  # height of the lower side of the cube


def clad(out, wide, low, high, count, side, rng):
    """Plates and pipes for one wall that lies `out` metres from the middle: steel, rusty, pipes."""
    steel, rusty, pipes = [], [], []
    for i in range(count):
        a, b = min(rng.uniform(0.6, 3.0), wide), rng.uniform(0.5, 2.6)
        x, w = rng.uniform(-(wide - a) / 2, (wide - a) / 2), rng.uniform(low, high - b)
        deep = 0.08 + 0.3 * i / count
        plate = m.block(a, 0.3, b, (x, 0.15 - out - deep, w), 1.0, 0.04, 0.05, count=64)
        (rusty if rng.random() < 0.33 else steel).append(f.turned(plate, 90 * side, 2))
        if i % 4 == 0:
            q, y = 0.36, -out - deep - 0.01
            rim = [
                (x + (a - q) / 2 * u, y, w + b / 2 + (b - q) / 2 * v, 0.05)
                for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))
            ]
            rim = [f.tube([rim[j], rim[j + 1]], 4, 8) for j in range(4)]
            pipes += [f.turned(p, 90 * side, 2) for p in rim]
    for _ in range(4):  # long pipes with a bend
        x, y = rng.uniform(-0.45, 0.2) * wide, -out - 0.5
        top, end = (
            rng.uniform(0.7, 1.0) * (high - low) + low,
            rng.uniform(0.0, 0.35) * (high - low) + low,
        )
        turn = 0.25 * wide * rng.uniform(0.4, 1)
        path = [
            (x, -out, top, 0.09),
            (x, y, top - 0.1, 0.09),
            (x, y, (top + end) / 2, 0.09),
            (x + turn, y, (top + end) / 2 - 0.4, 0.09),
            (x + turn, y, end + 0.1, 0.09),
            (x + turn, -out, end, 0.09),
        ]
        pipes.append(f.turned(f.tube(path, 70, 10), 90 * side, 2))
    return steel, rusty, pipes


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
        ["#1C2836", "#46586A", "#8696A0"],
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
    # plates of many sizes that lie over each other on the four walls
    walls = [clad(3.7, 7.2, LOW + 0.1, LOW + 5.0, 30, i, rng) for i in range(4)]
    blocks = []
    for i in range(64):  # the roof: blocks of many heights round the flat screen
        along, out = rng.uniform(-3.5, 3.5), rng.uniform(2.75, 3.4)
        size = (
            rng.uniform(0.6, 1.9),
            rng.uniform(0.5, 0.95),
            0.25 + 1.0 * rng.random() ** 2,
        )
        x, y, wide, deep = (
            (along, out, *size[:2]) if i % 2 else (out, along, size[1], size[0])
        )
        x, y = (x, y) if i % 4 < 2 else (-x, -y)
        if x < -1.4 and y < -1.4:
            continue  # the place of the ember
        blocks.append(
            m.block(wide, deep, size[2], (x, y, LOW + 5.1), 0.96, 0.05, 0.05, count=64)
        )
    panel = m.block(4.6, 4.6, 0.3, (0, 0, LOW + 5.1), 1.0, 0.05, 0.05)
    panel.s = np.linalg.norm(panel.verts[:, :2] - (0.3, 0.4), axis=1) / 3.4
    k.add("twierdza_ekran", panel, screen, turn)
    bars = [
        m.block(0.34, 4.9, 0.14, (x, 0, LOW + 5.36), 1.0, 0.03, 0.02)
        for x in (-2.3, 0.5, 2.3)
    ]
    bars += [
        m.block(4.9, 0.34, 0.14, (0, y, LOW + 5.37), 1.0, 0.03, 0.02)
        for y in (-2.3, 2.3)
    ]
    k.add("twierdza_ramy", f.gather(bars), rusty, turn)
    nuts = [
        (x, y, LOW + 5.52) for x in (-2.3, 0.5, 2.3) for y in np.linspace(-2.3, 2.3, 6)
    ]
    k.add("twierdza_nity", m.bolts(nuts, 0.09, "z"), edge, turn)
    ember = f.gather(
        [
            m.block(1.3, 1.1, 0.9, (-2.6, -2.8, LOW + 5.0), 1.0, 0.06, 0.05),
            m.block(0.9, 1.7, 0.6, (-1.5, -2.6, LOW + 5.0), 1.0, 0.06, 0.05),
        ]
    )
    ember.s = np.clip((LOW + 6.1 - ember.verts[:, 2]) / 1.0, 0, 1)
    k.add("twierdza_zar", ember, amber, turn)
    # two arms: one goes away from the viewer, one stands upright
    k.add(
        "twierdza_ramie_stal",
        f.gather(
            [
                m.block(3.6, 11.0, 2.4, (0.6, 8.6, LOW + 2.4), 1.0, 0.1, 0.05),
                m.block(3.4, 3.4, 15.0, (5.2, 0.6, LOW + 1.0), 1.0, 0.1, 0.05),
            ]
        ),
        steel,
        turn,
    )
    slabs = [
        m.block(
            rng.uniform(1.5, 3.9),
            rng.uniform(0.7, 1.7),
            rng.uniform(0.2, 0.7),
            (0.6 + rng.uniform(-0.5, 0.5), y, LOW + 4.75),
            1.0,
            0.05,
            0.05,
            count=64,
        )
        for y in np.arange(4.2, 13.8, 0.9)
    ]
    k.add("twierdza_dach", f.gather(blocks + slabs), rusty, turn)
    for i in range(4):  # the walls of the upright arm
        steels, rusts, tubes = clad(1.7, 3.2, LOW + 5.6, LOW + 15.9, 22, i, rng)
        walls.append(
            [
                [m.moved(q, (5.2, 0.6, 0)) for q in part]
                for part in (steels, rusts, tubes)
            ]
        )
    k.add("twierdza_plyty", f.gather([q for w in walls for q in w[0]]), steel, turn)
    k.add(
        "twierdza_plyty_rdza", f.gather([q for w in walls for q in w[1]]), rusty, turn
    )
    k.add("twierdza_obrecze", f.gather([q for w in walls for q in w[2]]), edge, turn)
    under = np.stack(
        [
            rng.uniform(-1.1, 2.3, 170),
            rng.uniform(4.6, 13.9, 170),
            np.full(170, LOW + 2.5),
        ],
        -1,
    )
    k.add("twierdza_ramie_sople", m.drips(under, 0.3, 3.4, 0.07, 8, 0.02), steel, turn)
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
