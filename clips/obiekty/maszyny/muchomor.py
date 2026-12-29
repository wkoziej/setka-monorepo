# ABOUTME: Flat red and orange dome like a toadstool on four thick wheels, with turquoise spots, a blue eye box and a hatch.
# ABOUTME: Wheels turn round y (origin in the axle), the dome rocks on its base, the box moves out, the strands swing.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import kola
import mechanika as m
import zielnik as z

PATTERN = "itoito 61883bb9c421c27d_5.jpg: czerwono-pomarańczowa kopuła z turkusowymi łatami, jasny kołnierz z otworem, niebieska skrzynka z okiem, cztery grube czerwone koła, białe strzępy"
SIZE = (8.76, 7.83, 6.62)  # metres: x, y, z
PARTS = (
    "muchomor_kopula",
    "muchomor_skrzynka",
    "muchomor_strzepy",
    *(f"muchomor_kolo_{i}" for i in range(4)),
)
VIEW = 16
HALF = np.array((4.35, 3.75))  # half axes of the dome in the ground plane
BASE = 1.75  # the lowest point of the dome
BELT = 1.75  # height of its widest line above BASE
RISE = 2.95  # from the widest line to the top
WHEEL, WIDE = 1.35, 1.7


def skin(az, el):
    """Point of the dome above BASE and the direction out of it. az, el: degrees; az = -90 is the front."""
    a, e = np.radians(az), np.radians(el)
    axes = np.array((*HALF, RISE if el >= 0 else BELT))
    p = np.array((np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)))
    return axes * p + (0, 0, BELT), f.unit(p / axes)


def dome():
    a = np.radians(np.linspace(-90, 90, 25))
    up = np.where(a > 0, RISE, BELT)
    side = np.stack([up * np.sin(a), np.cos(a)], -1)
    lump = lambda s, t: 0.012 * np.sin(3 * t + 1.3 * s) + 0.01 * np.sin(5 * t - 2 * s)
    form = f.upright(f.lathe(side, 110, 130, relief=lump))
    form.verts = form.verts * (*HALF, 1) + (0, 0, BELT)
    return form


def on_skin(form, az, el, out=0.0, way=(0, 0, 1)):
    """Puts a flat form (its face is +z) on the dome. way: where its x axis points."""
    place, normal = skin(az, el)
    along = np.cross(way, normal) if abs(normal[2]) < 0.95 else np.array((1.0, 0, 0))
    return z.aim(form, place + out * normal, along, normal)


def torus(rx, ry, r):
    a = np.linspace(0, f.TAU, 41)
    path = np.stack([rx * np.cos(a), ry * np.sin(a), 0 * a, 0 * a + r], -1)
    return f.tube(path, 60, 8, closed=True)


def spots(rng):
    """Flat patches, rings and dark buttons, away from the box and from the hatch."""
    pale, rings, dark, done = [], ([], []), [], []
    while len(done) < 165:
        az, el = rng.uniform(-180, 180), rng.uniform(-42, 62)
        if rng.random() < 0.3:  # a dense group on the right of the hatch
            az, el = rng.normal(-40, 16), rng.normal(32, 13)
        place, _ = skin(az, el)
        r = 0.06 + 0.29 * rng.random() ** 1.5
        by_box = abs(az + 118) < 24 and -26 < el < 30
        by_hatch = np.linalg.norm(place - skin(-90, 66)[0]) < 1.35
        if by_box or by_hatch:
            continue
        if any(np.linalg.norm(place - q) < r + w + 0.05 for q, w in done):
            continue
        done.append((place, r))
        long = r * rng.uniform(0.45, 1.0)
        kind = rng.random()
        if kind < 0.6:
            pale.append(on_skin(f.ball((r, long, 0.05), steps=10, sides=18), az, el))
        else:
            rings[rng.integers(2)].append(on_skin(torus(r, long, 0.035), az, el, 0.02))
            dark.append(
                on_skin(f.ball((0.8 * r, 0.8 * long, 0.07), steps=10, sides=16), az, el)
            )
    return pale, rings, dark


def figure():
    root = k.empty("muchomor")
    rng = np.random.default_rng(43)
    red = m.rust(
        "muchomor_czerwien", ("#3C0E0E", "#7A2018", "#A83826"), "#2A1210", 0.45
    )
    skin_look = k.paint(
        "muchomor_skora", ["#8C2818", "#BC5422", "#C88830"], scale=0.55, wrinkles=0.5,
        patches=("#B42C1E", 0.4), low=("#8A1A18", BASE + 0.6, BASE + 4.0),
    )  # fmt: skip
    teal = m.rust("muchomor_laty", ("#3E7478", "#6CA8A8", "#A0C8BC"), "#4A5048", 0.25)
    pale = m.rust(
        "muchomor_kolnierz", ("#789C98", "#A8C8C0", "#D0DED0"), "#7A5A40", 0.25
    )
    dark = m.rust("muchomor_ciemny", ("#140C0C", "#2C1C18", "#4C3228"), "#5A2418", 0.3)
    rusty = m.rust("muchomor_rdza", ("#3A1C14", "#6A3420", "#8A4A2C"), "#1C100C", 0.4)
    brass = m.rust("muchomor_zolty", ("#8A5C1C", "#B8882C", "#D0A848"), "#6A3A18", 0.3)
    blue = m.rust("muchomor_blekit", ("#34587C", "#5C88AC", "#94B4C8"), "#4A4844", 0.2)
    bone = k.paint("muchomor_biel", ["#A8A898", "#CCCCBC", "#ECE8DC"], rough=0.8)
    pit = k.paint("muchomor_otwor", ["#080506", "#100A0A", "#1A100E"], rough=0.9)

    top = k.empty("muchomor_kopula", root, (0, 0, BASE))
    body = k.add("muchomor_skorupa", dome(), skin_look, top)
    tool = k.add(
        "muchomor_wnetrze",
        on_skin(f.ball((0.8, 0.58, 1.3)), -90, 66),
        pit,
        top,
    )
    k.cut(body, tool)
    ring = [
        (r * np.cos(a), 0.75 * r * np.sin(a), h)
        for r, h in (
            (1.2, -0.2),
            (1.17, 0.1),
            (0.86, 0.13),
            (0.76, 0.06),
            (0.75, -0.25),
        )
        for a in np.linspace(0, f.TAU, 72, endpoint=False)
    ]
    collar = f.Shape(np.array(ring), f.skin(5, 72)[:-2], np.zeros(360), np.zeros(360))
    k.add("muchomor_kolnierz", on_skin(collar, -90, 66, 0.02), pale, top)
    flat, rings, buttons = spots(rng)
    k.add("muchomor_laty", f.gather(flat), teal, top)
    k.add("muchomor_obrecze", f.gather(rings[0]), brass, top)
    k.add("muchomor_obrecze_ciemne", f.gather(rings[1]), dark, top)
    k.add("muchomor_guziki", f.gather(buttons), dark, top)

    # yellow field that follows the dome, and the box on it
    def field(u, v):
        az, el = -135 + 33 * u, -20 + 42 * v
        round_ = np.maximum(np.abs(2 * u - 1), np.abs(2 * v - 1))
        a, e = np.radians(az), np.radians(el)
        up = np.where(el >= 0, RISE, BELT)
        far = 1.018 - 0.04 * (round_ > 0.97)
        return (
            far * HALF[0] * np.cos(e) * np.cos(a),
            far * HALF[1] * np.cos(e) * np.sin(a),
            far * up * np.sin(e) + BELT,
        )

    k.add("muchomor_pole", z.sheet(field, 50, 50), brass, top)
    q = np.linspace(0, 1, 14)
    arc = 0.1 * np.stack(
        [
            1 - np.sin(np.linspace(0, np.pi / 2, 6)),
            1 - np.cos(np.linspace(0, np.pi / 2, 6)),
        ],
        -1,
    )
    corner = [(0.04, 0.08 + 0.78 * t) for t in q]  # up, over the top, down
    corner += [(0.04 + b, 0.96 - a) for a, b in arc]
    corner += [(0.14 + 0.72 * t, 0.96) for t in q[1:]]
    corner += [(0.96 - a, 0.96 - b) for a, b in arc]
    corner += [(0.96, 0.86 - 0.78 * t) for t in q]
    edge = [
        1.012 * np.array(field(np.array(u), np.array(v))) for u, v in corner]  # fmt: skip
    k.add("muchomor_ramka", f.tube([(*map(float, q), 0.045) for q in edge], 160, 8), dark, top)  # fmt: skip
    place, normal = skin(-121, 2)
    turn = np.degrees(np.arctan2(normal[1], normal[0])) + 90
    box = k.empty("muchomor_skrzynka", top, tuple(place), (0, 0, turn))
    k.add("muchomor_pudlo", m.block(1.15, 0.7, 1.35, (0, 0, -0.68), 0.96, 0.1, 0.12), blue, box)  # fmt: skip
    k.add(
        "muchomor_oprawa",
        f.turned(torus(0.29, 0.3, 0.07), 90, 0, (0, -0.37, 0)),
        pale,
        box,
    )
    k.add("muchomor_oko", f.ball((0.25, 0.16, 0.27), (0, -0.33, 0)), blue, box)
    k.add("muchomor_zrenica", f.ball((0.13, 0.09, 0.16), (0, -0.45, 0)), pit, box)

    # frame below the dome
    under = [f.ball((3.0, 1.7, 0.6), (0, 0, 1.75))]
    under += [f.tube([(x, -2.4, WHEEL, 0.24), (x, 2.4, WHEEL, 0.24)], 8, 16) for x in (-2.9, 2.9)]  # fmt: skip
    k.add("muchomor_rama", f.gather(under), dark, root)

    for i, (x, y) in enumerate(((-2.9, -3.0), (2.9, -3.0), (-2.9, 3.0), (2.9, 3.0))):
        wheel = k.empty(f"muchomor_kolo_{i}", root, (x, y, WHEEL))
        out = np.sign(y)
        k.add(
            f"muchomor_opona_{i}", kola.tyre(WHEEL, WIDE, 44, 0.05, 0, 0.72), red, wheel
        )
        k.add(
            f"muchomor_tarcza_{i}",
            kola.hub(0.76 * WHEEL, 0.86 * WIDE, 3, 0.18),
            rusty,
            wheel,
        )
        wires = [f.turned(torus(q, q, 0.03), 90, 0, (0, out * 0.4 * WIDE, 0)) for q in (0.62 * WHEEL, 0.74 * WHEEL)]  # fmt: skip
        k.add(f"muchomor_drut_{i}", f.gather(wires), pale, wheel)
        knobs = []
        for a in np.radians(rng.uniform(0, 360, 9)):
            knobs.append(f.ball((0.15, 0.12, 0.05), steps=8, sides=14))
            normal = np.array((np.cos(a), 0, np.sin(a)))
            knobs[-1] = z.aim(knobs[-1], 0.985 * WHEEL * normal + (0, rng.uniform(-0.5, 0.5), 0), (0, 1, 0), normal)  # fmt: skip
        k.add(f"muchomor_plamy_{i}", f.gather(knobs), teal, wheel)

    # pale strands on two rods between the front wheels
    rags = k.empty("muchomor_strzepy", root, (0.1, -2.95, 1.62))
    rods = [f.tube([(-1.0, 0, 0, 0.05), (1.05, 0.05, 0.05, 0.05)], 8, 8),
            f.tube([(-0.7, -0.12, 0.17, 0.045), (0.9, -0.1, 0.24, 0.045)], 8, 8)]  # fmt: skip
    rods += [
        f.tube([(x, 0, 0, 0.06), (0.8 * x, 1.6, 0.05, 0.06)], 8, 8)
        for x in (-0.9, 0.95)
    ]
    rods += [
        f.tube([(x, 0, 0, 0.045), (x, -0.11, w, 0.045)], 5, 8)
        for x, w in ((-0.62, 0.17), (0.8, 0.235))
    ]
    for x in np.linspace(-0.75, 0.85, 11):
        long = rng.uniform(0.65, 1.3)
        path = [(x + 0.06 * np.sin(5 * t + 9 * x), -0.07 + 0.05 * np.sin(7 * t + x), 0.05 - long * t, 0.06 - 0.03 * t) for t in np.linspace(0, 1, 7)]  # fmt: skip
        rods.append(f.tube(path, 24, 8))
    k.add("muchomor_wlokna", f.gather(rods), bone, rags)
    return root
