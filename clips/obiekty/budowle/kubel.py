# ABOUTME: Huge dark blue vessel that hangs in the air: a round hull with an orange rim, a tower in it and two arms.
# ABOUTME: Drops hang from the hull (kubel_krople); each arm (kubel_ramie_l, _p) carries a cone; kubel_kula is the front ball.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 66fe0dac84dfe754_6.jpg: zwężający się ku dołowi kadłub, pomarańczowy brzeg, prostokątna wieża z łukiem i ciemnym wejściem, żebra i kula z przodu, ramiona ze stożkami, długie krople"
SIZE = (14.90, 9.61, 17.27)  # metres: x, y, z
VIEW = 14
PARTS = ("kubel_wieza", "kubel_kula", "kubel_ramie_l", "kubel_ramie_p", "kubel_krople")
LOW, RIM = 3.4, 12.6  # height of the tip and of the rim


def radius(w):
    """Radius of the hull at the height w."""
    return np.interp(
        w, (LOW, LOW + 0.5, 5.2, 8.0, 11.0, RIM), (0.15, 1.6, 2.75, 3.75, 4.35, 4.5)
    )


def on_hull(a, w, out=0.0):
    """Place on the skin; a: angle from the front, to the right."""
    r = radius(w) + out
    return np.stack(np.broadcast_arrays(r * np.sin(a), -r * np.cos(a), w), -1)


def figure():
    root = k.empty("kubel")
    rng = np.random.default_rng(11)
    hull = m.rust(
        "kubel_kadlub", ("#0C171C", "#1C3038", "#3A5560"), "#16222A", 0.3, 0.45
    )
    pale = m.rust(
        "kubel_blacha", ("#1E343C", "#35505A", "#5C7C84"), "#6A4028", 0.16, 0.5
    )
    rim = m.rust("kubel_brzeg", ("#4A3226", "#A0643A", "#D89A5C"), "#26343A", 0.4, 0.8)
    worn = m.rust(
        "kubel_brzeg_stary", ("#26343A", "#4A4E4A", "#7A6A58"), "#94582E", 0.36, 0.9
    )
    black = k.paint("kubel_czern", ["#040608", "#0A1014", "#141C22"], rough=0.8)
    gleam = k.paint(
        "kubel_szklo", ["#0A1A20", "#143038", "#2C6470"], rough=0.25, coat=0.6
    )

    def rough(w, t):
        ragged = (
            0.05 * np.sin(9 * t + 0.8 * np.sin(1.3 * w)) * np.clip((9 - w) / 4, 0, 1)
        )
        return 0.01 * np.sin(23 * t + 0.8 * np.sin(2.1 * w)) + ragged

    rows = [
        (w, radius(w), radius(w), 2)
        for w in (LOW, LOW + 0.5, 5.2, 6.6, 8.0, 9.5, 11.0, 12.0, RIM)
    ]
    rows += [(RIM + 0.02, 3.95, 3.95, 2), (12.2, 3.8, 3.8, 2), (10.9, 3.6, 3.6, 2), (10.7, 2.0, 2.0, 2), (10.7, 0.02, 0.02, 2)]  # fmt: skip
    k.add("kubel_skorupa", m.loft(rows, 160, 170, rough), hull, root)
    # rim: worn blocks of different length, and a wide bright plate in front
    blocks, a = [], 0.42
    while a < f.TAU - 0.42:
        b = min(a + rng.uniform(0.1, 0.32), f.TAU - 0.42)
        r = 4.24 + rng.uniform(-0.04, 0.06)
        path = [
            (r * np.sin(q), -r * np.cos(q), RIM + 0.03, 0.15)
            for q in np.linspace(a, b - 0.012, 4)
        ]
        blocks.append(
            f.tube(path, 8, 12, wide=2.5, relief=f.folds(3, 0.1, len(blocks)))
        )
        a = b
    k.add("kubel_wieniec", f.gather(blocks), worn, root)
    k.add(
        "kubel_prog",
        m.block(3.5, 0.75, 0.34, (0, -4.12, RIM - 0.1), 0.97, 0.08),
        worn,
        root,
    )

    k.add("kubel_krawedz", m.block(3.4, 0.08, 0.16, (0, -4.5, RIM + 0.02), 1.0, 0.03, 0.03), rim, root)  # fmt: skip

    # front: comb under the plate, ribs, the ball in its nest
    comb = [f.tube([(*on_hull(a, 12.35, 0.06), 0.045), (*on_hull(a, 11.65, 0.08), 0.045)], 5, 7) for a in np.linspace(-0.44, 0.44, 40)]  # fmt: skip
    for w in (
        *np.linspace(9.75, 11.35, 9),
        *np.linspace(7.6, 8.75, 8),
        *np.linspace(6.55, 6.95, 3),
    ):
        half = 0.24 if w < 7.2 else 0.27
        comb.append(
            f.tube(
                [(*on_hull(a, w, 0.1), 0.055) for a in np.linspace(-half, half, 7)],
                24,
                8,
            )
        )
    for s in (-1, 1):
        for a in (0.3, 0.34, 0.38, 0.47):
            comb.append(
                f.tube(
                    [(*on_hull(s * a, w, 0.07), 0.05) for w in (11.6, 10, 8.4, 6.6)],
                    40,
                    8,
                )
            )
    k.add("kubel_zebra", f.gather(comb), pale, root)
    ball = k.empty("kubel_kula", root, tuple(on_hull(0.0, 10.2, 0.12)))
    k.add(
        "kubel_kula_szklo", f.ball((0.62, 0.62, 0.6), steps=40, sides=40), gleam, ball
    )
    nest = [
        (0.78 * np.cos(q), 0.02, 0.76 * np.sin(q), 0.09)
        for q in np.linspace(-0.25, np.pi + 0.25, 24)
    ]
    k.add("kubel_kula_gniazdo", f.tube(nest, 60, 10, hint=(0, 1, 0)), pale, ball)

    # panels and pipes on the hull
    plates, pipes = [], []
    for i in range(46):
        a, w = rng.choice((-1, 1)) * rng.uniform(0.62, 2.7), rng.uniform(6.6, 11.6)
        wide, high = rng.uniform(0.4, 1.2), rng.uniform(0.3, 1.1)
        form = m.block(wide, 0.16, high, (0, 0, 0), 1.0, 0.04, 0.08, count=64)
        plates.append(f.turned(form, np.degrees(a), 2, tuple(on_hull(a, w, 0.02))))
        if i % 2:
            q = a + rng.uniform(-0.12, 0.12)
            pipes.append(f.tube([(*on_hull(q, w + 0.9, 0.05), 0.04), (*on_hull(q, w, 0.1), 0.04), (*on_hull(q + 0.12, w - 0.1, 0.1), 0.04), (*on_hull(q + 0.12, w - 1.4, 0.04), 0.035)], 30, 7))  # fmt: skip
    k.add("kubel_plyty", f.gather(plates), hull, root)
    k.add("kubel_rury", f.gather(pipes), pale, root)

    # tower in the vessel
    tower = k.empty("kubel_wieza", root, (0, 1.3, 10.7))
    k.add("kubel_mur", m.block(5.3, 1.5, 6.1, (0, 0, 0), 1.0, 0.1, 0.28), pale, tower)
    frame = [
        m.block(0.62, 1.9, 6.2, (s * 2.45, -0.1, 0), 0.96, 0.08, 0.12) for s in (-1, 1)
    ]
    frame += [
        m.block(4.4, 0.3, 0.12, (0, -0.72, w), 1.0, 0.03, 0.03, count=64)
        for w in (3.9, 4.6, 5.3)
    ]
    k.add("kubel_filary", f.gather(frame), hull, tower)
    arch = [(-1.3, -0.85, 0.2, 0.13), (-1.3, -0.85, 3.0, 0.13), (-1.05, -0.85, 3.45, 0.13), (0, -0.85, 3.55, 0.13), (1.05, -0.85, 3.45, 0.13), (1.3, -0.85, 3.0, 0.13), (1.3, -0.85, 0.2, 0.13)]  # fmt: skip
    k.add("kubel_luk", f.tube(arch, 90, 12, hint=(0, 1, 0)), pale, tower)
    k.add(
        "kubel_wejscie",
        m.block(1.75, 0.3, 1.9, (0, -0.62, 0.35), 1.0, 0.04, 0.06),
        black,
        tower,
    )
    spots = [m.block(0.3, 0.2, 0.16, q, 1.0, 0.03, 0.03, count=64) for q in ((-1.5, -0.9, 3.0), (0.8, -0.85, 3.75), (1.35, -0.95, 2.95))]  # fmt: skip
    k.add("kubel_znaki", f.gather(spots), rim, tower)
    top = np.stack(
        [rng.uniform(-2.6, 2.6, 240), rng.uniform(-0.6, 0.6, 240), np.full(240, 6.0)],
        -1,
    )
    grass = m.drips(top * (1, 1, -1), 0.15, 0.9, 0.03, 9, 0.12)
    grass.verts[:, 2] *= -1
    grass.faces = f.flipped(grass.faces)
    k.add("kubel_szczecina", grass, pale, tower)

    # arms with cones
    for side, s in (("l", -1), ("p", 1)):
        arm = k.empty(f"kubel_ramie_{side}", root, (s * 4.35, -0.6, 11.55))
        beam = [(-s * 0.35, 0, 0, 0.42), (s * 0.9, -0.05, 0.12, 0.2), (s * 1.9, -0.1, 0.12, 0.26), (s * 2.7, -0.1, 0.05, 0.16), (s * 2.95, -0.1, -0.35, 0.09)]  # fmt: skip
        k.add(
            f"kubel_belka_{side}",
            f.tube(beam, 60, 16, relief=f.folds(3, 0.25, 5)),
            pale,
            arm,
        )
        cone = [(0, 0.38), (0.3, 0.44), (0.7, 0.36), (1.02, 0.2), (1.15, 0.03)]
        k.add(f"kubel_szyszka_{side}", f.upright(f.lathe(cone, 50, 28, relief=lambda q, t: 0.1 * np.sin(4 * t + 9 * q) + 0.08 * np.sin(7 * t - 14 * q)), (s * 1.9, -0.1, 0.2)), hull, arm)  # fmt: skip
        n = 14
        roots = np.stack(
            [s * rng.uniform(1.4, 2.4, n), rng.uniform(-0.25, 0.05, n), np.zeros(n)], -1
        )
        tail = np.array([[s * 2.95, -0.1, -0.35], [s * 1.9, -0.1, 0.0]])
        k.add(f"kubel_nici_{side}", f.gather([m.drips(roots, 1.2, 6.5, 0.05, 20 + s, 0.012), m.drips(tail, 7.4, 8.4, 0.05, 30, 0.004)]), hull, arm)  # fmt: skip
    a = rng.uniform(0, f.TAU, 150)
    w = LOW + 0.15 + 3.0 * rng.random(150) ** 1.6
    drops = [m.drips(on_hull(a, w, -0.08), 0.3, 1.3, 0.08, 6, 0.02)]
    a = rng.uniform(0, f.TAU, 16)
    drops.append(
        m.drips(
            on_hull(a, np.linspace(LOW + 0.2, 6.0, 16), -0.05),
            3.3,
            4.6,
            0.045,
            8,
            0.008,
        )
    )
    a, w = rng.uniform(0, f.TAU, 60), rng.uniform(7, 12.2, 60)
    drops.append(m.drips(on_hull(a, w, 0.04), 1.0, 5.0, 0.035, 7, 0.006))
    drops = f.gather(drops)
    drops.verts[:, 2] = np.maximum(drops.verts[:, 2], 0.0)
    k.add("kubel_krople", drops, hull, root)
    return root
