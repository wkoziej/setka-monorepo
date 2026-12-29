# ABOUTME: Three flat lutes that hang in the air: beaded edges, studs, strings and silver scrolls.
# ABOUTME: Each lutnie_<n> hangs from the top of its neck and swings there.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kit as k

PATTERN = "itoito 57247846b34126d5_6.jpg: trzy wiszące gitary z ząbkowanym brzegiem, wycięcie w boku, srebrne zawijasy pod mostkiem"
SIZE = (7.08, 2.96, 7.85)  # metres: x, y, z
PARTS = ("lutnie_0", "lutnie_1", "lutnie_2")
BODY = (  # half pear with a horn and a bite in the right side, in metres
    (0.15, 3.35), (0.5, 2.98), (0.88, 2.6), (1.2, 2.15), (1.2, 1.85), (0.78, 1.8), (0.62, 1.45), (0.8, 1.05),
    (1.12, 0.62), (1.22, 0.05), (0.98, -0.5), (0.35, -0.78), (-0.38, -0.62), (-0.9, -0.1), (-1.04, 0.6), (-0.8, 1.25),
    (-0.68, 1.7), (-0.85, 2.15), (-1.02, 2.5), (-0.75, 2.8), (-0.35, 3.05), (-0.15, 3.4),
)  # fmt: skip
PLACES = (
    (-3.0, 1.1, 1.95, 0.8, 2.3, True),
    (-0.95, -0.4, 1.35, 1.05, 2.8, False),
    (1.75, -0.7, 0.9, 1.1, 2.9, False),
)


def lute(name, parent, neck, head, looks, seed):
    """One lute. Its lowest point is near z = -0.8, its neck ends at 3.3 + neck."""
    hide, dark, bead, silver, string = looks
    line = d.outline(BODY, 220)
    p = np.arange(220)
    jag = line * (1 + 0.012 * np.sign(np.sin(p * f.TAU / 6)))[:, None]
    k.add(
        f"{name}_wierzch",
        d.board(line * 0.97, -0.16, 0.1, 0.05, (0, 1.2), 0.08),
        hide,
        parent,
    )
    k.add(
        f"{name}_spod",
        d.board(jag * 1.03 + (0.06, 0), -0.02, 0.28, 0.05, (0, 1.2)),
        dark,
        parent,
    )
    k.add(f"{name}_perly", d.beads(line * 0.955, -0.17, 0.035, 0.085), bead, parent)
    top = 3.3 + neck
    k.add(
        f"{name}_gryf",
        f.tube(
            [(0, -0.12, 0.9, 0.17), (0, -0.14, 2.6, 0.16), (0, -0.1, top, 0.11)],
            50,
            16,
            wide=0.7,
            hint=(1, 0, 0),
        ),
        dark,
        parent,
    )
    knots = []
    for t in np.arange(1.2, top, 0.15):
        w = 0.17 - 0.05 * (t - 1.2) / top
        knots += [f.ball(0.032, (s * w, -0.15, t), 6, 8) for s in (-1, 1)]
        knots.append(f.tube([(-w, -0.25, t, 0.014), (w, -0.25, t, 0.014)], 3, 6))
    k.add(f"{name}_progi", f.gather(knots), bead, parent)
    k.add(
        f"{name}_struny",
        d.strings(
            ((-0.3, -0.33, 0.45), (0.3, -0.33, 0.45)),
            ((-0.1, -0.27, top), (0.1, -0.27, top)),
            7,
            0.011,
        ),
        string,
        parent,
    )
    metal = [f.box((0.82, 0.08, 0.07), (0, -0.28, 0.72 - 0.1 * i)) for i in range(3)]
    metal += [
        f.box((0.05, 0.07, 0.32), (a, -0.26, 0.62)) for a in np.linspace(-0.38, 0.38, 6)
    ]
    k.add(
        f"{name}_podstrunnica",
        f.box((0.24, 0.16, top - 0.9), (0, -0.17, 0.5 * (top + 0.9))),
        dark,
        parent,
    )
    k.add(f"{name}_mostek", f.gather(metal), dark, parent)
    rng = np.random.default_rng(seed)
    scrolls = []
    for _ in range(26):
        a, b = rng.normal(0, 0.2), rng.uniform(-0.12, 0.42)
        form = f.turned(
            d.coil(rng.uniform(0.06, 0.12), 0.016, 1.5), rng.uniform(0, 360), 1
        )
        scrolls.append(
            f.turned(form, rng.uniform(-35, 35), 2, (a, -0.25 - 0.04 * rng.random(), b))
        )
    studs = []
    for _ in range(400):
        a, b = rng.uniform((-0.95, -0.2), (1.1, 2.8))
        near = np.linalg.norm(line - (a, b), axis=1).min()
        way = np.unwrap(
            np.append(t := np.arctan2(line[:, 1] - b, line[:, 0] - a), t[0])
        )
        if abs(way[-1] - way[0]) > 3 and near > 0.13 and abs(a) > 0.36 and all(np.hypot(a - q[0], b - q[1]) > 0.3 for q in studs):  # fmt: skip
            studs.append((a, b))
    bosses = [f.Shape((q := d.dial(rng.uniform(0.05, 0.1), i)).verts + (a, -0.21, b), q.faces, q.s, q.c) for i, (a, b) in enumerate(studs)]  # fmt: skip
    k.add(f"{name}_okucia", f.gather(scrolls + bosses), silver, parent)
    if seed == 1:  # the ear with a hole, at the right side of the middle lute
        ear = f.tube(
            f.ring(0.46, 0.5, 0.24, n=49),
            90,
            16,
            closed=True,
            hint=(0, 1, 0),
            relief=lambda s, t: 0.04 * np.sign(np.sin(30 * s)),
        )
        ear.verts[:] = ear.verts * (1, 0.4, 1) + (1.4, 0.1, 1.42)
        k.add(f"{name}_ucho", ear, dark, parent)
    if head:
        hook = [
            (0, -0.1, top - 0.05, 0.12),
            (0.02, -0.1, top + 0.4, 0.12),
            (0.2, -0.1, top + 0.72, 0.12),
            (0.45, -0.1, top + 0.75, 0.07),
        ]
        k.add(f"{name}_glowka", f.tube(hook, 40, 14), hide, parent)
        pegs = [
            f.tube(
                [
                    (0.12, -0.1, top + 0.1 + 0.1 * i, 0.03),
                    (0.5, -0.14, top + 0.06 + 0.12 * i, 0.03),
                ],
                5,
                8,
            )
            for i in range(5)
        ]
        k.add(f"{name}_kolki", f.gather(pegs), silver, parent)


def figure():
    root = k.empty("lutnie")
    hide = k.paint("lutnie_skora", ["#4A3212", "#8A6A28", "#B8984C"], scale=1.2, wrinkles=0.5, patches=("#4A1A0C", 0.35), rough=0.45, coat=0.2)  # fmt: skip
    dark = k.paint(
        "lutnie_ciemne",
        ["#1C0C06", "#4A2010", "#74401C"],
        scale=2,
        wrinkles=0.8,
        rough=0.5,
    )
    bead = k.paint(
        "lutnie_perla", ["#7A5420", "#C49A48", "#E8CC84"], rough=0.35, coat=0.3
    )
    silver = k.paint(
        "lutnie_srebro", ["#4C4C50", "#A0A09C", "#E4E0D4"], rough=0.3, metal=0.5
    )
    string = k.paint("lutnie_struna", ["#8C7C60", "#DCD0B0"], rough=0.3, metal=0.4)
    for i, (x, y, w, size, neck, head) in enumerate(PLACES):
        top = 3.3 + neck
        part = k.empty(
            f"lutnie_{i}",
            root,
            (x, y, w + size * top),
            (0, (-3, 2, -2)[i], (24, -12, 14)[i]),
            size,
        )
        inner = k.empty(f"lutnie_{i}_korpus", part, (0, 0, -top))
        lute(f"lutnie_{i}", inner, neck, head, (hide, dark, bead, silver, string), i)
    return root
