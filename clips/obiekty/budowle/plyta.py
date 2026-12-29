# ABOUTME: Heavy slab 15 metres high on a flared stem that melts into the ground; needle towers grow on its back edge.
# ABOUTME: plyta_iglice are the towers, plyta_krople the drops under the edge, plyta_korzenie the pale roots.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 5489c1f89fdddbb9_4.jpg: prostokątna płyta rogiem do widza, noga rozlana u dołu, iglice na tylnej krawędzi, rdzawy brzeg, jasne korzenie"
SIZE = (14.74, 13.99, 15.25)  # metres: x, y, z
PARTS = ("plyta_iglice", "plyta_krople", "plyta_korzenie")


def figure():
    root = k.empty("plyta")
    turn = k.empty("plyta_obrot", root, rot=(0, 0, -34))
    stem = k.paint(
        "plyta_noga",
        ["#0E1414", "#22302E", "#40524E"],
        scale=0.7,
        wrinkles=1.0,
        bands=0.6,
        patches=("#5A2814", 0.25),
        rough=0.8,
    )
    top = k.paint(
        "plyta_wierzch",
        ["#5A2A18", "#96583A", "#C09C80"],
        scale=0.9,
        wrinkles=1.0,
        cracks=0.5,
        crack_scale=1.6,
        patches=("#60706C", 0.3),
        rough=0.75,
    )
    needle = k.paint(
        "plyta_iglica",
        ["#1C1814", "#44382C", "#7C6850"],
        scale=1.5,
        wrinkles=1.0,
        rough=0.9,
    )
    pale = k.paint(
        "plyta_korzen", ["#6A5038", "#A88460", "#DCC4A0"], scale=2, wrinkles=0.8
    )
    streaks = lambda s, t: (
        (0.014 * np.sin(61 * t) + 0.012 * np.sin(97 * t + 1))
        * np.clip((s - 1) / 3, 0, 1)
        + 0.03 * np.sin(23 * t) * np.exp(-s)
    )
    rows = [(0, 6.4, 5.6, 2), (0.15, 5.2, 4.4, 2.2), (0.8, 4.0, 3.1, 2.6), (2.2, 3.3, 2.4, 3), (4.5, 3.4, 2.4, 4), (7.0, 4.1, 2.7, 6),
            (8.8, 5.0, 3.0, 9), (9.3, 5.7, 3.3, 14), (9.5, 5.9, 3.4, 18), (11.0, 6.0, 3.45, 22), (11.15, 5.95, 3.42, 22), (11.2, 5.6, 3.2, 20), (11.22, 0.02, 0.02, 9)]  # fmt: skip
    k.add("plyta_bryla", m.loft(rows, 420, 170, streaks), stem, turn)
    rows = [
        (10.3, 6.0, 3.46, 22),
        (11.15, 6.04, 3.49, 22),
        (11.26, 5.98, 3.45, 22),
        (11.3, 5.3, 3.0, 20),
        (11.34, 0.02, 0.02, 9),
    ]
    k.add(
        "plyta_wierzch",
        m.loft(rows, 300, 60, lambda s, t: 0.004 * np.sin(83 * t)),
        top,
        turn,
    )
    rng = np.random.default_rng(3)
    places = []
    for x, y, high, count in ((-3.6, 2.2, 3.2, 9), (3.6, 1.4, 4.0, 12)):
        for i in range(count):
            q = 0.25 + 0.75 * rng.random() if i else 1.0
            places.append(
                (
                    x + rng.normal(0, 0.42),
                    y + rng.normal(0, 0.3),
                    11.2,
                    high * q,
                    0.35 + 0.32 * high * q,
                )
            )
    for x in np.linspace(-5.4, 5.6, 34):
        high = 0.4 + 1.7 * rng.random() ** 3
        places.append(
            (
                x + rng.normal(0, 0.1),
                3.0 + rng.normal(0, 0.15),
                11.2,
                high,
                0.12 + 0.2 * high,
            )
        )
    k.add("plyta_iglice", m.spires(places, 5, 14), needle, turn)
    n = 520
    a = rng.uniform(-1, 1, n)
    side = rng.integers(0, 4, n)
    x = np.where(side < 2, 5.9 * a, np.where(side == 2, 5.9, -5.9))
    y = np.where(side == 0, -3.4, np.where(side == 1, 3.4, 3.4 * a))
    k.add(
        "plyta_krople",
        m.drips(np.stack([x, y, np.full(n, 9.6)], -1), 0.3, 3.6, 0.045, 6, 0.02),
        stem,
        turn,
    )
    veins = []
    for a in np.concatenate(
        [rng.uniform(np.pi * 0.85, np.pi * 1.45, 26), rng.uniform(0, f.TAU, 14)]
    ):
        q, b = rng.uniform(6, 8.6), a + rng.normal(0, 0.1)
        veins.append(
            f.tube(
                [
                    (4.1 * np.cos(a), 3.3 * np.sin(a), 0.75, 0.03),
                    (5.3 * np.cos(a), 4.5 * np.sin(a), 0.28, 0.08),
                    (q * np.cos(b), 0.9 * q * np.sin(b), 0.05, 0.015),
                ],
                30,
                8,
                relief=f.folds(3, 0.35, int(q * 99)),
            )
        )
    k.add("plyta_korzenie", f.gather(veins), pale, turn)
    return root
