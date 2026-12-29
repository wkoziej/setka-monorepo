# ABOUTME: Wide rusty cruiser: a flat hull with a long bonnet, a glass cabin with many windows, orange lamps, a box on the roof.
# ABOUTME: krazownik_kolo_0-3 turn round y (0-1 at the viewer, from the front), krazownik_skrzynka turns round z, krazownik_lampy can flicker.
import zaplecze  # noqa: F401
from itertools import pairwise

import numpy as np

import deska as d
import forma as f
import kit as k
import kola
import mechanika as m
import zielnik as z

PATTERN = "itoito 44ced35feab9f465_0.jpg: szerokie rdzawe auto z długą maską, płaskim przodem z pomarańczowymi lampami i trzema wlotami, kabiną z wielu okien i skrzynką na dachu"
SIZE = (12.69, 6.11, 5.01)  # metres: x, y, z
PARTS = ("krazownik_skrzynka", "krazownik_lampy", *(f"krazownik_kolo_{i}" for i in range(4)))  # fmt: skip
VIEW = 12
WHEELS = ((2.65, 0.88), (-3.7, 0.88))  # x and radius
# x, half width at the crease, height of the crease, top, height of the bottom, half width of the bottom
HULL = (
    (-6.0, 2.35, 2.35, 2.75, 1.05, 2.1), (-5.6, 2.72, 2.4, 2.95, 0.7, 2.5), (-4.6, 2.95, 2.45, 3.15, 0.5, 2.8), (-2.0, 3.0, 2.5, 3.3, 0.45, 2.88),
    (0.5, 3.0, 2.5, 3.42, 0.45, 2.88), (2.2, 2.98, 2.5, 3.36, 0.45, 2.86), (3.6, 2.96, 2.5, 3.2, 0.48, 2.82), (4.7, 2.92, 2.5, 3.0, 0.62, 2.6),
    (5.6, 2.8, 2.5, 2.84, 0.95, 2.4), (6.2, 2.66, 2.5, 2.72, 1.3, 2.3),
)  # fmt: skip
# the cabin in plan, one half from the middle of the front to the middle of the rear: (x, y) at the belt, then at the roof
BELT = ((2.0, 0), (1.85, 1.45), (1.3, 2.45), (0.3, 2.7), (-1.0, 2.74), (-2.4, 2.7), (-3.8, 2.5), (-4.8, 1.8), (-5.15, 0))  # fmt: skip
ROOF = ((0.75, 0), (0.65, 1.3), (0.3, 2.12), (-0.5, 2.34), (-1.5, 2.38), (-2.5, 2.32), (-3.5, 2.05), (-4.1, 1.4), (-4.3, 0))  # fmt: skip
SILL, EAVES = 3.02, 3.85  # heights of the belt and of the edge of the roof
PANES = (
    (2.12, 3.3),
    (3.42, 4.2),
    (4.32, 5.05),
    (5.17, 5.85),
    (5.97, 6.7),
)  # side windows, along the plan


def hull(x, v):
    """Point of the hull. v: from 0 in the middle of the bottom to 1 in the middle of the top; y is positive."""
    x, v = np.broadcast_arrays(np.asarray(x, float), np.asarray(v, float))
    p = f.curve(np.array(HULL), 400)
    wide, crease, top, low, foot = (np.interp(x, p[:, 0], p[:, i]) for i in range(1, 6))
    t = np.clip((v - 0.15) / 0.3, 0, 1)
    side = foot + (wide - foot) * t + 0.05 * np.sin(np.pi * t)
    turn = np.clip((v - 0.45) / 0.55, 0, 1) * np.pi / 2
    y = np.where(v < 0.15, foot * v / 0.15, np.where(v < 0.45, side, wide * np.cos(turn) ** 0.6))  # fmt: skip
    w = np.where(v < 0.45, low + (crease - low) * t, crease + (top - crease) * np.sin(turn) ** 0.95)  # fmt: skip
    return y, w


def cabin(p, t, out=0.0):
    """Point of the cabin wall. p: number of the plan point, below 0 on the far side; t: 0 at the belt, 1 at the roof."""
    p, t = np.broadcast_arrays(np.asarray(p, float), np.asarray(t, float))
    at = np.linspace(0, 8, 321)
    ends = []
    for plan in (BELT, ROOF):
        q = np.array(plan, float)
        q = np.vstack([q[1] * (1, -1), q, q[-2] * (1, -1)])
        q = f.curve(q, 401)[40:361]
        ends.append([np.interp(np.abs(p), at, q[:, i]) for i in (0, 1)])
    (x0, y0), (x1, y1) = ends
    swell = 1 + 0.035 * np.sin(np.pi * t)
    x, y = x0 + (x1 - x0) * t, (y0 + (y1 - y0) * t) * swell
    way = np.stack([x + 1.4, 1.2 * y], -1)
    way = way / np.maximum(np.linalg.norm(way, axis=-1, keepdims=True), 1e-9)
    x, y = x + out * way[..., 0], y + out * way[..., 1]
    return x, -np.sign(p + 1e-9) * y, SILL + (EAVES - SILL) * t + 0.4 * out


def to_front(form, loc=(0, 0, 0)):
    """A form that looks at the viewer (-y) turns to look along +x."""
    return f.turned(form, 90, 2, loc)


def ring_line(points, r, steps=60, sides=8):
    return f.tube([(*map(float, q), r) for q in points], steps, sides, closed=True)


def pane(a, b, low=0.1, high=0.9, out=0.015):
    """Glass between two plan points, with a soft outline."""
    return z.sheet(lambda u, v: cabin(a + (b - a) * u, low + (high - low) * v, out), 16, 10)  # fmt: skip


def frame(a, b, low=0.1, high=0.9, r=0.035):
    edge = [(a, low), (a, 0.5), (a, high), (0.5 * (a + b), high), (b, high), (b, 0.5), (b, low), (0.5 * (a + b), low), (a, low)]  # fmt: skip
    lines = []
    for (p, t), (q, s) in pairwise(edge):
        n = np.linspace(0, 1, 5)
        points = np.stack(cabin(p + (q - p) * n, t + (s - t) * n, 0.02), -1)
        lines.append(f.tube([(*c, r) for c in points], 8, 7))
    return lines


def socket(wide, high, deep=0.16):
    """Rounded frame that looks at the viewer, with an empty middle."""
    a, b = wide / 2, high / 2
    c = 0.2 * high
    corner = [(-a + c, -b), (a - c, -b), (a, -b + c), (a, b - c), (a - c, b), (-a + c, b), (-a, b - c), (-a, -b + c)]  # fmt: skip
    line = d.outline(corner, 40, soft=False)
    return ring_line([(x, 0, w) for x, w in line], deep / 2, 60, 8)


def figure():
    root = k.empty("krazownik")
    rng = np.random.default_rng(31)
    top = k.paint(
        "krazownik_wierzch", ["#2C241A", "#5E4124", "#8E562A"], scale=0.45, wrinkles=0.5, rough=0.8, patches=("#4C5040", 0.5), cracks=0.15,
    )  # fmt: skip
    side = k.paint(
        "krazownik_bok", ["#24231E", "#45463A", "#666854"], scale=0.5, wrinkles=0.5, rough=0.8, patches=("#6E3E20", 0.32), low=("#1A1512", 0.3, 1.5),
    )  # fmt: skip
    dark = m.rust("krazownik_ciemny", ("#14110F", "#2C2620", "#4A3E32"), "#5E3018", 0.35, 1.4)  # fmt: skip
    edge = m.rust("krazownik_rama", ("#2A2A24", "#4E5044", "#74745E"), "#6E3A1C", 0.4, 1.6)  # fmt: skip
    black = k.paint("krazownik_czern", ["#050505", "#0C0B0B", "#16140F"], rough=0.6)
    glass = k.paint("krazownik_szyba", ["#3C4A42", "#66786A", "#98A894"], scale=0.7, wrinkles=0.0, bump=0.0, rough=0.3)  # fmt: skip
    front = k.paint("krazownik_szyba_przod", ["#0A0C0D", "#171C1C", "#36403C"], scale=0.6, wrinkles=0.0, bump=0.0, rough=0.2)  # fmt: skip
    tyre = k.paint("krazownik_guma", ["#0E0C0A", "#211C17", "#3E342A"], scale=1.2, wrinkles=0.8, rough=0.95)  # fmt: skip
    amber = z.light("krazownik_zar", "#F2500E", 1.7)
    core = z.light("krazownik_zar_srodek", "#FF6020", 1.8)
    shell = k.paint("krazownik_klosz", ["#5A2008", "#A8480E", "#E0802A"], scale=2.5, rough=0.3)  # fmt: skip

    # hull: sheets for the bonnet and for the sides, closed at both ends
    dent = lambda x, w: 0.012 * np.sin(2.1 * x + 1.7 * w) + 0.01 * np.sin(4.7 * x - 2.3 * w)  # fmt: skip

    def skin(low, high, s, nu, nv):
        def place(u, v):
            x = -6 + 12.2 * u
            y, w = hull(x, low + (high - low) * v)
            return (
                x,
                s * (y + dent(x, w) * np.minimum(6 * y, 1)),
                w + 0.6 * dent(x, w) * (v > 0.4),
            )

        return z.sheet(place, nu, nv)

    k.add("krazownik_maska", f.gather([skin(0.45, 1, s, 150, 34) for s in (-1, 1)]), top, root)  # fmt: skip
    k.add("krazownik_burty", f.gather([skin(0.0, 0.45, s, 150, 26) for s in (-1, 1)]), side, root)  # fmt: skip
    ends = []
    for x, s in ((-5.99, -1), (6.19, 1)):

        def cap(u, v, x=x, s=s):
            a = np.minimum(1.0 * np.abs(2 * u - 1), 1.0)
            y, w = hull(x, 1 - a)
            y = np.where(u < 0.5, -1, 1) * y
            return x + s * 0.06 * (1 - v**2), y * v, 2.2 + (w - 2.2) * v

        ends.append(z.sheet(cap, 121, 12))
    k.add("krazownik_czola", f.gather(ends), dark, root)
    k.add("krazownik_podwozie", m.block(8.6, 3.9, 0.85, (-0.4, 0, 0.5), 1.0, 0.1), black, root)  # fmt: skip

    # crease, door seams from the windows to the skirt, wide lines on the bonnet
    seams = []
    x = np.linspace(-5.95, 6.15, 40)
    for s in (-1, 1):
        y, w = hull(x, 0.45)
        seams.append(f.tube(np.stack([x, s * (y + 0.012), w, 0 * x + 0.03], -1), 160, 7))  # fmt: skip
        for p in (1.35, 0.15, -0.95, -2.05, -3.3):
            v = np.linspace(0.66, 0.2, 14)
            y, w = hull(np.full(14, p), v)
            lean = p + 0.12 * (v - 0.45)
            seams.append(f.tube(np.stack([lean, s * (y + 0.012), w, 0 * v + 0.017], -1), 40, 6))  # fmt: skip
        v = np.linspace(0.72, 0.8, 12)
        x1 = np.linspace(2.0, 5.7, 12)
        y, w = hull(x1, v)
        seams.append(f.tube(np.stack([x1, s * y, w + 0.01, 0 * v + 0.014], -1), 40, 6))
        for x0 in (2.9, 4.3):  # steps of the plates on the bonnet
            v = np.linspace(0.78, 1.0, 10)
            y, w = hull(np.full(10, x0), v)
            seams.append(f.tube(np.stack([x0 + 0.25 * np.sin(9 * v), s * y, w + 0.01, 0 * v + 0.012], -1), 24, 6))  # fmt: skip
    k.add("krazownik_szwy", f.gather(seams), black, root)

    # cabin: wall, panes, frames, roof
    wall = z.sheet(lambda u, v: cabin(-8 + 16 * u, -0.12 + 1.12 * v), 260, 18)
    k.add("krazownik_kabina", wall, top, root)
    panes, frames = [], []
    for s in (-1, 1):
        for a, b in PANES:
            low = 0.12 if b < 6 else 0.2
            panes.append(pane(s * a, s * b, low, 0.9))
            frames += frame(s * a, s * b, low, 0.9)
    rear = [(-7.9, -7.0), (7.0, 7.9)]
    panes += [pane(a, b, 0.35, 0.85) for a, b in rear]
    for a, b in rear:
        frames += frame(a, b, 0.35, 0.85)
    k.add("krazownik_okna", f.gather(panes), glass, root)
    shields = ((-1.95, -0.62), (-0.58, 0.58), (0.62, 1.95))
    k.add("krazownik_szyby", f.gather([pane(a, b, 0.12, 0.92) for a, b in shields]), front, root)  # fmt: skip
    for a, b in shields:
        frames += frame(a, b, 0.12, 0.92, 0.04)
    for a, b, t in ((-1.9, 1.9, 0.75), (0.7, 1.9, 0.4)):
        p = np.linspace(a, b, 14)
        frames.append(f.tube(np.column_stack([np.stack(cabin(p, t, 0.03), -1), 0 * p + 0.016]), 50, 6))  # fmt: skip
    k.add("krazownik_ramy", f.gather(frames), edge, root)

    def roof(u, v):
        x, y, w = cabin(-8 + 16 * u, 1.0, 0.1)
        return -1.6 + (x + 1.6) * v, y * v, w - 0.02 + 0.27 * (1 - v**2.4)

    k.add("krazownik_dach", z.sheet(roof, 200, 24), top, root)
    p = np.linspace(-8, 8, 80)
    lip = np.column_stack([np.stack(cabin(p, 1.0, 0.1), -1), 0 * p + 0.05])
    k.add("krazownik_okap", f.tube(lip, 200, 9, closed=True), edge, root)

    # front: a dark band, two lamp housings, three inlets in the middle
    face = [to_front(m.block(5.2, 0.2, 0.82, (0, 0, 0), 1.0, 0.05, 0.1), (6.2, 0, 1.72))]  # fmt: skip
    face += [to_front(m.block(1.4, 0.22, 0.66, (0, 0, 0), 1.0, 0.04, 0.08), (6.3, s * 1.82, 1.8)) for s in (-1, 1)]  # fmt: skip
    k.add("krazownik_pas", f.gather(face), dark, root)
    rims, holes = [], []
    for y, wide in ((-0.72, 0.6), (0.0, 0.68), (0.72, 0.6)):
        rims.append(to_front(socket(wide, 0.46, 0.13), (6.33, y, 2.13)))
        holes.append(to_front(m.block(wide - 0.06, 0.12, 0.4, (0, 0, -0.2), 1.0, 0.03, 0.08, count=64), (6.28, y, 2.13)))  # fmt: skip
    rims += [to_front(socket(1.42, 0.7, 0.09), (6.4, s * 1.82, 2.13)) for s in (-1, 1)]
    for s in (-1, 1):
        rims.append(to_front(f.tube(f.ring(0.3, 0.3, 0.045, 0, 360, 30), 40, 9, closed=True), (6.44, s * 1.52, 2.13)))  # fmt: skip
    # corner panels with a slot
    for s in (-1, 1):
        turn = 90 + 82 * s
        form = m.block(1.15, 0.16, 0.74, (0, 0, 0), 0.96, 0.05, 0.08)
        rims.append(f.turned(form, turn, 2, (5.5, s * 2.76, 1.74)))
        slot = m.block(0.3, 0.12, 0.42, (0.05 * s, -0.06, 0), 1.0, 0.02, 0.05, count=64)
        holes.append(f.turned(slot, turn, 2, (5.5, s * 2.76, 1.9)))
        for x, y, long in ((5.2, 1.9, 0.3), (5.6, 0.8, 0.18)):  # vents like eyelids
            w = float(hull(x, 0.72)[1])
            v = np.linspace(0.45, 1, 200)
            across, height = hull(np.full(200, x), v)
            w = float(np.interp(-y, -across, height))
            lid = f.ball((0.13, long, 0.05), (0, 0, 0), 12, 20)
            holes.append(f.turned(lid, s * 20, 2, (x, s * y, w + 0.01)))
            lid = ring_line([(0.15 * np.cos(q), (long + 0.03) * np.sin(q), 0.02) for q in np.linspace(0, f.TAU, 20)], 0.022, 40, 7)  # fmt: skip
            rims.append(f.turned(lid, s * 20, 2, (x, s * y, w + 0.01)))
    # torn metal below the nose
    for i in range(18):
        y = rng.uniform(-2.2, 2.2)
        x = rng.uniform(5.3, 6.1)
        size = rng.uniform(0.12, 0.35)
        rims.append(m.block(size, 0.2, 0.14, (x - 0.1, y, float(hull(x, 0.0)[1]) - 0.1), 0.8, 0.02, 0.03, count=64))  # fmt: skip
    k.add("krazownik_oprawy", f.gather(rims), edge, root)
    k.add("krazownik_wloty", f.gather(holes), black, root)
    lamps = k.empty("krazownik_lampy", root, (6.4, 0, 2.13))
    spots = [(s * y, r) for s in (-1, 1) for y, r in ((1.52, 0.24), (2.16, 0.17))]
    k.add("krazownik_klosze", f.gather([f.ball((0.05, 1.25 * r, 1.25 * r), (0, y, 0)) for y, r in spots]), shell, lamps)  # fmt: skip
    k.add("krazownik_swiatla", f.gather([f.ball((0.08, 0.85 * r, 0.85 * r), (0.01, y, 0)) for y, r in spots]), amber, lamps)  # fmt: skip
    k.add("krazownik_zarniki", f.gather([f.ball((0.11, 0.4 * r, 0.4 * r), (0.01, y, 0)) for y, r in spots]), core, lamps)  # fmt: skip

    # sides: arched covers over the wheels, small panels, door handles
    covers, knobs = [], []
    arch = [(-0.62, 0.0), (0.62, 0.0), (0.6, 0.9), (0.42, 1.24), (0, 1.36), (-0.42, 1.24), (-0.6, 0.9)]  # fmt: skip
    for s in (-1, 1):
        for x, _ in WHEELS:
            y = float(hull(x, 0.3)[0])
            for size, out in ((1.0, 0.0), (0.72, 0.045)):
                form = d.board(d.outline(size * np.array(arch), 90, soft=False), -0.05, 0.05, 0.03)  # fmt: skip
                form = f.turned(form, 0 if s < 0 else 180, 2)
                form = m.moved(form, (x, s * (y + out - 0.01), 0.5 + 0.1 * (1 - size)))
                form.verts[:, 1] += (
                    s * 0.06 * (form.verts[:, 2] - 1.47)
                )  # leans with the side
                covers.append(form)  # fmt: skip
        for x in (0.75, -0.4, -1.5, -2.65):
            y, w = (float(q) for q in hull(x, 0.55))
            knobs.append(f.ball((0.09, 0.05, 0.035), (x, s * (y + 0.02), w), 8, 12))
        y = float(hull(-5.0, 0.3)[0])
        covers.append(m.block(0.6, 0.1, 0.8, (-5.05, s * (y - 0.01), 1.2), 1.0, 0.03, 0.06, count=64))  # fmt: skip
    k.add("krazownik_oslony", f.gather(covers), dark, root)
    k.add("krazownik_klamki", f.gather(knobs), shell, root)
    # rear: a long plate with two dull lamps
    back = [f.turned(m.block(3.4, 0.14, 0.5, (0, 0, 0), 1.0, 0.04, 0.08), -90, 2, (-6.05, 0, 1.75))]  # fmt: skip
    k.add("krazownik_tyl", f.gather(back), edge, root)
    k.add("krazownik_tyl_lampy", f.gather([f.ball((0.05, 0.32, 0.12), (-6.12, s * 1.25, 2.0)) for s in (-1, 1)]), shell, root)  # fmt: skip

    # box on the roof, on a turning base
    box = k.empty("krazownik_skrzynka", root, (-1.7, 0.25, 4.09))
    metal = [m.block(1.0, 0.95, 0.78, (0, 0, 0.14), 0.96, 0.05, 0.08), m.block(1.35, 1.2, 0.14, (0.05, 0, 0.0), 0.95, 0.03, 0.04)]  # fmt: skip
    metal += [m.block(0.3, 0.3, 0.16, q, 0.9, 0.03, 0.04, count=64) for q in ((0.72, -0.35, 0), (0.75, 0.25, 0), (-0.45, -0.62, 0))]  # fmt: skip
    metal.append(f.tube([(0.7, -0.5, 0.1, 0.05), (0.78, 0, 0.17, 0.05), (0.7, 0.5, 0.1, 0.05)], 16, 8))  # fmt: skip
    k.add("krazownik_pudlo", f.gather(metal), dark, box)
    panes = [m.block(0.6, 0.06, 0.5, (0.08, -0.47, 0.27), 1.0, 0.02, 0.05, count=64)]
    panes.append(to_front(m.block(0.55, 0.06, 0.5, (0, 0, 0), 1.0, 0.02, 0.05, count=64), (0.49, 0, 0.27)))  # fmt: skip
    k.add("krazownik_szybki", f.gather(panes), glass, box)
    long = [m.block(1.5, 1.0, 0.16, (-3.0, 0.25, 3.95), 0.94, 0.04, 0.06)]
    long += [m.block(0.2, 0.2, 0.12, (-2.8, 0.1, 4.08), 0.9, 0.02, 0.03, count=64)]
    long.append(f.tube([(-2.5, 0.5, 4.05, 0.03), (-2.5, 0.5, 4.35, 0.025)], 6, 7))
    k.add("krazownik_pokrywa", f.gather(long), dark, root)

    for i in range(4):
        x, r = WHEELS[i % 2]
        s = -1 if i < 2 else 1
        wheel = k.empty(f"krazownik_kolo_{i}", root, (x, s * 2.35, r))
        k.add(f"krazownik_opona_{i}", kola.tyre(r, 0.7, 36, 0.06, 0, 0.62, 40, 216), tyre, wheel)  # fmt: skip
        k.add(f"krazownik_piasta_{i}", kola.hub(0.66 * r, 0.62, 2, 0.1, 40), dark, wheel)  # fmt: skip
    return root
