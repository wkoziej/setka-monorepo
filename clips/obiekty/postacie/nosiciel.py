# ABOUTME: Armoured box on three thick ribbed legs with rows of rings; a hooded figure with two amber eyes stands in it.
# ABOUTME: The figure bends at nosiciel_jezdziec, its arms at the shoulders; each leg turns in its hip, knee and foot.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m
import przegub
import zielnik as z

PATTERN = "itoito e0c4a89433cf1f04_3.jpg: obłe pancerne pudło z czerwonymi tabliczkami, żebrowane nogi z pierścieniami, zakapturzona postać z wyciągniętymi rękami"
SIZE = (6.24, 4.39, 8.24)  # metres: x, y, z
PARTS = (
    "nosiciel_jezdziec", "nosiciel_reka_l", "nosiciel_reka_p", "nosiciel_noga_0", "nosiciel_noga_1",
    "nosiciel_noga_2", "nosiciel_kolano_0", "nosiciel_kolano_1", "nosiciel_kolano_2",
    "nosiciel_stopa_0", "nosiciel_stopa_1", "nosiciel_stopa_2", "nosiciel_kabel",
)  # fmt: skip
SIDE = [(1.1, 0.0), (1.3, 0.4), (1.3, 0.95), (1.16, 1.5), (0.88, 1.96), (0.45, 2.26), (-0.05, 2.36), (-0.55, 2.2), (-0.95, 1.8), (-1.2, 1.25), (-1.3, 0.7), (-1.2, 0.2), (-0.85, 0.0)]  # fmt: skip

# height of the hip above the knee and of the knee above the foot; BOW: the knee lies a little to the front
BONES, BOW = ((1.05, 0.95), (1.05, 0.95), (1.55, 1.8)), 0.05
LEGS = [
    przegub.Leg(tuple(f"nosiciel_{q}_{i}" for q in ("noga", "kolano", "stopa")), (-bow, -a), (bow, -b))
    for i, ((a, b), bow) in enumerate(zip(BONES, (BOW, BOW, 0), strict=True))
]  # fmt: skip
AROUND = (
    (-1, 0, 0),
    (1, 0, 0),
    (-0.75, -0.65, 0),
    (0.75, -0.65, 0),
)  # the sides of a leg that carry rings


def front(w):
    """y of the front of the hull at the height w."""
    return -np.interp(w, [q[1] for q in SIDE[:7]], [q[0] for q in SIDE[:7]]) - 0.01


def rings(line, side, step, r, seed=0):
    """Loops of wire that stand on a line of (x, y, z, radius of the limb), on the given side."""
    rng = np.random.default_rng(seed)
    path = f.curve(line, 200)
    way = np.concatenate(
        [[0], np.cumsum(np.linalg.norm(np.diff(path[:, :3], axis=0), axis=1))]
    )
    out = []
    for at in np.arange(0.5 * step, way[-1], step):
        p = np.array([np.interp(at, way, path[:, i]) for i in range(4)])
        q = r * rng.uniform(0.6, 1.3)
        loop = f.tube(f.ring(q, q, 0.022, n=17), 20, 6, closed=True, hint=(0, 1, 0))
        loop = f.turned(loop, rng.uniform(-85, 85), 2)
        out.append(
            m.moved(
                loop,
                p[:3]
                + np.array(side) * (p[3] + 0.35 * q)
                + (0, rng.uniform(-0.15, 0.15), 0),
            )
        )
    return f.gather(out)


def bend_leg(i, forms, leg):
    """Knee and foot of the straight leg i: hooks bend its meshes."""
    a, b = BONES[i]
    knee = k.empty(f"nosiciel_kolano_{i}", leg, (0, -BOW, -a))
    foot = k.empty(f"nosiciel_stopa_{i}", knee, (0, BOW, -b))
    for form in forms:
        low = -k.places(form)[:, 2]
        sole = low > a + b
        przegub.hook(form, knee, przegub.between(low, a - 0.4, a + 0.4) * ~sole)
        przegub.hook(form, foot, sole)


def flat(form, low):
    """The form with a flat sole at the height low."""
    form.verts[:, 2] = np.maximum(form.verts[:, 2], low)
    return form


def face(rider, dark):
    """Dark slot of a visor in the front of the hood (-x), two eyes in it and a peak above them."""
    middle, r, w = (-0.165, -0.035), 0.265, 1.69

    def spot(angle, out=0.0, up=0.0):
        a = np.radians(angle)
        x, y = middle[0] - (r + out) * np.cos(a), middle[1] + (r + out) * np.sin(a)
        return x, y, w + up

    ends = [(q, 0.02 if abs(q) > 70 else 0.095) for q in range(-75, 76, 15)]
    slot = f.tube([(*spot(q, -0.045), thick) for q, thick in ends], 60, 16)
    black = k.paint("nosiciel_wizjer", ["#040403", "#080806"], rough=0.9)
    k.add("nosiciel_wizjer", slot, black, rider)
    eyes = [
        f.turned(f.ball((0.04, 0.065, 0.065)), -q, 2, spot(q, 0.03)) for q in (-23, 23)
    ]
    k.add(
        "nosiciel_oczy", f.gather(eyes), z.light("nosiciel_oczy", "#FF8418", 1.5), rider
    )
    # the peak is a crescent: it goes round the hood and is widest in front
    turns = np.radians(np.linspace(-105, 105, 40))
    rim = 0.2 + 0.28 * np.cos(turns / 1.17)
    edge = [(-q * np.cos(a), q * np.sin(a)) for q, a in zip(rim, turns, strict=True)]
    peak = d.board(d.outline(edge, 160), -0.025, 0.025, 0.02, (0, 0), 0.0)
    peak = f.turned(f.turned(peak, 90, 0), -15, 1, (-0.2, -0.045, 1.88))
    k.add("nosiciel_daszek", peak, dark, rider)


def figure():
    root = k.empty("nosiciel")
    olive = m.rust(
        "nosiciel_pancerz", ("#3A3E30", "#666A54", "#929478"), "#5A4028", 0.22, 0.8
    )
    dark = m.rust(
        "nosiciel_ciemny", ("#17160F", "#34301F", "#565038"), "#5A4A20", 0.15, 1.2
    )
    wire = k.paint(
        "nosiciel_drut", ["#33361E", "#62663E", "#8E9266"], rough=0.4, metal=0.3
    )
    red = d.carved(
        "nosiciel_tabliczka",
        ["#3A100C", "#6A2418", "#8E3C28"],
        "#B06A48",
        scale=5,
        depth=0.03,
    )
    body = k.empty("nosiciel_pudlo", root, (0, 0, 2.35), (0, 0, -24))
    long = 4.1
    shell = d.board(d.outline(SIDE, 200), -long / 2, long / 2, 0.12, (0, 1.2), 0.0)
    k.add("nosiciel_kadlub", f.turned(shell, 90, 2), olive, body)
    # in this turned box the viewer sees y = -profile x
    signs = [
        (1.2, 0.24, 0.1, 0.98),
        (1.8, 0.38, 0.1, 0.34),
        (0.6, 0.36, -1.55, 0.66),
        (0.6, 0.36, 1.5, 0.66),
    ]
    plates = [
        m.block(a, 0.08, b, (x, -1.3, w), 1.0, 0.02, 0.02) for a, b, x, w in signs
    ]
    frames = [
        m.block(a + 0.12, 0.08, b + 0.12, (x, -1.27, w - 0.06), 1.0, 0.02, 0.02)
        for a, b, x, w in signs
    ]
    k.add("nosiciel_ramki", f.gather(frames), dark, body)

    k.add("nosiciel_tabliczki", f.gather(plates), red, body)
    trim = [
        f.tube([(-1.95, front(1.3), 1.3, 0.03), (1.95, front(1.3), 1.3, 0.03)], 6, 8),
        f.tube([(-1.95, front(0.2), 0.2, 0.05), (1.95, front(0.2), 0.2, 0.05)], 6, 8),
    ]
    mark = [
        (-0.75, 1.72),
        (-0.45, 1.92),
        (0.6, 1.92),
        (0.45, 1.7),
        (0.1, 1.52),
        (-0.35, 1.52),
        (-0.75, 1.72),
    ]
    trim.append(f.tube([(x, front(w), w, 0.025) for x, w in mark], 60, 6))
    k.add("nosiciel_listwy", f.gather(trim), dark, body)
    k.add(
        "nosiciel_otwory",
        f.gather(
            [f.ball((0.17, 0.07, 0.07), (x, front(1.85), 1.85)) for x in (-1.3, 1.25)]
        ),
        dark,
        body,
    )
    k.add(
        "nosiciel_podwozie",
        m.block(3.5, 2.0, 0.4, (0, 0, -0.2), 1.0, 0.08, 0.1),
        dark,
        body,
    )
    k.add(
        "nosiciel_wlaz",
        m.block(2.6, 1.3, 0.16, (0.1, 0.05, 2.24), 0.94, 0.04, 0.04),
        olive,
        body,
    )
    edge = [
        f.tube(f.ring(q, q, 0.03, n=21), 24, 6, closed=True, hint=(0, 1, 0))
        for q in (0.16, 0.2, 0.17, 0.2)
    ]
    k.add(
        "nosiciel_ucha",
        f.gather(
            [
                m.moved(e, (x, -0.35, 2.42))
                for e, x in zip(edge, (-1.3, -0.65, 1.2, 1.5), strict=True)
            ]
        ),
        wire,
        body,
    )
    outlines = [[(x, -y, w, 0.02) for y, w in SIDE[1:11]] for x in (-2.02, 2.02)]
    k.add(
        "nosiciel_pierscienie_kadluba",
        f.gather(
            [
                rings(q, (way, 0, 0.1), 0.085, 0.12, 3 + way)
                for q, way in zip(outlines, (-1, 1), strict=True)
            ]
        ),
        wire,
        body,
    )

    # legs: the third one has a drum in the hip and a knee
    legs = (
        (
            (-1.25, 0.2, 2.4),
            [
                (0, 0, 0, 0.55),
                (-0.05, 0, -1.0, 0.5),
                (0, 0, -1.9, 0.52),
                (-0.1, 0, -2.36, 0.6),
            ],
        ),
        (
            (1.0, -0.6, 2.4),
            [
                (0, 0, 0.2, 0.6),
                (0.15, 0, -0.9, 0.52),
                (0.05, 0, -1.8, 0.5),
                (0.1, 0, -2.36, 0.62),
            ],
        ),
    )
    for i, (hip, path) in enumerate(legs):
        leg = k.empty(f"nosiciel_noga_{i}", root, hip)
        hose = k.add(
            f"nosiciel_noga_{i}_rura",
            flat(m.ribbed(path, 6, 0.09, 40), -2.4),
            dark,
            leg,
        )
        loops = [rings(path, way, 0.1, 0.12, 9 * i + j) for j, way in enumerate(AROUND)]
        loops = k.add(f"nosiciel_noga_{i}_pierscienie", f.gather(loops), wire, leg)
        bend_leg(i, (hose, loops), leg)
    leg = k.empty("nosiciel_noga_2", root, (1.95, 0.2, 3.75))
    drum = f.lathe(
        [
            (-0.7, 0.02),
            (-0.68, 0.7),
            (-0.5, 0.78),
            (0.5, 0.78),
            (0.8, 0.6),
            (0.85, 0.02),
        ],
        90,
        56,
        relief=lambda s, t: 0.05 * np.sin(s * 34),
    )
    k.add("nosiciel_bark", f.turned(drum, -24, 2), dark, leg)
    k.add(
        "nosiciel_bark_tarcza",
        f.turned(m.disc(0.7, 0.3, 4), -24, 2, (-0.25, -0.72, -0.05)),
        dark,
        leg,
    )
    k.add(
        "nosiciel_bark_spirala",
        f.turned(d.coil(0.68, 0.055, 5), -24, 2, (-0.33, -0.92, -0.05)),
        olive,
        leg,
    )
    k.add(
        "nosiciel_udo",
        m.ribbed(
            [(0.4, 0, -0.2, 0.42), (0.7, 0, -0.9, 0.34), (0.8, 0, -1.4, 0.36)], 7, 0.13
        ),
        dark,
        leg,
    )
    knee = k.empty("nosiciel_kolano_2", leg, (0.85, 0, -1.55))
    k.add(
        "nosiciel_kolano_kula",
        f.gather([f.ball((0.6, 0.55, 0.42)), f.turned(m.disc(0.3, 1.2, 2), 10, 2)]),
        dark,
        knee,
    )
    path = [
        (0.05, 0, -0.1, 0.5),
        (0.15, 0, -0.9, 0.45),
        (-0.05, 0, -1.6, 0.48),
        (-0.15, 0, -2.16, 0.56),
    ]
    shin = k.add("nosiciel_golen", flat(m.ribbed(path, 6, 0.09, 40), -2.2), dark, knee)
    loops = k.add(
        "nosiciel_noga_2_pierscienie",
        f.gather([rings(path, way, 0.1, 0.12, 20 + j) for j, way in enumerate(AROUND)]),
        wire,
        knee,
    )
    foot = k.empty("nosiciel_stopa_2", knee, (-0.1, 0, -BONES[2][1]))
    for form in (shin, loops):
        przegub.hook(form, foot, -k.places(form)[:, 2] > BONES[2][1])

    rider = k.empty("nosiciel_jezdziec", body, (0.35, 0.05, 2.36), (0, 0, 24))
    robe = m.ribbed(
        [
            (0, 0, -0.1, 0.52),
            (0.02, 0, 0.35, 0.42),
            (0, 0.02, 0.85, 0.46),
            (0, 0.03, 1.2, 0.48),
            (-0.04, 0, 1.42, 0.24),
        ],
        9,
        0.05,
        44,
    )
    k.add("nosiciel_szata", robe, dark, rider)
    hood = f.tube(
        [
            (-0.04, 0.02, 1.3, 0.24),
            (-0.13, -0.02, 1.62, 0.27),
            (-0.21, -0.05, 1.88, 0.24),
            (-0.12, -0.03, 2.06, 0.14),
            (0.06, 0, 2.2, 0.04),
        ],
        50,
        32,
    )
    k.add("nosiciel_kaptur", hood, dark, rider)
    face(rider, dark)
    k.add(
        "nosiciel_plecak",
        m.block(0.34, 0.5, 0.75, (0.55, 0.15, 0.65), 0.9, 0.08, 0.08),
        dark,
        rider,
    )
    for side, y, turn in (("l", -0.35, 0), ("p", 0.3, 14)):
        arm = k.empty(f"nosiciel_reka_{side}", rider, (-0.1, y, 1.18), (0, 0, turn))
        path = [
            (0.05, 0, 0, 0.23),
            (0.05, -0.12, -0.35, 0.16),
            (-0.35, -0.2, -0.5, 0.13),
            (-0.8, -0.16, -0.46, 0.1),
        ]
        k.add(f"nosiciel_rekaw_{side}", m.ribbed(path, 8, 0.07, 24), dark, arm)
        palm = f.turned(
            f.turned(m.hand(0.52, -0.35 if side == "l" else 0.3, 4), 95, 1),
            -8,
            2,
            (-0.8, -0.16, -0.44),
        )
        k.add(f"nosiciel_dlon_{side}", palm, dark, arm)
    cable = k.empty("nosiciel_kabel", rider, (0.62, 0.2, 1.3))
    rope = [
        (0, 0, 0),
        (0.02, 0, 0.5),
        (-0.15, 0, 1.0),
        (-0.5, 0, 1.45),
        (-0.75, 0, 1.85),
        (-0.85, 0, 2.1),
    ]
    k.add(
        "nosiciel_przewod",
        czesci.wire(rope, 0.02, 60, 7, relief=f.folds(9, 0.4, 2)),
        dark,
        cable,
    )
    return root
