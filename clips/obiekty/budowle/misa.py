# ABOUTME: Rust-red city 16 metres high: a bowl of two decks full of masts, on one trunk with roots.
# ABOUTME: Nothing turns in the original; masts and drips are separate, so a film can bend them. misa_kropla is one large drop on the rim.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 5489c1f89fdddbb9_3.jpg: dwa okrągłe pokłady, stożek w dół, pionowa ostroga z przodu, iglice na brzegu, zacieki, korzenie u podstawy"
SIZE = (12.52, 13.96, 16.21)  # metres: x, y, z
PARTS = ("misa_maszty", "misa_iglice", "misa_krople", "misa_kropla")
DROP = (2.85, -4.9, 8.56)  # where the large drop hangs on the lower rim


def figure():
    root = k.empty("misa")
    red = d.carved("misa_rdza", ["#2A120A", "#5E2814", "#8E4420"], "#8E5028", "#0E0A08", scale=2.2, depth=0.06, wear="#24302C", rough=0.85)  # fmt: skip
    deck = k.paint(
        "misa_poklad",
        ["#4A1E10", "#8A3E20", "#BC6A3C"],
        scale=0.8,
        wrinkles=1.0,
        patches=("#A09C90", 0.15),
        rough=0.9,
    )
    dark = k.paint(
        "misa_ciemny",
        ["#120C0A", "#34180E", "#6A3018"],
        scale=1.0,
        wrinkles=1.0,
        rough=0.9,
    )
    gold = k.paint(
        "misa_maszt",
        ["#6A3414", "#A8602C", "#D89A58"],
        scale=2,
        wrinkles=0.8,
        rough=0.7,
    )
    spine = k.paint(
        "misa_kregoslup",
        ["#3A1A0E", "#7E3E1E", "#B87444"],
        scale=2,
        wrinkles=0.8,
        rough=0.7,
    )
    rng = np.random.default_rng(9)
    plates = rng.uniform(-1, 1, (40, 60))

    def relief(s, t):
        """Hanging plates of different length."""
        i = np.clip((s * 1.9).astype(int), 0, 39)
        j = (t / f.TAU * 60).astype(int) % 60
        return 0.055 * plates[i, j] * (s > 3)

    side = [(3.0, 1.15), (3.8, 1.35), (5.0, 2.2), (6.4, 3.4), (8.0, 4.9), (8.5, 5.45), (8.55, 5.7), (8.7, 5.75), (8.76, 5.5), (8.8, 5.0), (9.3, 5.1), (11.2, 5.75), (11.4, 5.9), (11.5, 5.85), (11.55, 5.6), (11.6, 0.02)]  # fmt: skip
    k.add("misa_kadlub", f.upright(f.lathe(side, 260, 240, relief=relief)), red, root)
    lids = [
        f.upright(
            f.lathe(
                [(8.7, 5.0), (8.8, 5.75), (8.84, 5.7), (8.86, 5.0)],
                20,
                120,
                hollow=True,
            )
        ),
        f.upright(
            f.lathe(
                [(11.5, 5.86), (11.64, 5.8), (11.7, 4), (11.85, 0.02)],
                40,
                120,
                relief=f.folds(2, 0.01, 3),
            )
        ),
    ]
    k.add("misa_poklady", f.gather(lids), deck, root)
    root_relief = lambda s, t: (
        0.10 * np.abs(np.sin(5.5 * t + 0.5 * np.sin(s))) + 0.05 * np.sin(17 * t + s)
    )
    trunk = [
        (0, 4.6),
        (0.12, 3.4),
        (0.5, 2.3),
        (1.2, 1.55),
        (2.2, 1.2),
        (3.2, 1.12),
        (4.2, 1.3),
    ]
    k.add(
        "misa_pien", f.upright(f.lathe(trunk, 110, 160, relief=root_relief)), dark, root
    )
    spur = [
        (0, -5.75, 9.7, 0.1),
        (0, -5.78, 9.1, 0.19),
        (0, -5.55, 8.4, 0.19),
        (0, -4.95, 7.9, 0.18),
        (0, -3.48, 6.4, 0.17),
        (0, -2.28, 5.0, 0.17),
        (0, -1.42, 3.8, 0.17),
        (0, -1.22, 3.0, 0.17),
        (0, -1.28, 2.1, 0.16),
        (0, -1.75, 1.1, 0.14),
        (0, -2.6, 0.45, 0.12),
        (0, -4.0, 0.12, 0.07),
    ]
    k.add(
        "misa_ostroga", f.tube(spur, 160, 20, relief=f.folds(2.5, 0.14, 2)), spine, root
    )
    veins = []
    for a in rng.uniform(0, f.TAU, 46):
        q = rng.uniform(4, 7.6)
        b = a + rng.normal(0, 0.12)
        veins.append(
            f.tube(
                [
                    (1.3 * np.cos(a), 1.3 * np.sin(a), 2.4, 0.07),
                    (1.9 * np.cos(a), 1.9 * np.sin(a), 0.9, 0.09),
                    (3.2 * np.cos(b), 3.2 * np.sin(b), 0.18, 0.07),
                    (q * np.cos(b), q * np.sin(b), 0.02, 0.02),
                ],
                34,
                8,
            )
        )
    k.add("misa_korzenie", f.gather(veins), dark, root)
    lines = []
    for w, q in ((10.9, 5.62), (10.2, 5.4), (9.6, 5.2)):
        lines.append(
            f.tube(
                [
                    (1.01 * q * np.cos(a), 1.01 * q * np.sin(a), w, 0.035)
                    for a in np.linspace(0, f.TAU, 60)
                ],
                160,
                6,
            )
        )
    walls = czesci.sow(
        f.upright(f.lathe([(9.0, 5.03), (11.1, 5.72)], 30, 100, hollow=True)),
        420,
        lambda v, n: v[:, 1] < 3,
        4,
    )
    lines.append(
        czesci.crust(
            walls[0], walls[1], 0.05 + 0.13 * rng.random(420) ** 2, 4, (0, 0, 1)
        )
    )
    k.add("misa_osprzet", f.gather(lines), red, root)

    front = [
        (-0.85, -4.9, 11.6, 4.4, 0.26),
        (0.0, -5.2, 11.6, 4.6, 0.2),
        (0.75, -4.9, 11.6, 3.2, 0.2),
        (0.95, -4.8, 11.6, 4.4, 0.24),
    ]
    k.add("misa_maszty", m.spires(front, 3, 16), gold, root)
    places = []
    for a in np.concatenate(
        [
            rng.uniform(-0.15, np.pi + 0.15, 52),
            [np.pi * q for q in (0.98, 0.9, 0.82, 0.03, 0.1, 0.2)],
        ]
    ):
        q = rng.uniform(5.0, 5.7)
        high = 0.5 + 3.4 * rng.random() ** 2.6
        places.append((q * np.cos(a), q * np.sin(a), 11.55, high, 0.05 + 0.05 * high))
    k.add("misa_iglice", m.spires(places, 40), gold, root)
    a = rng.uniform(0, f.TAU, 620)
    low = rng.random(620) < 0.6
    q = np.where(low, 5.6, 5.75)
    roots = np.stack([q * np.cos(a), q * np.sin(a), np.where(low, 8.6, 11.4)], -1)
    k.add("misa_krople", m.drips(roots, 0.3, 4.2, 0.04, 5, 0.02), dark, root)
    wet = k.paint("misa_woda", ["#4A2412", "#8A4E26", "#C08A50"], scale=1.5, rough=0.12, coat=0.8)  # fmt: skip
    side = [(0.12, 0.16), (0.0, 0.13), (-0.2, 0.06), (-0.55, 0.05), (-0.8, 0.12), (-1.05, 0.28), (-1.3, 0.36), (-1.52, 0.3), (-1.65, 0.14), (-1.67, 0.01)]  # fmt: skip
    drop = k.empty("misa_kropla", root, DROP)
    k.add("misa_kropla_woda", f.upright(f.lathe(side, 60, 48)), wet, drop)
    return root
