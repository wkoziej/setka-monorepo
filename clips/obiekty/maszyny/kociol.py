# ABOUTME: Rusty boiler with a domed roof on small wheels: ribbed window, pipes, valves and three chimneys.
# ABOUTME: Drives to the viewer; the wheels kociol_kolo_<n> turn round their x axes, kociol_korba is the front crank.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import mechanika as m
import zielnik

PATTERN = "itoito 3df9b1aaabb2d7ed_6.jpg: rdzawy kocioł z kopułą, okno z poziomymi listwami, okap, sprężynowe kominki, gruby wąż, koła i szprychowe pokrętło"
SIZE = (5.42, 5.03, 6.68)  # metres: x, y, z
PARTS = ("kociol_korpus", "kociol_kolo_0", "kociol_kolo_1", "kociol_kolo_2", "kociol_kolo_3", "kociol_korba", "kociol_pokretlo", "kociol_komin")  # fmt: skip


def shell(rows, count=120, power=3.6):
    """Tower with a round-square floor plan from rows of (height, half width)."""
    t = np.arange(count) * f.TAU / count
    plan = (np.abs(np.cos(t)) ** power + np.abs(np.sin(t)) ** power) ** (-1 / power)
    rows = f.curve(rows, 90)
    r = np.maximum(rows[:, 1:], 1e-3) * plan
    v = np.stack([r * np.cos(t), r * np.sin(t), rows[:, :1] + 0 * r], -1).reshape(-1, 3)
    return f.Shape(v, f.skin(90, count), np.repeat(rows[:, 0], count), np.zeros(len(v)))


def figure():
    root = k.empty("kociol")
    rust = m.rust(
        "kociol_rdza", ("#3E1E0E", "#7C4420", "#A8683A"), "#4A3A20", 0.35, 1.0
    )
    olive = m.rust(
        "kociol_mosiadz", ("#2E2410", "#62501F", "#9A8044"), "#5A2C12", 0.3, 1.2
    )
    dark = m.rust(
        "kociol_ciemny", ("#120E0A", "#2C2418", "#4E4430"), "#4A2410", 0.3, 1.5
    )
    body = k.empty("kociol_korpus", root, (0, 0, 0), (0, 0, -26))
    rows = [(0.75, 0.02), (0.76, 1.75), (0.85, 1.85), (2.2, 1.92), (2.24, 1.86), (2.3, 1.76), (3.6, 1.74), (4.3, 1.68), (4.9, 1.4), (5.35, 0.85), (5.5, 0.3), (5.52, 0.02)]  # fmt: skip
    k.add("kociol_plaszcz", shell(rows), rust, body)
    k.add(
        "kociol_podwozie",
        m.block(2.9, 2.9, 0.5, (0, 0, 0.35), 1.0, 0.06, 0.06),
        dark,
        body,
    )
    # the window with slats and the hood above it
    slats = [
        m.block(2.35, 0.3, 0.36, (0, -1.72, 2.45 + 0.37 * i), 1.0, 0.05, 0.05)
        for i in range(5)
    ]
    k.add("kociol_okno", f.gather(slats), olive, body)
    teeth = [
        f.box((0.05, 0.08, 0.07), (x, -1.9, w))
        for w in (2.8, 3.17, 3.54)
        for x in np.linspace(-1.1, 1.1, 34)
    ]
    k.add("kociol_zabki", f.gather(teeth), dark, body)
    arch = [
        (-1.35, 2.35),
        (-1.35, 3.6),
        (-1.15, 4.12),
        (-0.6, 4.4),
        (0, 4.46),
        (0.6, 4.4),
        (1.15, 4.12),
        (1.35, 3.6),
        (1.35, 2.35),
    ]
    k.add(
        "kociol_rama",
        f.tube([(x, -1.78, w, 0.08) for x, w in arch], 90, 14),
        olive,
        body,
    )
    hood = zielnik.sheet(
        lambda u, v: (
            3.0 * u - 1.5,
            -1.25 - 0.95 * v * (1 - 0.35 * (2 * u - 1) ** 2),
            4.62 - 0.42 * v**1.6 - 0.55 * (2 * u - 1) ** 2,
        ),
        40,
        16,
    )
    k.add("kociol_okap", hood, rust, body)
    k.add(
        "kociol_okap_brzeg",
        f.tube(
            [
                (
                    3.0 * u - 1.5,
                    -1.25 - 0.95 * (1 - 0.35 * (2 * u - 1) ** 2),
                    4.2 - 0.55 * (2 * u - 1) ** 2,
                    0.045,
                )
                for u in np.linspace(0, 1, 15)
            ],
            60,
            10,
        ),
        olive,
        body,
    )
    rng = np.random.default_rng(3)
    dots = [(x, -1.92, w) for x, w in rng.uniform((-1.5, 0.9), (1.5, 2.15), (46, 2))]
    k.add("kociol_nity", m.bolts(dots, 0.05), olive, body)
    # the right side: a door with two dials
    door = m.block(1.9, 0.12, 1.9, (0, 0, 0), 0.95, 0.05, 0.25)
    k.add("kociol_drzwi", f.turned(door, 90, 2, (1.74, 0, 2.45)), rust, body)
    dials = [
        f.turned(m.disc(r, 0.25, 3), 90, 2, (1.86, y, w))
        for y, w, r in ((0.35, 3.75, 0.42), (-0.4, 3.05, 0.42))
    ]
    k.add("kociol_tarcze", f.gather(dials), olive, body)
    # barrels at the foot
    bar = [
        f.turned(m.disc(0.46, 1.0, 3), 90, 2, (2.1, -0.1, 1.55)),
        f.turned(m.disc(0.42, 0.9, 3), 0, 2, (-1.15, -1.95, 1.35)),
    ]
    k.add("kociol_beczki", f.gather(bar), olive, body)
    knob = k.empty("kociol_pokretlo", body, (1.55, -1.95, 1.2))
    spokes = [
        f.tube(f.ring(0.46, 0.46, 0.075, n=33), 60, 12, closed=True, hint=(0, 1, 0)),
        m.disc(0.17, 0.25, 2),
    ]
    spokes += [
        f.tube([(0, 0, 0, 0.045), (0.44 * np.cos(a), 0, 0.44 * np.sin(a), 0.045)], 5, 8)
        for a in np.arange(6) * f.TAU / 6
    ]
    k.add("kociol_szprychy", f.gather(spokes), olive, knob)
    k.add(
        "kociol_pokretlo_piasta", m.moved(m.disc(0.4, 0.3, 2), (0, 0.22, 0)), dark, knob
    )
    crank = k.empty("kociol_korba", body, (-0.35, -2.1, 1.45))
    arms = [m.ribbed([(-1.3, 0, -0.05, 0.2), (0.1, 0, 0, 0.17)], 5, 0.1), m.moved(m.disc(0.26, 0.45, 2), (0, 0, 0)), f.turned(m.disc(0.42, 0.35, 2), 90, 2, (-1.45, 0, 0)),
            f.tube([(0, 0, 0, 0.13), (-0.05, -0.05, 0.4, 0.11), (-0.02, -0.02, 0.65, 0.16)], 20, 14), m.moved(m.disc(0.2, 0.25, 2), (0, -0.05, 0.7))]  # fmt: skip
    k.add("kociol_korba_rury", f.gather(arms), olive, crank)
    # the roof: chimneys, a valve and the hose
    top = k.empty("kociol_komin", body, (0.1, 0, 5.45))
    valve = [
        (-0.1, 0.62),
        (0.05, 0.6),
        (0.1, 0.3),
        (0.25, 0.28),
        (0.3, 0.3),
        (0.75, 0.3),
        (0.8, 0.46),
        (0.88, 0.44),
        (0.95, 0.1),
        (1.2, 0.05),
        (1.22, 0.02),
    ]
    k.add("kociol_zawor", f.upright(f.lathe(valve, 70, 40)), dark, top)
    for i, (x, y, w) in enumerate(((-1.25, -0.4, 4.75), (1.2, -0.2, 4.8))):
        stack = [f.tube([(x, y, w - 0.2, 0.15), (x, y, w + 0.75, 0.13)], 10, 16), m.ribbed([(x, y, w + 0.7, 0.16), (x, y, w + 1.35, 0.16)], 11, 0.2), f.tube([(x, y, w + 1.3, 0.05), (x, y, w + 1.6, 0.04)], 5, 8), f.ball((0.17, 0.17, 0.04), (x, y, w + 1.5))]  # fmt: skip
        k.add(f"kociol_kominek_{i}", f.gather(stack), dark, body)
    hose = [
        (0.3, 0.3, 5.4, 0.22),
        (1.1, 0.35, 5.25, 0.23),
        (1.75, 0.4, 4.5, 0.23),
        (2.0, 0.4, 3.5, 0.22),
        (2.0, 0.4, 2.9, 0.26),
    ]
    k.add("kociol_waz", m.ribbed(hose, 3.5, 0.06, 28), olive, body)
    rails = [
        f.tube(
            [
                (-1.5, y, 4.4, 0.05),
                (-1.0, y, 5.1, 0.05),
                (0, y, 5.55, 0.05),
                (1.0, y, 5.1, 0.05),
                (1.6, y, 4.3, 0.05),
            ],
            50,
            10,
        )
        for y in (-0.7, 0.6)
    ]
    rails.append(
        f.tube(
            [
                (-1.65, -1.6, 2.3, 0.045),
                (-1.95, -1.6, 2.6, 0.045),
                (-1.95, -1.6, 3.8, 0.045),
                (-1.6, -1.5, 4.2, 0.045),
            ],
            40,
            10,
        )
    )
    k.add("kociol_porecze", f.gather(rails), dark, body)
    for i, (x, y) in enumerate(((-1.3, -1.3), (1.3, -1.3), (-1.3, 1.3), (1.3, 1.3))):
        wheel = k.empty(f"kociol_kolo_{i}", body, (x, y, 0.46))
        k.add(
            f"kociol_kolo_{i}_tarcza",
            f.turned(m.disc(0.45, 0.75, 3), 90, 2),
            olive if i % 2 else dark,
            wheel,
        )
    return root
