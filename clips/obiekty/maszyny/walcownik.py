# ABOUTME: Low road roller: two bean-shaped rusty sides with a painted band and scales, a dark ribbed drum between them.
# ABOUTME: Wheels and drum turn round y (origin in the axle); the lattice plate opens with + round y at its front hinge.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 8606b58be6c2d57d_2.jpg: dwa rdzawe boki jak fasole, turkusowo-żółty pas u góry, barwne łuski, uniesiona kratowana płyta, ciemny żebrowany walec, fioletowe koła z turkusowymi postrzępionymi osiami"
SIZE = (8.86, 8.18, 4.18)  # metres: x, y, z
PARTS = (
    "walcownik_walec",
    "walcownik_plyta",
    *(f"walcownik_kolo_{i}" for i in range(4)),
)
VIEW = 14
SIDE = (  # x, z of the near side, from its rear end over the top; the drum is at the rear
    (-4.5, 1.25), (-4.2, 2.15), (-3.3, 2.75), (-2.0, 3.15), (-0.5, 3.45), (1.2, 3.5), (2.8, 3.05), (3.9, 2.2), (4.35, 1.2),
    (4.1, 0.45), (3.3, 0.12), (2.5, 0.3), (2.3, 0.95), (2.0, 1.25), (1.3, 1.25), (0.95, 1.0), (0.75, 0.6), (-0.7, 0.55), (-1.6, 0.4), (-2.6, 0.1), (-3.7, 0.15), (-4.3, 0.6),
)  # fmt: skip
OUT, DEEP = 2.5, 1.15  # outer face and thickness of a side
DRUM = (-2.95, 1.42)  # x and height of the axle of the drum
HINGE = (0.7, 3.95)  # x and height of the hinge of the plate


def top_line(a, b, n=14, rise=0.04):
    """Points along the upper edge of a side from x = a to x = b."""
    p = f.curve(np.array(SIDE[:9], float), 200)
    x = np.linspace(a, b, n)
    return x, np.interp(x, p[:, 0], p[:, 1]) + rise


def holds(line, p, q):
    """True when a circle of radius q round p is inside the closed line."""
    a, b = line, np.roll(line, -1, 0)
    cross = (a[:, 1] > p[1]) != (b[:, 1] > p[1])
    x = a[:, 0] + (p[1] - a[:, 1]) * (b[:, 0] - a[:, 0]) / np.where(
        cross, b[:, 1] - a[:, 1], 1
    )
    within = np.sum(cross & (x > p[0])) % 2 == 1
    return within and np.linalg.norm(line - p, axis=1).min() > q


def band(a, b, y, r, wide):
    """Flat painted strip on the edge, across the thickness of the side."""
    x, w = top_line(a, b)
    thick = r * np.minimum(1, 4 * np.sin(np.linspace(0.12, np.pi - 0.12, len(x))))
    return f.tube(
        np.stack([x, 0 * x + y, w, thick], -1),
        60,
        20,
        wide=wide,
        relief=f.folds(1.5, 0.12, 4),
    )


def figure():
    root = k.empty("walcownik")
    rng = np.random.default_rng(42)
    red = k.paint("walcownik_rdza", ["#34100C", "#6C2214", "#983A1C"], scale=0.9, wrinkles=0.9, rough=0.9, patches=("#2A100C", 0.3))  # fmt: skip
    ochre = m.rust("walcownik_zolty", ("#8A5210", "#C8861C", "#E8B438"), "#4A2410", 0.4)
    teal = m.rust("walcownik_turkus", ("#1C6C7C", "#30A4B4", "#6CD0D0"), "#C89030", 0.2)
    dark = k.paint(
        "walcownik_czern",
        ["#0C0A08", "#1E1A14", "#3C3424"],
        scale=0.9,
        wrinkles=0.8,
        rough=0.85,
    )
    drum = k.paint(
        "walcownik_zebra",
        ["#0C0A06", "#302A18", "#8A7A48"],
        scale=0.9,
        wrinkles=0.8,
        rough=0.7,
    )
    purple = k.paint(
        "walcownik_fiolet",
        ["#2A0E48", "#56208C", "#7C3CB4"],
        scale=1.2,
        wrinkles=0.6,
        rough=0.9,
    )
    shades = [m.rust(f"walcownik_luska_{q}", c, "#4A2A18", 0.25) for q, c in (
        ("zielen", ("#2C5C4C", "#4C9078", "#80B898")), ("morska", ("#24606C", "#3C98A0", "#78C0BC")),
        ("ruda", ("#6A2410", "#A84420", "#D07038")), ("miod", ("#8A5818", "#C08C2C", "#DCB450")))]  # fmt: skip

    line = d.outline(SIDE, 220)
    centre = np.array((0.1, 2.1))
    slabs, scales, rings, holes = [], [[] for _ in shades], [], []
    for s in (-1, 1):
        front, back = sorted((s * OUT, s * (OUT - DEEP)))
        slabs.append(d.board(line, front, back, 0.3, centre))
        face = s * (OUT + 0.01)
        flat = np.array((1, 0.05, 1))
        for _ in range(180):  # coloured scales below the band
            i = rng.integers(len(line))
            p = centre + rng.uniform(0.76, 0.93) * (line[i] - centre)
            if p[1] < 1.9 or p[0] < -2.4 or rng.random() > 0.35 + 0.5 * (p[1] > 2.6):
                continue
            q = rng.uniform(0.08, 0.23)
            tint = rng.choice(4, p=(0.35, 0.3, 0.2, 0.15))
            scales[tint].append(
                f.ball(flat * (q, 1, 0.85 * q), (p[0], face, p[1]), 8, 14)
            )
        for _ in range(46):  # round rusty scales on the whole face
            i = rng.integers(len(line))
            p = centre + rng.uniform(0.15, 0.7) * (line[i] - centre)
            q = rng.uniform(0.07, 0.17)
            if not holds(line, p, q + 0.12):
                continue

            path = [
                (p[0] + q * np.cos(a), face, p[1] + q * np.sin(a), 0.028)
                for a in np.linspace(0, f.TAU, 13)
            ]
            rings.append(f.tube(path, 24, 6, closed=True, hint=(0, 1, 0)))
        for _ in range(80):  # black dots on the yellow end
            x = rng.uniform(-4.2, -2.4)
            p = centre + rng.uniform(0.82, 0.97) * (
                np.array((x, top_line(x, x, 1)[1][0])) - centre
            )
            q = rng.uniform(0.025, 0.06)
            holes.append(
                f.ball((q, 0.03, 1.3 * q), (p[0], face + s * 0.03, p[1]), 6, 8)
            )
    k.add("walcownik_boki", f.gather(slabs), red, root)
    for look, forms, name in zip(
        shades, scales, ("zielen", "morska", "ruda", "miod"), strict=True
    ):
        k.add(f"walcownik_luski_{name}", f.gather(forms), look, root)
    k.add("walcownik_guzy", f.gather(rings), red, root)
    k.add("walcownik_dziury", f.gather(holes), dark, root)

    middle = OUT - DEEP / 2
    k.add(
        "walcownik_pas",
        f.gather([band(-2.8, 3.2, s * middle, 0.13, 4.7) for s in (-1, 1)]),
        teal,
        root,
    )
    k.add(
        "walcownik_obrzeze",
        f.gather([band(-0.3, 2.9, s * (OUT - 0.02), 0.09, 0.8) for s in (-1, 1)]),
        ochre,
        root,
    )
    # the yellow end: a thin plate on the side that follows its edge
    ends = []
    for s in (-1, 1):
        x, w = top_line(-4.45, -2.0, 16, 0.0)
        rim = np.stack([x, w], -1)
        inner = centre + 0.76 * (rim - centre)
        low, high = sorted((s * (OUT - 0.1), s * (OUT + 0.03)))
        ends.append(
            d.board(
                np.vstack([rim * (0.985, 0.985), inner[::-1]]), low, high, 0.03, inner=8
            )
        )
        ends.append(band(-4.4, -2.4, s * middle, 0.12, 4.5))
    k.add("walcownik_konce", f.gather(ends), ochre, root)

    # body between the sides, with a turquoise hood
    inside = d.board(d.outline([(3.9, 1.1), (3.6, 2.1), (2.7, 2.85), (1.2, 3.3), (-0.8, 3.2), (-1.3, 2.2), (-1.0, 1.4), (1, 1.3), (2.6, 0.8)], 120), -1.5, 1.5, 0.05)  # fmt: skip
    k.add("walcownik_wnetrze", inside, dark, root)
    x, w = top_line(-0.4, 3.7, 14, -0.12)
    hood = f.tube(np.stack([x, 0 * x, w, 0 * x + 0.12], -1), 60, 24, wide=12.5)
    k.add("walcownik_maska", hood, teal, root)

    # ribbed drum; its ribs are not quite even, so the film sees it turn
    roll = k.empty("walcownik_walec", root, (DRUM[0], 0, DRUM[1]))
    ribs = lambda s, t: 0.3 * (np.abs(np.sin(np.pi * 3.1 * s + 0.35 * np.sin(t))) ** 0.9 - 1) + 0.012 * np.sin(5 * t + 2 * s)  # fmt: skip
    form = f.lathe([(-1.62, 0.05), (-1.62, 1.2), (-1.5, 1.33), (0, 1.35), (1.5, 1.33), (1.62, 1.2), (1.62, 0.05)], 190, 90, relief=ribs)  # fmt: skip
    k.add("walcownik_beben", f.turned(form, 90, 2), drum, roll)
    k.add(
        "walcownik_wal",
        f.tube([(0, -1.9, 0, 0.3), (0, 1.9, 0, 0.3)], 8, 20),
        dark,
        roll,
    )

    # lattice plate over the drum, on a hinge at the hump
    plate = k.empty("walcownik_plyta", root, (HINGE[0], 0, HINGE[1]), (0, -6, 0))
    long, half = 5.0, 1.95
    k.add(
        "walcownik_blat",
        m.block(long, 2 * half, 0.16, (-long / 2, 0, -0.08), 1.0, 0.05, 0.05),
        dark,
        plate,
    )
    bars = []
    for i, x in enumerate(
        np.arange(0.35, long - 0.75, 0.42)
    ):  # slanted slats in rows, like a basket
        for j, y in enumerate(np.arange(-half + 0.25, half - 0.1, 0.52)):
            turn = 0.16 if (i + j) % 2 else -0.16
            bars.append(f.tube([(-x - turn, y - 0.22, 0.1, 0.06), (-x, y, 0.17, 0.085), (-x + turn, y + 0.22, 0.1, 0.06)], 10, 8))  # fmt: skip
    k.add("walcownik_plecionka", f.gather(bars), drum, plate)
    frame = [
        (-0.05, -half, 0.05),
        (-long, -half, 0.05),
        (-long, half, 0.05),
        (-0.05, half, 0.05),
    ]
    edges = [f.tube([(*a, 0.12), (*b, 0.12)], 14, 10, relief=f.folds(2, 0.2, i)) for i, (a, b) in enumerate(zip(frame, frame[1:] + frame[:1], strict=True))]  # fmt: skip
    k.add("walcownik_rama", f.gather(edges), dark, plate)
    k.add("walcownik_listwa", m.block(0.5, 2 * half - 0.2, 0.1, (0.4 - long, 0, 0.07), 1.0, 0.03, 0.03), red, plate)  # fmt: skip
    k.add(
        "walcownik_naroznik",
        m.block(1.1, 0.75, 0.1, (-0.65, -half + 0.4, 0.12), 0.9, 0.03, 0.05),
        ochre,
        plate,
    )
    props = [f.tube([(x, y, low, 0.09), (x, y, high, 0.09)], 6, 10) for x, low, high in ((HINGE[0], 3.3, HINGE[1]),) for y in (-1.75, 1.75)]  # fmt: skip
    props.append(f.tube([(HINGE[0], -2.05, HINGE[1], 0.13), (HINGE[0], 2.05, HINGE[1], 0.13)], 20, 12))  # fmt: skip
    legs = [
        f.tube([(x, y, low, 0.09), (x, y, -0.05, 0.09)], 6, 10)
        for x, low in ((-2.4, -0.62), (-3.9, -1.0))
        for y in (-1.75, 1.75)
    ]
    k.add("walcownik_nozki", f.gather(legs), dark, plate)  # they rise with the plate
    k.add("walcownik_wsporniki", f.gather(props), dark, root)

    # wheels: a flat purple face, stepped rings behind it, a frayed turquoise axle
    for i, (x, s, r) in enumerate(
        ((3.25, -1, 0.95), (-2.85, -1, 1.15), (3.25, 1, 0.95), (-2.85, 1, 1.15))
    ):
        wheel = k.empty(f"walcownik_kolo_{i}", root, (x, s * (OUT + 0.3), r + 0.02))
        rows = [(-0.5, 0.02), (-0.5, 0.94), (-0.42, 1.0), (-0.2, 1.0), (-0.16, 0.9), (-0.08, 0.93), (0.08, 0.93), (0.12, 0.82), (0.28, 0.85), (0.32, 0.74), (0.4, 0.72), (0.4, 0.02)]  # fmt: skip
        teeth = lambda q, t: 0.018 * np.sign(np.sin(46 * t)) * (np.abs(q) < 0.12)
        disc = f.lathe([(q, r * p) for q, p in rows], 100, 276, relief=teeth)
        k.add(f"walcownik_tarcza_{i}", f.turned(disc, 90 * s, 2), purple, wheel)
        ring = [
            (0.24 * np.cos(a), s * 0.52, 0.24 * np.sin(a), 0.05)
            for a in np.linspace(0, f.TAU, 17)
        ]
        axle = [f.tube(ring, 40, 8, closed=True, hint=(0, 1, 0))]
        end = np.array((0.12, s * 0.95, -0.12))
        axle.append(f.tube([(0, s * 0.35, 0, 0.13), (0.03, s * 0.8, -0.03, 0.11), (*end, 0.13)], 24, 12, relief=f.folds(6, 0.25, i)))  # fmt: skip
        n = 26
        ways = np.stack(
            [
                rng.normal(0.1, 0.7, n),
                s * rng.uniform(0.2, 1.0, n),
                rng.normal(-0.25, 0.6, n),
            ],
            -1,
        )
        axle.append(czesci.hairs(np.tile(end, (n, 1)), ways, rng.uniform(0.16, 0.42, n), np.full(n, 0.045), (0, 0, -0.2), 0.06, 7, 6, i))  # fmt: skip
        k.add(f"walcownik_os_{i}", f.gather(axle), teal, wheel)
    return root
