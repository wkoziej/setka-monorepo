# ABOUTME: Rusty six-wheel field car: wide low bonnet, red bumper bar with big balls, turret of pipes, cage on a neck, cabin.
# ABOUTME: lazik_kolo_0-5 turn round y (0-2 at the viewer, from the front), lazik_wieza and lazik_klatka turn round z, lazik_zderzak shakes.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kamien
import kit as k
import kola
import mechanika as m
import zielnik as z

PATTERN = "itoito 8606b58be6c2d57d_0.jpg: rdzawy pojazd terenowy, maska z dwiema kratkami, czerwony drążek z kulami, wieżyczka z rur, klatka na szyi, kabina z trzema oknami, wielkie opony pod łukami"
SIZE = (13.21, 7.74, 8.27)  # metres: x, y, z
PARTS = ("lazik_wieza", "lazik_klatka", "lazik_zderzak", *(f"lazik_kolo_{i}" for i in range(6)))  # fmt: skip
WHEELS = ((3.1, 1.85), (-0.75, 1.55), (-3.95, 1.55))  # x and radius
SIDE = 2.75  # y of the wheels


def slab(line, half, edge=0.08, count=160):
    """Body with a side outline of (x, z) points and the width from -half to half."""
    return d.board(d.outline(line, count, soft=False), -half, half, edge)


def square(s, t):
    """Relief that makes the round section of a tube almost a rectangle."""
    return (np.abs(np.cos(t)) ** 7 + np.abs(np.sin(t)) ** 7) ** (-1 / 7) - 1


def along_x(form, loc):
    """A disc or a barrel round y turns to look along x."""
    return f.turned(form, 90, 2, loc)


def knob(r, deep):
    """Small round boss that looks along y, with few faces."""
    h = deep / 2
    side = [
        (-1.3 * h, 0.01),
        (-1.3 * h, 0.4 * r),
        (-h, 0.55 * r),
        (-h, 0.9 * r),
        (-0.7 * h, r),
        (h, r),
        (h, 0.01),
    ]
    return f.turned(f.lathe(side, 22, 20), 90, 2)


def scraps(rng, count, place, size=0.2):
    """Small blocks, knobs and pipes. place(a, b) gives a point for two random numbers."""
    out = []
    for i in range(count):
        q = np.asarray(place(rng.random(), rng.random()), float)
        a, b, c = size * rng.uniform(0.5, 1.6, 3)
        if i % 3 == 0:
            out.append(m.block(2 * a, 1.6 * b, 1.4 * c, q, 1.0, 0.03, 0.04, count=64))
        elif i % 3 == 1:
            out.append(m.moved(knob(1.1 * a, 0.8 * b), q))
        else:
            end = q + size * rng.normal(0, 2.2, 3) * (1, 0.3, 0.5)
            out.append(f.tube([(*q, 0.3 * size), (*(q / 2 + end / 2 + (0, -0.5 * size, 0.4 * size)), 0.3 * size), (*end, 0.25 * size)], 12, 7))  # fmt: skip
    return f.gather(out)


def figure():
    root = k.empty("lazik")
    rng = np.random.default_rng(19)
    rust = m.rust("lazik_rdza", ("#40200F", "#86481C", "#B8803A"), "#4A2A1C", 0.42, 0.9)
    red = m.rust(
        "lazik_czerwien", ("#3E1210", "#7C2C20", "#A04C38"), "#3A2420", 0.25, 1.1
    )
    brown = m.rust(
        "lazik_braz", ("#241610", "#54341E", "#866038"), "#8A4A1E", 0.35, 1.2
    )
    pale = k.paint("lazik_dach", ["#8A7870", "#C4B4AC", "#E8DCD8"], scale=0.9, wrinkles=0.9, rough=0.9, patches=("#8A5630", 0.3))  # fmt: skip
    dark = k.paint("lazik_mrok", ["#060505", "#0E0B0A", "#1C1612"], rough=0.9)
    tread = k.paint(
        "lazik_opona",
        ["#20180F", "#54402A", "#8A6C40"],
        scale=1.0,
        wrinkles=0.9,
        rough=0.95,
    )
    steel = m.rust("lazik_stal", ("#34302C", "#6C645C", "#A89C90"), "#6A3A20", 0.3, 1.4)
    faded = m.rust(
        "lazik_maska", ("#7C6048", "#A88A6C", "#C8B096"), "#7A3E1C", 0.4, 1.2
    )
    dust = k.paint(
        "lazik_kurz",
        ["#3A2A1A", "#6A5030", "#967444"],
        scale=1.0,
        wrinkles=0.8,
        rough=0.95,
    )
    blue = k.paint(
        "lazik_opaska", ["#3C5478", "#6C88B4", "#A4B4CC"], scale=1.2, rough=0.8
    )

    # chassis, bonnet and flanks
    k.add(
        "lazik_podwozie", m.block(9.4, 3.4, 1.5, (-0.4, 0, 1.35), 1.0, 0.1), dark, root
    )
    bonnet = [
        (1.0, 2.5),
        (4.4, 2.2),
        (5.3, 2.35),
        (5.62, 3.0),
        (5.6, 3.72),
        (5.3, 3.86),
        (3.0, 4.2),
        (1.0, 4.3),
    ]
    body = [slab(bonnet, 2.95, 0.12)]
    body.append(
        slab(
            [(-5.3, 2.7), (1.4, 2.7), (1.4, 4.3), (-5.1, 4.3), (-5.5, 3.9)], 2.35, 0.12
        )
    )
    body.append(
        slab(
            [(-6.2, 2.5), (-5.0, 2.5), (-5.0, 4.9), (-5.7, 4.9), (-6.2, 4.4)], 2.5, 0.1
        )
    )
    form = f.gather(body)
    lumps = kamien.rough(1.3, 0.035, 2)
    form.verts[:, 2] += lumps(form.verts)
    k.add("lazik_kadlub", form, rust, root)
    k.add("lazik_wieko", slab([(1.4, 4.3), (3.0, 4.2), (5.36, 3.86), (5.36, 3.95), (3.0, 4.32), (1.4, 4.42)], 2.75, 0.03, 90), faded, root)  # fmt: skip

    # fenders: one band along both sides that arches over the wheels
    bands, panels = [], []
    for s in (-1, 1):
        y = s * 2.95
        arch = lambda x, r, a, b: [(x + (r + 0.42) * np.cos(q), r + (r + 0.42) * np.sin(q)) for q in np.radians(np.linspace(a, b, 9))]  # fmt: skip
        (x0, r0), (x1, r1), (x2, r2) = WHEELS
        front = [(5.1, 2.5), *arch(x0, r0, 14, 164), (0.75, 2.2)]
        rear = [
            (0.72, 2.4),
            *arch(x1, r1, 28, 142),
            *arch(x2, r2, 38, 160),
            (-5.75, 1.9),
        ]
        for line in (front, rear):
            bands.append(f.tube([(x, y, w, 0.13) for x, w in line], 150, 28, wide=4.8, relief=square, hint=(-1, 0, 0.3)))  # fmt: skip
        # sloping flank from the cabin to the fender, full of scrap
        flank = [(-5.2, 0), (1.2, 0), (1.2, 1.25), (-5.2, 1.25)]
        form = d.board(d.outline(flank, 90, soft=False), -0.09, 0.09, 0.04)
        # the upper edge leans to the cabin
        form = f.turned(form, -38 if s < 0 else 38, 0, (0, s * 3.1, 3.72))
        panels.append(form)
        panels.append(
            scraps(
                rng,
                34,
                lambda a, b, s=s: (
                    -5.0 + 6.0 * a,
                    s * (3.05 - 0.75 * b),
                    3.85 + 0.95 * b,
                ),
                0.17,
            )
        )
    k.add("lazik_blotniki", f.gather(bands), rust, root)
    # heavy vertical wall over the wheels, with a lower edge that follows them
    for s in (-1, 1):

        def wall(u, v, s=s):
            x = -5.8 + 6.5 * u
            low = 2.3 + 0 * x
            for q, r in WHEELS[1:]:
                far = np.clip(1 - ((x - q) / (r + 0.35)) ** 2, 0, None)
                low = np.maximum(low, r + (r + 0.35) * np.sqrt(far))
            t = np.minimum(v / 0.8, 1)
            bend = np.clip((v - 0.8) / 0.2, 0, 1)
            return x, s * (3.55 - 0.6 * bend), low + (3.78 - low) * t + 0.06 * bend

        panels.append(z.sheet(wall, 160, 24))
    k.add("lazik_burty", f.gather(panels), rust, root)
    straps = [f.tube([(x, s * 3.52, 3.72, 0.05), (x + 0.05, s * 3.2, 3.8, 0.05), (x + 0.1, s * 2.4, 4.8, 0.05)], 20, 6, wide=2.5) for s in (-1, 1) for x in (0.4, 0.75, -2.4)]  # fmt: skip
    k.add("lazik_pasy", f.gather(straps), steel, root)

    # front: two grilles, round lamps without light, a knot in the middle
    mouth = [
        m.block(2.0, 0.3, 0.56, (0, 0, 0), 1.0, 0.03, 0.05, count=64) for _ in range(2)
    ]
    k.add(
        "lazik_plyta_czolowa",
        slab([(5.25, 1.45), (5.6, 1.45), (5.6, 3.0), (5.25, 3.0)], 2.85, 0.05),
        rust,
        root,
    )
    k.add("lazik_wloty", f.gather([along_x(q, (5.55, s * 1.22, 3.12)) for q, s in zip(mouth, (-1, 1), strict=True)]), dark, root)  # fmt: skip
    bars = [
        along_x(m.grille(2.0, 0.6, 0, 0, 0.035, 5), (5.74, s * 1.22, 3.4))
        for s in (-1, 1)
    ]
    k.add("lazik_kratki", f.gather(bars), pale, root)
    eyes = [along_x(m.disc(0.46, 0.4, 2), (5.55, s * 2.52, 3.35)) for s in (-1, 1)]
    eyes += [
        along_x(m.disc(0.36, 0.5, 2), (5.6, 0, 3.35)),
        along_x(m.disc(0.3, 0.4, 2), (5.55, -2.55, 2.6)),
    ]
    k.add("lazik_lampy", f.gather(eyes), brown, root)
    k.add("lazik_guziki", f.gather([f.turned(m.disc(0.24, 0.16, 1), 90, 0, q) for q in ((4.2, -1.9, 4.16), (4.6, 1.5, 4.08), (3.5, -2.3, 4.26))]), steel, root)  # fmt: skip

    bumper = k.empty("lazik_zderzak", root, (5.9, 0, 2.35))
    rod = [
        f.tube(
            [(0, -2.6, 0, 0.3), (0, 2.6, 0, 0.3)], 50, 24, relief=f.folds(2, 0.07, 3)
        )
    ]
    for y, r in ((-2.95, 0.88), (2.95, 0.7)):
        rod.append(f.ball((r, 1.02 * r, r), (0.05, y, -0.05), 44, 44))
        rod.append(f.tube([(0, 0.62 * y, 0, 0.4), (0, 0.76 * y, 0, 0.42)], 12, 24))
    rod += [m.moved(m.disc(0.42, 0.5, 2), (0, y, 0)) for y in (-0.45, 0.0, 0.45)]
    k.add("lazik_drag", f.gather(rod), red, bumper)
    caps = [
        along_x(m.disc(0.5 * r, 0.24, 2), (0.05 + 0.92 * r, y, -0.05))
        for y, r in ((-2.95, 0.88), (2.95, 0.7))
    ]
    caps += [m.moved(m.disc(0.42, 0.24, 2), (0.05, -3.84, -0.05))]
    k.add("lazik_oczy", f.gather(caps), brown, bumper)
    ring = [
        (0.05 + 0.9 * np.cos(a), -2.62, -0.05 + 0.9 * np.sin(a), 0.07)
        for a in np.linspace(0.5, 2.7, 20)
    ]
    k.add(
        "lazik_wstega", f.tube(ring, 50, 10, wide=2.6, hint=(1, 0, 0.6)), blue, bumper
    )
    links = [f.tube([(-0.9, y, 0.25, 0.2), (0, y, 0, 0.24)], 12, 14, relief=f.folds(5, 0.15, 6)) for y in (-1.5, -0.5, 0.5, 1.5)]  # fmt: skip
    k.add("lazik_wsporniki", f.gather(links), brown, bumper)

    # cabin
    cabin = [
        (-4.7, 4.2),
        (1.2, 4.2),
        (1.15, 6.0),
        (0.9, 6.5),
        (-4.3, 6.35),
        (-4.75, 5.9),
    ]
    k.add("lazik_kabina", slab(cabin, 2.1, 0.14), rust, root)
    glass, frames = [], []
    for s in (-1, 1):
        for x, wide in ((0.2, 1.35), (-1.55, 1.5), (-3.3, 1.45)):
            glass.append(
                m.block(
                    wide, 0.3, 1.02, (x, s * 2.03, 5.08), 0.94, 0.03, 0.16, count=64
                )
            )
            line = d.outline([(x - wide / 2, 5.06), (x + wide / 2, 5.06), (x + 0.47 * wide, 6.12), (x - 0.47 * wide, 6.12)], 60, soft=False)  # fmt: skip
            frames.append(
                f.tube(
                    [(a, s * 2.17, w, 0.075) for a, w in line],
                    90,
                    8,
                    closed=True,
                    hint=(0, 1, 0),
                )
            )
    glass += [along_x(m.block(1.55, 0.3, 0.95, (0, 0, 0), 0.94, 0.03, 0.12, count=64), (1.1, y, 5.1)) for y in (-0.95, 0.95)]  # fmt: skip
    k.add("lazik_okna", f.gather(glass), dark, root)
    k.add("lazik_ramy", f.gather(frames), rust, root)
    roof = slab(
        [
            (-5.0, 6.2),
            (1.35, 6.35),
            (1.3, 6.55),
            (0.2, 6.86),
            (-2.4, 6.9),
            (-4.6, 6.62),
            (-5.05, 6.35),
        ],
        2.3,
        0.16,
    )
    roof.verts[:, 2] += lumps(roof.verts) - 0.05 * np.abs(roof.verts[:, 1]) ** 2 * 0.5
    k.add("lazik_strop", roof, pale, root)
    k.add(
        "lazik_graty",
        scraps(rng, 15, lambda a, b: (-3.2 + 3.4 * a, 1.4 * (b - 0.5), 6.86), 0.15),
        pale,
        root,
    )
    mirror = [m.moved(m.disc(0.3, 0.2, 1), (-4.45, s * 2.3, 5.5)) for s in (-1, 1)]
    k.add("lazik_lusterka", f.gather(mirror), brown, root)

    # turret on a dark neck
    tower = k.empty("lazik_wieza", root, (2.4, 0, 4.25))
    neck = [f.upright(f.lathe([(0, 1.15), (0.15, 1.2), (0.3, 0.8), (0.75, 0.85), (0.95, 1.3)], 50, 48, relief=f.folds(6, 0.2, 5)))]  # fmt: skip
    neck.append(
        scraps(
            rng,
            26,
            lambda a, b: (
                1.05 * np.cos(6.3 * a),
                1.1 * np.sin(6.3 * a),
                0.25 + 0.6 * b,
            ),
            0.2,
        )
    )
    k.add("lazik_szyja", f.gather(neck), dark, tower)
    k.add(
        "lazik_blok",
        slab(
            [(-1.5, 0.35), (0.35, 0.8), (0.5, 1.0), (0.5, 2.3), (-1.5, 2.3)], 1.75, 0.08
        ),
        rust,
        tower,
    )
    k.add(
        "lazik_czolo",
        slab([(0.4, 1.75), (1.7, 1.75), (1.75, 2.28), (0.4, 2.36)], 1.6, 0.07),
        rust,
        tower,
    )
    k.add("lazik_skrzynia", slab([(-2.0, 2.2), (0.1, 2.2), (0.12, 3.0), (-0.1, 3.12), (-1.2, 3.25), (-2.0, 3.1)], 1.25, 0.08), brown, tower)  # fmt: skip
    lid = slab(
        [
            (-2.05, 3.08),
            (-1.2, 3.22),
            (-0.1, 3.1),
            (0.18, 3.02),
            (0.18, 3.12),
            (-1.2, 3.36),
            (-2.05, 3.2),
        ],
        1.32,
        0.03,
        90,
    )
    k.add("lazik_wieczko", lid, pale, tower)
    slots = [along_x(m.block(0.14, 0.12, 0.42, (0, 0, 0), 1.0, 0.02, 0.03, count=64), (0.12, y, 2.5)) for y in np.linspace(-0.95, 0.95, 8)]  # fmt: skip
    slots += [m.block(0.12, 0.12, 0.34, (x, s * 1.24, 2.55), 1.0, 0.02, 0.03, count=64) for x in np.linspace(-1.7, -0.5, 7) for s in (-1, 1)]  # fmt: skip
    k.add("lazik_szpary", f.gather(slots), dark, tower)
    pipes = [m.ribbed([(0.2, -0.75, 1.5, 0.24), (1.6, -0.75, 1.5, 0.26), (2.0, -0.75, 1.48, 0.17), (2.9, -0.75, 1.45, 0.14)], 4, 0.14, 22)]  # fmt: skip
    pipes.append(
        m.ribbed(
            [(0.2, 0.75, 1.5, 0.24), (2.0, 0.75, 1.5, 0.22), (2.5, 0.75, 1.48, 0.13)],
            4,
            0.14,
            22,
        )
    )
    pipes.append(
        m.moved(
            m.ribbed([(1.3, -1.5, 0, 0.2), (1.3, 1.5, 0, 0.2)], 3, 0.12, 20),
            (0.25, 0, 1.15),
        )
    )
    pipes += [
        along_x(m.disc(0.3, 0.5, 2), (1.55, y, w))
        for y, w in ((0, 1.55), (-1.3, 1.4), (1.35, 1.4), (0, 1.05))
    ]
    pipes.append(
        scraps(
            rng,
            24,
            lambda a, b: (0.7 + 0.8 * a, 2.9 * (b - 0.5), 1.0 + 0.7 * rng.random()),
            0.16,
        )
    )
    k.add("lazik_rury", f.gather(pipes), steel, tower)
    bend = [(1.9, -1.25, 1.02, 0.17), (0.7, -1.85, 1.0, 0.24), (-0.15, -2.1, 1.05, 0.26), (-0.42, -2.15, 1.4, 0.26), (-0.1, -2.05, 1.72, 0.24), (0.6, -1.7, 1.75, 0.2)]  # fmt: skip
    k.add("lazik_kolano", m.ribbed(bend, 3.2, 0.06, 26), red, tower)
    drum = f.lathe([(-0.95, 0.02), (-0.95, 0.5), (-0.8, 0.6), (0.6, 0.6), (0.75, 0.45), (0.9, 0.42), (0.9, 0.02)], 60, 48, relief=f.folds(2, 0.05, 4))  # fmt: skip
    k.add(
        "lazik_beczki",
        f.gather([m.moved(drum, (-1.0, s * 2.25, 0.62)) for s in (-1, 1)]),
        rust,
        tower,
    )
    caps = [along_x(m.disc(0.42, 0.3, 2), (0.0, s * 2.25, 0.62)) for s in (-1, 1)]
    caps += [m.ribbed([(-1.7, s * 2.2, 1.2, 0.07), (-1.0, s * 2.6, 1.25, 0.07), (-0.2, s * 2.5, 1.15, 0.07), (0.2, s * 2.0, 1.3, 0.07)], 6, 0.12, 10) for s in (-1, 1)]  # fmt: skip
    caps.append(m.block(0.55, 0.6, 0.42, (1.2, 1.15, 2.3), 0.9, 0.04, 0.06))
    k.add("lazik_osprzet", f.gather(caps), steel, tower)
    k.add("lazik_antena", f.tube([(1.7, 0.9, 2.05, 0.035), (3.0, 0.95, 2.02, 0.028), (4.6, 1.0, 2.08, 0.015)], 30, 6), pale, tower)  # fmt: skip

    # cage on its own neck
    cage = k.empty("lazik_klatka", tower, (0.95, -0.45, 2.3))
    stem = [(0, 0.55), (0.08, 0.5), (0.22, 0.26), (0.5, 0.22), (0.6, 0.42)]
    k.add("lazik_trzpien", f.upright(f.lathe(stem, 40, 32)), brown, cage)
    k.add(
        "lazik_rdzen",
        m.block(0.72, 0.72, 0.86, (0, 0, 0.68), 1.0, 0.05, 0.05),
        dark,
        cage,
    )
    grid = [m.moved(m.grille(1.0, 1.05, 4, -0.5, 0.045, 3), (0, 0, 1.12)), m.moved(m.grille(1.0, 1.05, 4, 0.5, 0.045, 3), (0, 0, 1.12))]  # fmt: skip
    grid += [
        f.turned(m.grille(1.0, 1.05, 4, y, 0.045, 3), 90, 2, (0, 0, 1.12))
        for y in (-0.5, 0.5)
    ]
    grid += [
        m.block(1.1, 1.1, 0.09, (0, 0, w), 1.0, 0.02, 0.03, count=64)
        for w in (0.58, 1.62)
    ]
    k.add("lazik_kosz", f.gather(grid), steel, cage)

    # wheels
    for i in range(6):
        x, r = WHEELS[i % 3]
        s = -1 if i < 3 else 1
        wide = 1.5 if i % 3 == 0 else 1.05
        wheel = k.empty(f"lazik_kolo_{i}", root, (x, s * SIDE, r))
        groove = kola.tyre(r, wide, 44, 0.085, 0.0, 0.72, 44, 264)
        k.add(f"lazik_opona_{i}", groove, tread, wheel)
        parts = [
            kola.hub(0.78 * r, 0.96 * wide, 3, 0.2, 48),
            m.moved(m.disc(0.34 * r, 0.3, 2), (0, s * 0.52 * wide, 0)),
        ]
        for a in np.linspace(0, f.TAU, 5, endpoint=False):
            parts.append(
                m.moved(
                    knob(0.1 * r, 0.3),
                    (0.5 * r * np.cos(a), s * 0.48 * wide, 0.5 * r * np.sin(a)),
                )
            )
        k.add(f"lazik_piasta_{i}", f.gather(parts), dust, wheel)
    axles = [f.tube([(x, -SIDE, r, 0.2), (x, SIDE, r, 0.2)], 4, 12) for x, r in WHEELS]
    k.add("lazik_osie", f.gather(axles), dark, root)
    return root
