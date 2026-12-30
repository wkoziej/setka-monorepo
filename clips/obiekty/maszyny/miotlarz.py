# ABOUTME: Rusty barrel robot with a yellow armour, a round face plate and four legs that are huge brooms.
# ABOUTME: The body, the flat cap and its wire can move; each broom turns in the hip and bends at miotlarz_kolano and miotlarz_stopa.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kamien
import kit as k
import mechanika as m
import przegub

PATTERN = "itoito 32b7e943b302684c_2.jpg: rdzawa beczka z żółtym pancerzem, okrągła tarcza czołowa, cztery nogi-miotły, płaska czapka z falującym drutem"
SIZE = (7.04, 6.59, 9.39)  # metres: x, y, z
PARTS = (
    "miotlarz_korpus",
    "miotlarz_noga_0",
    "miotlarz_noga_1",
    "miotlarz_noga_2",
    "miotlarz_noga_3",
    *(f"miotlarz_{part}_{i}" for part in ("kolano", "stopa") for i in range(4)),
    "miotlarz_czapka",
    "miotlarz_drut",
)
HIGH = 4.5  # axis of the barrel
FACE = -2.2  # place of the face plate on the axis
ARMOUR = (  # section across the axis: distance to the viewer, height
    (-1.45, -0.7), (-1.8, 0.2), (-1.65, 1.1), (-1.0, 1.75), (-0.1, 2.0), (0.75, 1.8), (1.4, 1.2),
    (1.85, 0.35), (2.05, -0.45), (2.1, -0.88), (2.02, -0.97), (1.6, -0.97), (0.2, -0.95), (-1.0, -0.9),
)  # fmt: skip
HIPS = ((-2.45, -0.75, -1.0), (-1.75, 2.1, -0.7), (1.75, -1.1, -1.0), (1.4, 1.35, -1.0))
WIRE = ((0, 0, 0), (0.06, 0, 0.25), (0.35, 0, 0.42), (0.65, 0, 0.5), (0.95, 0, 0.95), (1.25, 0, 1.2), (1.45, 0, 1.75), (1.8, 0, 1.95), (1.95, 0, 2.2))  # fmt: skip

KNEE, SOLE, BOW = (
    0.47,
    0.9,
    0.05,
)  # joints of a broom, relative to its length; BOW: the knee lies a little to the front


def leg_of(i):
    """The bones of the leg i. along: negative is forward, where the face plate looks."""
    high = HIGH + HIPS[i][2]
    parts = tuple(f"miotlarz_{q}_{i}" for q in ("noga", "kolano", "stopa"))
    return przegub.Leg(parts, (-BOW, -KNEE * high), (BOW, (KNEE - SOLE) * high), axis=1)


def facing(form, y, w, x=FACE):
    """Puts a form that looks to the viewer (-y) on the face plate, at y and height w."""
    return f.turned(form, -90, 2, (x, y, w))


def on_armour(form, x, t, out=0.0):
    """Puts a form that looks to -y on the armour. t: place on the section, from 0 to 1."""
    line = 1.08 * d.outline(ARMOUR, 400)
    i = int(t * 400)
    way = line[(i + 6) % 400] - line[i - 6]
    normal = np.array((way[1], -way[0])) / np.linalg.norm(way)
    if normal @ line[i] < 0:
        normal = -normal
    a = -np.degrees(np.arctan2(normal[1], normal[0]))
    place = line[i] + out * normal
    return f.turned(form, a, 0, (x, -place[0], place[1]))


def broom(high, r, bare, seed):
    """Bundle of long sticks from the hip at the origin down to the ground. bare: free part of the rod."""
    rng = np.random.default_rng(seed)
    core = f.lathe([(-high + 0.15, 0.02), (-high + 0.16, 0.8 * r), (-0.55 * high, 0.5 * r), (-0.25 * high, 0.2), (-0.1, 0.16), (-0.05, 0.02)], 30, 24)  # fmt: skip
    out = [f.upright(core)]
    for i in range(190):
        a = rng.uniform(0, f.TAU)
        way = np.array((np.cos(a), np.sin(a)))
        top = -high * (bare + 0.42 * rng.random() ** 1.6)
        q = rng.uniform(0.82, 1.08)
        wide = lambda w, q=q: q * (0.2 + (r - 0.2) * (np.clip(-w / high, 0, 1)) ** 1.25)
        low = -high + 0.05 + 0.28 * rng.random() ** 2
        thick = rng.uniform(0.035, 0.075)
        path = []
        for w in np.linspace(top, low, 5):
            x, y = way * wide(w) + rng.normal(0, 0.025, 2)
            path.append((x, y, w, thick * rng.uniform(0.75, 1.2)))
        out.append(f.tube(path, 9, 6))
    return f.gather(out)


LEGS = [leg_of(i) for i in range(4)]


def figure():
    root = k.empty("miotlarz")
    # the barrel stands across, so the viewer sees the face plate and the long side
    stand = k.empty("miotlarz_stojak", root, (0, 0, 0), (0, 0, 44))
    brown = m.rust("miotlarz_rdza", ("#24140E", "#5C3020", "#8C5030"), "#A8683C", 0.35, 0.9)  # fmt: skip
    yellow = m.rust("miotlarz_pancerz", ("#4A2A18", "#8A5A30", "#C4A658"), "#7A4424", 0.5, 0.9)  # fmt: skip
    green = m.rust("miotlarz_zielen", ("#3E3E2C", "#6C7454", "#9A9A70"), "#8A4E28", 0.6, 1.8)  # fmt: skip
    black = k.paint("miotlarz_czern", ["#0A0808", "#18120F", "#2C221C"], rough=0.6)
    steel = k.paint("miotlarz_stal", ["#4A4640", "#8C8880", "#C8C4B4"], rough=0.35, metal=0.3, scale=2)  # fmt: skip
    straw = k.paint("miotlarz_miotla", ["#4A3018", "#74502E", "#9C7A48"], scale=3.0, wrinkles=0.8, rough=0.9, bands=0.7)  # fmt: skip
    body = k.empty("miotlarz_korpus", stand, (0, 0, HIGH))

    def add(name, forms, look, parent=body, loc=(0, 0, 0)):
        return k.add(f"miotlarz_{name}", kamien.cold(f.gather(forms)), look, parent, loc)  # fmt: skip

    lumps = lambda s, t: 0.02 * np.sin(9 * t + 4 * s) + 0.015 * np.sin(17 * t - 9 * s)
    drum = [(FACE, 0.02), (FACE, 1.35), (FACE + 0.1, 1.55), (-1.9, 1.66), (-1.2, 1.7), (1.5, 1.62), (1.9, 1.3), (1.95, 0.02)]  # fmt: skip
    add("beczka", [f.lathe(drum, 90, 96, relief=lumps)], brown)
    # dark ragged belly below the armour
    ragged = lambda s, t: 0.14 * np.sin(7 * s + 3 * np.sin(4 * t)) + 0.05 * np.sin(23 * s + 9 * t)  # fmt: skip
    under = np.array(
        [(-1.35, 0.02), (-1.3, 1.45), (-0.4, 1.55), (0.8, 1.5), (1.7, 1.0), (1.9, 0.02)]
    )
    belly = f.lathe(under, 90, 90, relief=ragged)  # fmt: skip
    umber = m.rust(
        "miotlarz_brzuch", ("#140C0A", "#38201A", "#5C3826"), "#7A4A2A", 0.3, 0.9
    )
    add("brzuch", [m.moved(belly, (0, -0.3, -0.85))], umber)
    rng = np.random.default_rng(3)
    x, side = rng.uniform(-1, 1.5, 90), rng.uniform(-0.6, 0.6, 90)
    r = np.interp(x, *under.T)  # the strands start inside the belly
    roots = np.stack([x, r * side - 0.3, -0.7 - r * np.sqrt(1 - side**2)], -1)  # fmt: skip
    add("fredzle", [m.drips(roots, 0.1, 0.5, 0.05, 2)], black)

    # armour
    plate = d.board(1.08 * d.outline(ARMOUR, 220), -1.0, 2.3, 0.16, (0.1, 0.4))
    add("pancerz", [f.turned(plate, -90, 2)], yellow)
    shelf = [m.moved(m.block(2.2, 0.7, 0.42, (0, 0, 0), 0.94, 0.05, 0.05), (0.25, -1.55, -1.5))]  # fmt: skip
    add("polka", shelf, green)
    panels = [
        on_armour(m.block(0.85, 0.16, 1.35, (0, 0, -0.68), 0.9), -0.2, 0.56),
        on_armour(m.block(0.75, 0.16, 0.95, (0, 0, -0.48), 0.9), 1.5, 0.54),
        on_armour(m.block(0.8, 0.12, 0.5, (0, 0, -0.25), 0.9), 0.75, 0.6),
        on_armour(m.block(1.1, 0.14, 1.0, (0, 0, -0.5), 0.9), 0.1, 0.12),
        on_armour(m.block(0.7, 0.14, 0.7, (0, 0, -0.35), 0.9), 1.4, 0.16),
    ]
    add("plyty", panels, green)
    holes = [on_armour(f.ball((a, 0.09, b)), x, t) for x, t, a, b in (
        (-0.4, 0.42, 0.14, 0.1), (0.35, 0.4, 0.14, 0.1), (1.0, 0.44, 0.17, 0.12), (1.6, 0.42, 0.1, 0.08), (0.1, 0.57, 0.1, 0.08),
        (1.6, 0.57, 0.1, 0.08), (-0.55, 0.36, 0.2, 0.08), (1.55, 0.36, 0.14, 0.07), (-0.6, 0.48, 0.07, 0.06), (0.4, 0.5, 0.06, 0.05),
        (-0.4, 0.2, 0.14, 0.1), (0.6, 0.22, 0.18, 0.12), (1.5, 0.08, 0.12, 0.09))]  # fmt: skip
    holes += [on_armour(m.block(0.5, 0.14, 0.32, (0, 0, -0.16)), 0.65, 0.49)]
    holes += [on_armour(m.block(0.75, 0.16, 0.12, (0, 0, -0.06)), 0.75, 0.57, 0.03)]
    add("otwory", holes, black)
    rims = [on_armour(f.tube(f.ring(a + 0.03, b + 0.03, 0.03, 0, 360, 30), 40, 8), x, t, 0.02)
            for x, t, a, b in ((-0.4, 0.42, 0.14, 0.1), (0.35, 0.4, 0.14, 0.1), (1.0, 0.44, 0.17, 0.12))]  # fmt: skip
    add("obrecze", rims, brown)

    # collar of plates between the face and the armour
    collar = []
    for a in np.arange(0, 360, 20):
        part = m.block(0.5, 0.36, 0.16, (0, 0, 1.68), 0.94, 0.03, 0.03)
        part = f.turned(part, 90, 2)
        collar.append(f.turned(part, a, 0, (-1.32, 0, 0)))
    add("kolnierz", collar, green)
    add("pierscien", [f.turned(f.tube(f.ring(1.72, 1.72, 0.09, 0, 360, 60), 90, 12), 90, 2, (q, 0, 0)) for q in (-1.62, -1.03)], black)  # fmt: skip

    # face plate: large eye of rings, small dials
    add("tarcza", [facing(m.disc(0.78, 0.3, 4), 0.35, 0.55), facing(m.disc(0.3, 0.2, 2), 1.05, -0.3), facing(m.disc(0.24, 0.2, 2), -0.8, 0.1),
                   facing(m.disc(0.15, 0.2, 1), -0.35, -0.02), facing(m.disc(0.16, 0.2, 1), -0.75, 0.75)], brown)  # fmt: skip
    add("oko", [facing(m.disc(0.42, 0.42, 3), 0.35, 0.55)], green)  # fmt: skip
    add(
        "zrenica",
        [
            facing(m.disc(0.13, 0.1, 1), 0.35, 0.55, FACE - 0.23),
            facing(m.disc(0.14, 0.1, 1), 1.05, -0.3, FACE - 0.1),
            facing(m.disc(0.1, 0.1, 1), -0.8, 0.1, FACE - 0.1),
            facing(m.disc(0.07, 0.1, 1), -0.75, 0.75, FACE - 0.1),
        ],
        black,
    )
    # cowl over the front hip
    x, y, w = HIPS[0]
    cowl = f.tube([(x - 0.12, y + 0.8 * np.cos(a), w + 0.05 + 0.66 * np.sin(a), 0.09) for a in np.radians(np.linspace(-45, 225, 24))], 60, 14)  # fmt: skip
    add("oslona", [cowl, m.moved(cowl, (0.18, 0, 0.04))], brown)
    add("gniazdo", [facing(m.disc(0.72, 0.6, 2), y, w, x + 0.18), f.ball((0.4, 0.45, 0.4), (x, y, w))], black)  # fmt: skip
    # side drum that carries the left leg
    x, y, w = HIPS[1]
    add("bark", [facing(m.disc(0.5, 1.0, 3), y, w + 0.12, x - 0.05), f.tube([(x, 1.2, w, 0.4), (x, y, w, 0.36)], 10, 20)], black)  # fmt: skip
    add("os", [f.ball(0.42, (px, py, pw)) for px, py, pw in HIPS[2:]], black)

    for i, (hip, r) in enumerate(zip(HIPS, (1.15, 1.05, 1.15, 1.05), strict=True)):
        high = HIGH + hip[2]
        leg = k.empty(f"miotlarz_noga_{i}", body, hip)
        knee = k.empty(f"miotlarz_kolano_{i}", leg, (-BOW, 0, -KNEE * high))
        sole = k.empty(f"miotlarz_stopa_{i}", knee, (BOW, 0, (KNEE - SOLE) * high))
        bundle = broom(high, r, 0.12 if i else 0.17, 20 + i)
        down = -bundle.verts[:, 2] / high
        straws = add(f"miotla_{i}", [bundle], straw, leg)
        on_ground = down > SOLE
        przegub.hook(
            straws, knee, przegub.between(down, KNEE - 0.2, KNEE + 0.2) * ~on_ground
        )
        przegub.hook(straws, sole, on_ground)
        thick, n = (0.075, 6) if i else (0.11, 8)
        rods = [f.tube([(0.16 * np.cos(a), 0.16 * np.sin(a), -0.05, thick), (0.27 * np.cos(a), 0.27 * np.sin(a), -0.32 * high, 0.8 * thick)], 6, 10) for a in np.arange(n) * f.TAU / n]  # fmt: skip
        add(f"pret_{i}", rods, steel, leg)

    cap = k.empty("miotlarz_czapka", body, (0.45, 0, 2.1))
    add("czapka_spod", [m.block(2.0, 1.4, 0.45, (0, 0, -0.4), 1, 0.03, 0.03), m.block(2.3, 1.7, 0.1, (0, 0, 0.0), 1, 0.03, 0.03), m.block(1.9, 1.35, 0.1, (0, 0, 0.12), 1, 0.03, 0.03)], black, cap)  # fmt: skip
    top = f.lathe([(0.2, 0.02), (0.2, 0.8), (0.24, 0.86), (0.54, 0.85), (0.58, 0.78), (0.58, 0.02)], 40, 60, relief=lumps)  # fmt: skip
    add("czapka_krag", [f.upright(top)], green, cap)
    wire = k.empty("miotlarz_drut", cap, (0.1, 0, 0.54), (0, 0, -44))
    add("drut_linia", [f.tube([(*q, 0.035 - 0.0025 * i) for i, q in enumerate(WIRE)], 70, 8)], black, wire)  # fmt: skip
    return root
