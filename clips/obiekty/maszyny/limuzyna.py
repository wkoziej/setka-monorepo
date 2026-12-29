# ABOUTME: Long dark green car with a wedge nose, a pale bonnet, a ribbed roll on the roof, round fenders and grids of amber lamps.
# ABOUTME: limuzyna_kolo_0-3 turn round y (0 and 1 at the viewer, 0 in front), limuzyna_walek turns round z, limuzyna_drut swings.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kamien
import kit as k
import kola
import mechanika as m
import zielnik as z

PATTERN = "itoito 0ede30ee843e166c_6.jpg: zielono-granatowe auto z klinowym przodem, jasna wypukła maska, żebrowany wałek na dachu, siatki pomarańczowych świateł, grube łuki nadkoli"
SIZE = (12.57, 6.08, 6.73)  # metres: x, y, z
PARTS = ("limuzyna_walek", "limuzyna_drut", *(f"limuzyna_kolo_{i}" for i in range(4)))
VIEW = 8
R, WIDE = 1.02, 0.8  # wheels
FRONT, REAR, SIDE = 1.9, -4.55, 2.32  # x of the axles and y of the wheels
# x, lower and upper z, half width, power of the section
BODY = (
    (-6.0, 1.0, 2.2, 2.1, 8), (-5.8, 0.75, 2.42, 2.35, 9), (-4.0, 0.62, 2.6, 2.45, 9), (0.0, 0.6, 2.66, 2.5, 9),
    (3.0, 0.6, 2.62, 2.5, 9), (4.4, 0.62, 2.48, 2.46, 8), (5.5, 0.75, 2.32, 2.36, 7), (6.2, 0.95, 2.18, 2.2, 7),
)  # fmt: skip
CABIN = (
    (-4.25, 2.2, 3.35, 1.9, 7), (-4.1, 2.2, 3.62, 2.05, 7), (-2.6, 2.2, 3.88, 2.1, 7), (-0.8, 2.2, 3.95, 2.1, 7), (0.45, 2.2, 3.86, 2.08, 6),
)  # fmt: skip
BONNET = (
    (0.4, 2.0, 3.86, 2.07, 5), (1.3, 2.0, 3.82, 2.12, 2.9), (2.6, 2.0, 3.5, 2.2, 2.8), (3.9, 2.0, 2.95, 2.24, 2.8), (5.0, 2.0, 2.52, 2.2, 3.4), (5.9, 1.9, 2.26, 2.05, 4),
)  # fmt: skip


def hull(rows, steps=90, count=120, relief=None):
    """Closed body along x from rows of (x, lower z, upper z, half width, power)."""
    q = np.array(rows, float)
    middle = np.stack([q[:, 0], (q[:, 1] + q[:, 2]) / 2], -1)
    form = m.loft(
        [(x, (b - a) / 2, y, p) for x, a, b, y, p in rows], count, steps, relief
    )
    v = form.verts
    line = f.curve(middle, steps)
    form.verts = np.stack(
        [v[:, 2], v[:, 1], np.interp(v[:, 2], line[:, 0], line[:, 1]) - v[:, 0]], -1
    )
    return form


def side_board(points, s, y, deep, edge=0.05, count=120):
    """Flat plate with an outline of (x, z) points on one side of the car. s: -1 is the side of the viewer."""
    form = d.board(d.outline(points, count, soft=False), -deep / 2, deep / 2, edge)
    return m.moved(form, (0, s * y, 0))


def frame(points, s, y, r, sides=8, steps=110):
    line = d.outline(points, 60, soft=False)
    return f.tube([(a, s * y, w, r) for a, w in line], steps, sides, closed=True, hint=(0, 1, 0))  # fmt: skip


def arch(x, r, foot):
    """Points (x, z) of a fender over a wheel, from the front foot to the rear one."""
    a = np.linspace(0, np.pi, 15)
    points = [(x + r * np.cos(q), R + 0.12 + r * np.sin(q)) for q in a]
    return [(x + r + 0.02, foot), *points, (x - r - 0.02, foot)]


def forward(form, loc):
    """A form that looks to -y turns to look along +x."""
    return f.turned(form, 90, 2, loc)


def figure():
    root = k.empty("limuzyna")
    rng = np.random.default_rng(30)
    green = m.rust("limuzyna_zielen", ("#0C1618", "#22383A", "#4A6A64"), "#4A2216", 0.4, 0.8, low=("#08090A", 1.0, 1.75))  # fmt: skip
    blue = m.rust("limuzyna_granat", ("#16222E", "#344A5C", "#64808E"), "#3A2A24", 0.2, 0.9)  # fmt: skip
    pale = k.paint("limuzyna_maska", ["#3C6C70", "#80B0A8", "#D4DCB4"], scale=0.35, wrinkles=0.6, rough=0.55, patches=("#4C6058", 0.25))  # fmt: skip
    trim = m.rust("limuzyna_listwy", ("#3C5854", "#7C9C92", "#B4CCBC"), "#5A3420", 0.2, 1.2)  # fmt: skip
    glass = k.paint("limuzyna_szyby", ["#120606", "#2E100C", "#4C1E14"], scale=1.2, rough=0.35)  # fmt: skip
    dark = k.paint("limuzyna_mrok", ["#050607", "#0C0E0F", "#181A1A"], rough=0.9)
    rust = m.rust("limuzyna_rdza", ("#2A120C", "#5E2818", "#8C4628"), "#22302E", 0.35, 1.3)  # fmt: skip
    amber = z.light("limuzyna_zar", "#D8701E", 0.85)
    ember = k.paint("limuzyna_szkielka", ["#5A1E0C", "#A8481A", "#D07A34"], scale=4, rough=0.35)  # fmt: skip
    iron = m.rust("limuzyna_tarcze", ("#182422", "#3C5650", "#6C8A7E"), "#5A2C1A", 0.35, 1.6)  # fmt: skip
    brown = m.rust("limuzyna_kola", ("#1C100E", "#48261E", "#6E4A3C"), "#3C5058", 0.4, 1.2)  # fmt: skip

    lumps = kamien.rough(1.2, 0.02, 3)

    def worn(form):
        form.verts[:, 2] += lumps(form.verts)
        return form

    k.add("limuzyna_kadlub", worn(hull(BODY, 110, 160)), green, root)
    k.add("limuzyna_kabina", worn(hull(CABIN, 70, 140)), green, root)
    k.add("limuzyna_wypuklosc", worn(hull(BONNET, 80, 140)), pale, root)
    # steps at the back: a box behind the cabin and a lower boot
    back = [m.block(1.1, 3.9, 0.75, (-4.6, 0, 2.4), 0.94, 0.08, 0.12), m.block(1.0, 4.3, 0.35, (-5.35, 0, 2.3), 0.96, 0.08, 0.1)]  # fmt: skip
    k.add("limuzyna_tyl", f.gather(back), blue, root)

    # windows, frames and seams on both sides
    panes, frames, seams, seats = [], [], [], []
    windows = (
        [(-0.45, 2.8), (0.42, 2.8), (0.28, 3.12), (-0.02, 3.4), (-0.45, 3.56)],
        [(-1.5, 2.8), (-0.55, 2.8), (-0.55, 3.58), (-1.5, 3.6)],
        [(-2.4, 2.8), (-1.6, 2.8), (-1.6, 3.6), (-2.35, 3.58)],
        [(-3.95, 2.8), (-2.72, 2.8), (-2.72, 3.55), (-3.85, 3.42)],
    )  # fmt: skip
    for s in (-1, 1):
        for points in windows:
            panes.append(side_board(points, s, 2.06, 0.12, 0.03, 70))
            frames.append(frame(points, s, 2.12, 0.05))
        for x in (-3.5, -3.12):
            seats.append(f.ball((0.12, 0.05, 0.25), (x, s * 2.12, 3.14), 12, 14))
        for x in (-2.54,):
            seams.append(f.tube([(x, s * 2.52, 0.72, 0.022), (x, s * 2.53, 1.6, 0.022), (x, s * 2.5, 2.5, 0.022)], 8, 6))  # fmt: skip
        seams.append(f.tube([(-2.54, s * 2.12, 2.7, 0.03), (-2.54, s * 2.1, 3.7, 0.03)], 6, 6))  # fmt: skip
    k.add("limuzyna_szyby", f.gather(panes), glass, root)
    k.add("limuzyna_ramy", f.gather(frames), trim, root)
    k.add("limuzyna_szwy", f.gather(seams), dark, root)
    k.add("limuzyna_oparcia", f.gather(seats), trim, root)

    # long strips: belt line, lower line on the nose, arch between the cabin and the bonnet, eaves
    strips = []
    for s in (-1, 1):
        belt = [(x, s * (y + 0.0), b - 0.07, 0.055) for x, _, b, y, _ in BODY[1:]]
        strips.append(f.tube(belt, 120, 10))
        strips.append(f.tube([(3.15, s * 2.52, 1.42, 0.04), (4.4, s * 2.48, 1.46, 0.04), (5.5, s * 2.38, 1.52, 0.04), (6.25, s * 2.2, 1.56, 0.04)], 50, 8))  # fmt: skip
        strips.append(f.tube([(-4.1, s * 2.0, 3.48, 0.05), (-2.6, s * 2.06, 3.72, 0.05), (-0.8, s * 2.06, 3.78, 0.05), (0.2, s * 2.08, 3.5, 0.055), (0.62, s * 2.13, 3.1, 0.06), (0.78, s * 2.17, 2.66, 0.06)], 80, 10))  # fmt: skip
        strips.append(f.tube([(0.8, s * 2.2, 2.7, 0.04), (2.6, s * 2.3, 2.66, 0.04), (4.4, s * 2.3, 2.54, 0.04), (6.0, s * 2.1, 2.28, 0.04)], 60, 8))  # fmt: skip
    strips.append(f.tube([(6.27, -2.2, 2.17, 0.06), (6.36, 0, 2.2, 0.06), (6.27, 2.2, 2.17, 0.06)], 40, 10))  # fmt: skip
    strips.append(f.tube([(6.25, -2.2, 1.56, 0.05), (6.32, 0, 1.54, 0.05), (6.25, 2.2, 1.56, 0.05)], 40, 10))  # fmt: skip
    k.add("limuzyna_paski", f.gather(strips), trim, root)
    bolts = [(x, s * 2.53, w) for s in (-1, 1) for x, w in ((-3.05, 1.75), (-2.75, 1.75), (-1.4, 1.75), (-0.2, 2.1), (3.5, 2.2), (3.5, 1.7))]  # fmt: skip
    k.add("limuzyna_nity", m.bolts(bolts, 0.05), rust, root)
    k.add("limuzyna_kratki", f.gather([m.moved(f.ball((0.22, 0.12, 0.05), steps=10, sides=16), q) for q in ((1.2, -0.7, 3.8), (1.5, 0.5, 3.76), (1.9, -0.1, 3.72))]), trim, root)  # fmt: skip

    # fenders with dark wells, thick arches and shoes at the ground
    masses, wells, arches = [], [], []
    for x in (FRONT, REAR):
        for s in (-1, 1):
            masses.append(side_board(arch(x, 1.45, 0.62), s, 2.42, 0.42, 0.08))
            wells.append(side_board(arch(x, 1.2, 0.5), s, 2.5, 0.34, 0.03))
            wells.append(side_board([(x - 1.12, 0.66), (x - 0.85, 0.14), (x + 0.85, 0.14), (x + 1.12, 0.66)], s, 2.5, 0.2, 0.03, 60))  # fmt: skip
            line = arch(x, 1.27, 0.42)
            arches.append(f.tube([(a, s * 2.7, w, 0.17) for a, w in line], 90, 16))
            shoe = [(x - 1.12, 0.62), (x - 0.85, 0.12), (x + 0.85, 0.12), (x + 1.12, 0.62)]  # fmt: skip
            path = [(a, s * 2.72, w, 0.085) for a, w in shoe]
            arches += [
                f.tube([path[j], path[j + 1]], 8, 10) for j in range(len(path) - 1)
            ]
    k.add("limuzyna_blotniki", f.gather(masses), blue, root)
    k.add("limuzyna_wneki", f.gather(wells), dark, root)
    k.add("limuzyna_luki", f.gather(arches), blue, root)

    # grids of lamps: one on each side of the nose and one across the front
    beds, bulbs, embers, bars = [], [], [], []
    for s in (-1, 1):
        beds.append(side_board([(3.75, 1.6), (5.0, 1.62), (4.88, 2.24), (3.72, 2.28)], s, 2.44, 0.2, 0.03, 70))  # fmt: skip
        frames = frame([(3.75, 1.6), (5.0, 1.62), (4.88, 2.24), (3.72, 2.28)], s, 2.54, 0.04)  # fmt: skip
        bars.append(frames)
        for i in range(6):
            for j in range(4):
                (embers if rng.random() < 0.35 else bulbs).append(f.ball((0.075, 0.06, 0.055), (3.88 + 0.19 * i, s * 2.54, 1.7 + 0.155 * j), 8, 10))  # fmt: skip
        # corner of the nose
        for i in range(5):
            for j in range(4):
                x = 5.25 + 0.2 * i
                y = np.interp(x, [q[0] for q in BODY], [q[3] for q in BODY])
                embers.append(f.ball((0.07, 0.07, 0.05), (x, s * (y + 0.01), 1.68 + 0.13 * j), 8, 10))  # fmt: skip
    beds.append(forward(m.block(4.2, 0.2, 0.56, (0, 0, 0), 1, 0.04, 0.06), (6.2, 0, 1.6)))  # fmt: skip
    for i in range(26):
        for j in range(4):
            y, w = -2.0 + 0.16 * i, 1.67 + 0.13 * j
            if abs(y) < 0.95 and j in (1, 2):
                continue
            place = (6.31, y, w)
            form = f.ball((0.06, 0.06, 0.05), place, 8, 10)
            (bulbs if rng.random() < 0.22 else embers).append(form)
    k.add("limuzyna_ramki_lamp", f.gather(bars), trim, root)
    k.add("limuzyna_oprawy", f.gather(beds), dark, root)
    k.add("limuzyna_swiatla", f.gather(bulbs), amber, root)
    k.add("limuzyna_szkielka", f.gather(embers), ember, root)
    slots = [f.tube([(6.33, -0.85, w, 0.04), (6.37, 0, w, 0.045), (6.33, 0.85, w, 0.04)], 30, 8) for w in (1.8, 1.88, 1.96)]  # fmt: skip
    k.add("limuzyna_wlot", f.gather(slots), rust, root)

    # below the nose: bumpers, round covers, blocks of the frame
    low = [forward(m.block(1.0, 0.5, 0.36, (0, 0, 0), 1, 0.05, 0.08), (6.3, s * 1.5, 0.95)) for s in (-1, 1)]  # fmt: skip
    low += [m.block(9.6, 3.4, 0.5, (-0.6, 0, 0.3), 1, 0.06, 0.1), m.block(2.0, 2.6, 0.5, (4.3, 0, 0.5), 1, 0.06, 0.1)]  # fmt: skip
    low += [m.block(0.7, 0.4, 0.6, (x, s * 2.2, 0.45), 1, 0.04, 0.06, count=64) for x in (-2.8, -1.7, -0.5, 3.6) for s in (-1, 1)]  # fmt: skip
    k.add("limuzyna_rama", f.gather(low), dark, root)
    covers = [m.moved(m.disc(0.22, 0.12, 2), (3.75, s * 2.46, 1.15)) for s in (-1, 1)]
    covers += [m.moved(m.disc(0.14, 0.1, 1), (4.6, s * 2.42, 1.22)) for s in (-1, 1)]
    k.add("limuzyna_pokrywy", f.gather(covers), green, root)

    # roll on the roof
    deck = [m.block(4.6, 2.6, 0.12, (-1.2, 0, 3.9), 0.97, 0.03, 0.04), m.block(3.4, 1.5, 0.2, (-1.2, 0, 4.0), 0.9, 0.04, 0.05)]  # fmt: skip
    k.add("limuzyna_bagaznik", f.gather(deck), trim, root)
    roll = k.empty("limuzyna_walek", root, (-1.2, 0, 4.62))
    side = [(-2.75, 0.02), (-2.75, 0.17), (-2.55, 0.2), (-2.35, 0.2), (-2.25, 0.27), (-1.6, 0.42), (-0.7, 0.54), (0.6, 0.6), (1.6, 0.56), (2.1, 0.46), (2.3, 0.28), (2.36, 0.02)]  # fmt: skip
    rings = lambda s, t: (
        0.07
        * np.clip(np.sin(11 * s + 0.8 * np.sin(3 * s)) * 2, -1, 1)
        * np.clip((s + 2.3) / 0.3, 0, 1)
        + 0.02 * np.sin(6 * t + 3 * s)
    )
    k.add("limuzyna_zwoj", f.lathe(side, 220, 80, relief=rings), green, roll)
    dials = []
    for s in (-1, 1):
        for x, r, y in ((-0.05, 0.4, 0.5), (0.75, 0.31, 0.52), (1.32, 0.25, 0.5), (1.9, 0.27, 0.4)):  # fmt: skip
            dials.append(m.moved(m.disc(r, 0.3, 3), (x, s * y, 0.05)))
    k.add("limuzyna_tarcze", f.gather(dials), iron, roll)
    hoops = [f.turned(f.tube(f.ring(r, r, 0.045, 0, 360, 40), 60, 8, closed=True), 90, 2, (x, 0, 0)) for x, r in ((-2.5, 0.2), (-1.5, 0.47), (-1.0, 0.54), (-0.6, 0.58), (0.38, 0.63))]  # fmt: skip
    k.add("limuzyna_obrecze", f.gather(hoops), rust, roll)
    wire = k.empty("limuzyna_drut", roll, (0.9, 0, 0.55))
    fork = [[(0, 0, -0.05, 0.02), (0.03, 0, 0.3, 0.018), (0.0, 0, 0.5, 0.018)],
            [(0.0, 0, 0.5, 0.016), (-0.1, 0, 0.75, 0.015), (-0.16, 0, 1.1, 0.012), (-0.14, 0, 1.45, 0.007)],
            [(0.0, 0, 0.5, 0.016), (0.08, 0, 0.8, 0.015), (0.07, 0, 1.2, 0.012), (0.12, 0, 1.55, 0.007)]]  # fmt: skip
    k.add("limuzyna_nitki", f.gather([f.tube(q, 24, 6) for q in fork]), dark, wire)

    # wheels
    for i, (x, s) in enumerate(((FRONT, -1), (REAR, -1), (FRONT, 1), (REAR, 1))):
        wheel = k.empty(f"limuzyna_kolo_{i}", root, (x, s * SIDE, R))
        k.add(f"limuzyna_opona_{i}", kola.tyre(R, WIDE, 40, 0.04, 0.0, 0.8, 40, 200), dark, wheel)  # fmt: skip
        plate = [m.disc(0.84 * R, WIDE + 0.06, 2), m.disc(0.36 * R, WIDE + 0.22, 2)]
        look = brown if x == FRONT else blue
        k.add(f"limuzyna_tarcza_{i}", f.gather(plate), look, wheel)
        nose = [f.ball((0.15, 0.2, 0.15), (0, s * (WIDE / 2 + 0.12), 0), 16, 20)]
        for a in np.linspace(0, f.TAU, 6, endpoint=False):
            nose.append(f.ball((0.05, 0.05, 0.05), (0.6 * R * np.cos(a), s * (WIDE / 2 + 0.05), 0.6 * R * np.sin(a)), 7, 9))  # fmt: skip
        k.add(f"limuzyna_piasta_{i}", f.gather(nose), trim, wheel)
    return root
