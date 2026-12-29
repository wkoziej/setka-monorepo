# ABOUTME: Armoured box on three thick ribbed legs with rows of rings; a hooded figure without a face stands in it.
# ABOUTME: The figure bends at nosiciel_jezdziec, its arms at the shoulders; each leg turns in its hip.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito e0c4a89433cf1f04_3.jpg: obłe pancerne pudło z czerwonymi tabliczkami, żebrowane nogi z pierścieniami, zakapturzona postać z wyciągniętymi rękami"
SIZE = (6.15, 4.15, 8.48)  # metres: x, y, z
PARTS = (
    "nosiciel_jezdziec", "nosiciel_reka_l", "nosiciel_reka_p", "nosiciel_noga_0", "nosiciel_noga_1",
    "nosiciel_noga_2", "nosiciel_kolano_2", "nosiciel_kabel",
)  # fmt: skip
SIDE = [(1.15, 0.0), (1.3, 0.5), (1.25, 1.6), (1.0, 2.35), (0.55, 2.62), (-0.35, 2.6), (-0.85, 2.2), (-1.15, 1.45), (-1.3, 0.8), (-1.2, 0.2), (-0.85, 0.0)]  # fmt: skip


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
        q = r * rng.uniform(0.7, 1.15)
        loop = f.tube(f.ring(q, q, 0.022, n=17), 20, 6, closed=True, hint=(0, 1, 0))
        loop = f.turned(loop, rng.uniform(-40, 40), 2)
        out.append(
            m.moved(
                loop,
                p[:3]
                + np.array(side) * (p[3] + 0.6 * q)
                + (0, rng.uniform(-0.25, 0.1), 0),
            )
        )
    return f.gather(out)


def flat(form, low):
    """The form with a flat sole at the height low."""
    form.verts[:, 2] = np.maximum(form.verts[:, 2], low)
    return form


def figure():
    root = k.empty("nosiciel")
    olive = m.rust(
        "nosiciel_pancerz", ("#3A3E30", "#666A54", "#929478"), "#5A4028", 0.22, 0.8
    )
    dark = m.rust(
        "nosiciel_ciemny", ("#17160F", "#34301F", "#565038"), "#5A4A20", 0.15, 1.2
    )
    wire = k.paint(
        "nosiciel_drut", ["#5C5E34", "#8E9058", "#B8B884"], rough=0.4, metal=0.3
    )
    red = d.carved(
        "nosiciel_tabliczka",
        ["#5A1C10", "#8E3820", "#B85838"],
        "#D88860",
        scale=5,
        depth=0.03,
    )
    body = k.empty("nosiciel_pudlo", root, (0, 0, 2.35), (0, 0, -24))
    long = 3.7
    shell = d.board(d.outline(SIDE, 200), -long / 2, long / 2, 0.12, (0, 1.2), 0.0)
    k.add("nosiciel_kadlub", f.turned(shell, 90, 2), olive, body)
    # in this turned box the viewer sees y = -profile x
    plates = [
        m.block(1.1, 0.1, 0.22, (0.1, -1.24, 1.0)),
        m.block(1.7, 0.1, 0.36, (0.1, -1.3, 0.35)),
    ]
    plates += [m.block(0.55, 0.1, 0.36, (x, -1.3, 0.72)) for x in (-1.45, 1.35)]
    k.add("nosiciel_tabliczki", f.gather(plates), red, body)
    trim = [
        f.tube([(-1.8, -1.3, 1.2, 0.03), (1.8, -1.3, 1.2, 0.03)], 6, 8),
        f.tube([(-1.8, -1.27, 0.2, 0.05), (1.8, -1.27, 0.2, 0.05)], 6, 8),
    ]
    mark = [
        (-0.75, -1.12, 1.75),
        (-0.45, -1.02, 2.0),
        (0.6, -1.02, 2.0),
        (0.45, -1.12, 1.72),
        (0.1, -1.18, 1.55),
        (-0.35, -1.18, 1.55),
        (-0.75, -1.12, 1.75),
    ]
    trim.append(f.tube([(*q, 0.022) for q in mark], 60, 6))
    k.add("nosiciel_listwy", f.gather(trim), dark, body)
    k.add(
        "nosiciel_otwory",
        f.gather([f.ball((0.17, 0.06, 0.06), (x, -1.0, 2.05)) for x in (-1.3, 1.25)]),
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
        m.block(2.6, 1.3, 0.16, (0.1, 0.1, 2.55), 0.94, 0.04, 0.04),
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
                m.moved(e, (x, -0.35, 2.78))
                for e, x in zip(edge, (-1.3, -0.65, 1.2, 1.5), strict=True)
            ]
        ),
        wire,
        body,
    )
    outline = [(-1.9, -y, w, 0.02) for y, w in SIDE[1:9]]
    k.add(
        "nosiciel_pierscienie_kadluba",
        rings(outline, (-1, 0, 0.2), 0.24, 0.13, 3),
        wire,
        body,
    )

    # legs: the third one has a drum in the hip and a knee
    legs = (
        (
            (-1.25, -0.5, 2.4),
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
        k.add(
            f"nosiciel_noga_{i}_rura",
            flat(m.ribbed(path, 6, 0.09, 40), -2.4),
            dark,
            leg,
        )
        loops = [rings(path, (s, 0, 0), 0.2, 0.13, 5 * i + s + 2) for s in (-1, 1)]
        k.add(f"nosiciel_noga_{i}_pierscienie", f.gather(loops), wire, leg)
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
        f.turned(m.disc(0.5, 0.3, 4), -24, 2, (-0.25, -0.75, -0.05)),
        dark,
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
    k.add("nosiciel_golen", flat(m.ribbed(path, 6, 0.09, 40), -2.2), dark, knee)
    k.add(
        "nosiciel_noga_2_pierscienie",
        f.gather([rings(path, (s, 0, 0), 0.2, 0.13, 20 + s) for s in (-1, 1)]),
        wire,
        knee,
    )

    rider = k.empty("nosiciel_jezdziec", body, (0.35, 0.1, 2.6), (0, 0, 24))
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
            (-0.24, -0.06, 1.88, 0.25),
            (-0.3, -0.08, 2.0, 0.17),
        ],
        50,
        32,
    )
    k.add("nosiciel_kaptur", hood, dark, rider)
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
