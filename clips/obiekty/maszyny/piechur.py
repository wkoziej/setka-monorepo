# ABOUTME: Walker: a leaning green box with a grille, a ribbed cap, two bent ribbed legs and an organ on its back.
# ABOUTME: Cap, arms, legs, shins and feet turn in their joints; piechur_plecy carries the pipes and the hoses.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m
import przegub

PATTERN = "itoito d2dabdf528672b52_0.jpg: zielony korpus z kratą, karbowana czapa, spiralna tarcza barku, zgięte żebrowane nogi, rury jak organy na plecach, frędzle"
SIZE = (5.59, 3.91, 7.02)  # metres: x, y, z
PARTS = (
    "piechur_tulow", "piechur_czapa", "piechur_ramie_l", "piechur_ramie_p", "piechur_noga_l", "piechur_golen_l",
    "piechur_noga_p", "piechur_golen_p", "piechur_kostka_l", "piechur_kostka_p", "piechur_plecy",
)  # fmt: skip

ANKLE = (0.64, 0.95, -2.3)  # below the knee
LEGS = {q: przegub.Leg((f"piechur_noga_{q}", f"piechur_golen_{q}", f"piechur_kostka_{q}"), (-1.38, -0.35), ANKLE[1:]) for q in "lp"}  # fmt: skip


def figure():
    root = k.empty("piechur")
    green = m.rust(
        "piechur_blacha", ("#2C4238", "#4E6C5C", "#7C9686"), "#7A3C1E", 0.38, 1.0
    )
    dark = m.rust(
        "piechur_ciemny", ("#141815", "#2E3630", "#525A4E"), "#5C301A", 0.25, 1.4
    )
    skin = m.rust(
        "piechur_noga", ("#2A1C14", "#56402E", "#84705A"), "#44504A", 0.3, 1.3
    )
    brass = k.paint(
        "piechur_miedz", ["#4A2A18", "#8E5A34", "#BC8C5C"], rough=0.45, metal=0.2
    )
    body = k.empty("piechur_tulow", root, (-0.55, 0.1, 2.95), (-13, 0, -32))
    k.add(
        "piechur_skrzynia",
        m.block(2.1, 1.7, 2.5, (0, 0, 0), 0.72, 0.1, 0.12, 0.35),
        green,
        body,
    )
    front = k.empty("piechur_przod", body, (0, -0.86, 0.15), (-8, 0, 0))
    trim = [m.moved(m.grille(0.95, 0.95, 8, 0, 0.032, 6), (-0.02, 0, 0.7))]
    trim += [
        f.tube([(x, 0.01, 0.05, 0.022), (0.86 * x, 0.02, 1.75, 0.022)], 8, 8)
        for x in (-0.72, 0.68)
    ]
    trim += [
        f.tube([(-0.9, 0.01, 0.08, 0.022), (0.9, 0.01, 0.08, 0.022)], 8, 8),
        f.tube([(-0.72, 0.03, 1.72, 0.022), (0.72, 0.03, 1.72, 0.022)], 8, 8),
    ]
    k.add("piechur_krata", f.gather(trim), brass, front)
    bosses = [m.moved(d.dial(r, i), (x, -0.02, w)) for i, (x, w, r) in enumerate(((-0.1, 2.05, 0.2), (0.62, 0.35, 0.12), (0.6, 1.2, 0.1), (-0.72, 0.2, 0.08)))]  # fmt: skip
    k.add("piechur_guziki", f.gather(bosses), brass, front)
    k.add(
        "piechur_tabliczka",
        d.board(
            d.outline(
                [(-0.3, 1.45), (0.25, 1.45), (0.25, 1.56), (-0.3, 1.56)], 40, soft=False
            ),
            -0.04,
            0.05,
            0.02,
        ),
        brass,
        front,
    )

    cap = k.empty("piechur_czapa", body, (0, 0.35, 2.45), (6, 0, 0))
    rim = [(-0.05, 0.02), (-0.03, 0.8), (0.7, 0.78)]
    k.add(
        "piechur_czapa_dol",
        f.upright(f.lathe(rim, 90, 72, relief=lambda s, t: 0.05 * np.sin(48 * s))),
        dark,
        cap,
    )
    lid = [
        (0.62, 0.7),
        (0.64, 0.9),
        (0.9, 0.92),
        (0.96, 0.84),
        (1.12, 0.5),
        (1.2, 0.02),
    ]
    k.add(
        "piechur_wieko",
        f.upright(f.lathe(lid, 60, 80, relief=lambda s, t: 0.02 * np.sin(24 * t))),
        green,
        cap,
    )
    knobs = m.bolts(
        [
            (0.92 * np.cos(a), 0.92 * np.sin(a), 0.78)
            for a in np.linspace(0, f.TAU, 26, endpoint=False)
        ],
        0.06,
        "z",
    )
    k.add("piechur_czapa_nity", knobs, brass, cap)

    for side, way in (("l", -1), ("p", 1)):
        arm = k.empty(f"piechur_ramie_{side}", body, (0.95 * way, 0.15, 1.85))
        turn = f.turned(d.coil(0.62, 0.035, 5), 90 * way, 2, (0.2 * way, 0, 0))
        k.add(f"piechur_spirala_{side}", turn, brass, arm)
        k.add(
            f"piechur_bark_{side}",
            f.turned(m.disc(0.62, 0.3, 3), 90 * way, 2),
            dark,
            arm,
        )
        tube = [
            (0.35 * way, 0, 0, 0.17),
            (0.42 * way, -0.25, -0.5, 0.14),
            (0.4 * way, -0.55, -0.95, 0.15),
        ]
        k.add(
            f"piechur_ramie_{side}_rura",
            f.gather([f.ball(0.2, (0.33 * way, 0, 0)), f.tube(tube, 30, 16)]),
            green,
            arm,
        )
        cuff = m.ribbed(
            [(0.41 * way, -0.5, -0.88, 0.2), (0.38 * way, -0.78, -1.4, 0.17)], 5, 0.1
        )
        k.add(f"piechur_mankiet_{side}", cuff, dark, arm)
        fist = f.gather([f.ball((0.16, 0.2, 0.14), (0.37 * way, -0.86, -1.5))] + [m.ribbed([((0.27 + 0.07 * i) * way, -0.98, -1.44, 0.05), ((0.27 + 0.07 * i) * way, -1.1, -1.62, 0.04)], 8, 0.1, 8) for i in range(4)])  # fmt: skip
        k.add(f"piechur_piesc_{side}", fist, dark, arm)

    for side, hip, spread in (
        ("l", (-1.15, 0.1, 2.95), -0.5),
        ("p", (0.7, 0.25, 2.95), 0.0),
    ):
        leg = k.empty(f"piechur_noga_{side}", root, hip)
        thigh = m.ribbed(
            [
                (0, 0.1, -0.05, 0.5),
                (spread * 0.6 - 0.1, -0.75, -0.02, 0.58),
                (spread * 0.9 - 0.15, -1.4, -0.3, 0.56),
            ],
            7,
            0.1,
            44,
        )
        k.add(f"piechur_udo_{side}", thigh, skin, leg)
        knee = (spread * 0.9 - 0.15, -1.38, -0.35)
        shin = k.empty(f"piechur_golen_{side}", leg, knee)
        path = [
            (0, 0, 0.1, 0.64),
            (0.12, 0.25, -0.6, 0.56),
            (0.4, 0.65, -1.4, 0.43),
            (0.62, 0.95, -2.1, 0.34),
            (0.66, 0.95, -2.4, 0.36),
        ]
        k.add(f"piechur_golen_{side}_rura", m.ribbed(path, 6, 0.09, 44), skin, shin)
        line = f.curve(path, 60)
        plates = []
        for x, y, w, r in line[
            2:46:4
        ]:  # bands round the front of the knee and the shin
            a = np.linspace(-1.9, 1.9, 13)
            arc = np.stack(
                [
                    x + 1.04 * r * np.sin(a),
                    y - 1.04 * r * np.cos(a),
                    w + 0.12 * np.cos(a) - 0.05,
                    0.03 + 0.07 * np.cos(a / 1.25),
                ],
                -1,
            )
            plates.append(f.tube(arc, 40, 10))  # fmt: skip
        k.add(f"piechur_blachy_{side}", f.gather(plates), dark, shin)
        foot = [f.ball((0.42, 0.5, 0.2), (0.55, 0.7, -2.42))]
        foot += [m.ribbed([(0.55 + q, 0.5, -2.38, 0.13), (0.42 + 1.4 * q, 0.05, -2.42, 0.12), (0.3 + 1.7 * q, -0.3, -2.5, 0.07)], 7, 0.12, 14) for q in (-0.26, -0.08, 0.1, 0.27)]  # fmt: skip
        ankle = k.empty(f"piechur_kostka_{side}", shin, ANKLE)
        foot.append(f.ball(0.3, ANKLE))  # fills the joint when the foot turns
        k.add(f"piechur_stopa_{side}", m.moved(f.gather(foot), -np.array(ANKLE)), skin, ankle)  # fmt: skip

    back = k.empty("piechur_plecy", body, (0.55, 0.9, 0.1), (13, 0, 32))
    k.add(
        "piechur_silnik",
        m.block(1.5, 1.2, 2.3, (0.35, 0.2, 0.05), 0.85, 0.12, 0.2),
        dark,
        back,
    )
    pipes = [
        f.tube([(x, 0.1, 1.9, 0.045), (x, 0.1, 3.95, 0.045)], 6, 10)
        for x in np.linspace(-0.1, 0.55, 8)
    ]
    pipes += [
        f.tube([(x, 0.25, 1.0, 0.045), (x, 0.25, 3.95, 0.045)], 6, 10)
        for x in np.linspace(0.75, 1.2, 5)
    ]
    pipes.append(f.tube([(-0.45, 0.15, 3.95, 0.04), (1.6, 0.15, 3.98, 0.04)], 6, 8))
    pipes += [f.box((0.85, 0.2, 0.1), (0.22, 0.1, w)) for w in (1.95, 3.85)] + [
        f.box((0.6, 0.2, 0.1), (0.98, 0.25, w)) for w in (1.2, 2.5, 3.85)
    ]
    k.add("piechur_organy", f.gather(pipes), dark, back)
    hoses = [
        [
            (1.0, 0.1, 1.45, 0.16),
            (1.6, -0.1, 1.55, 0.18),
            (1.75, -0.2, 1.1, 0.15),
            (1.4, -0.2, 0.6, 0.14),
        ],
        [(1.0, 0.0, 0.1, 0.15), (1.7, -0.1, 0.05, 0.16), (2.1, -0.1, -0.1, 0.14)],
        [(1.2, 0.0, 0.7, 0.12), (1.9, 0.0, 0.75, 0.13), (2.2, 0, 0.65, 0.12)],
    ]
    k.add(
        "piechur_weze", f.gather([m.ribbed(q, 9, 0.13, 20) for q in hoses]), brass, back
    )
    k.add(
        "piechur_zawor",
        f.gather(
            [
                m.moved(m.disc(0.26, 0.4, 2), (1.5, -0.35, 1.6)),
                m.moved(m.disc(0.2, 0.5, 2), (1.95, -0.2, 1.65)),
            ]
        ),
        green,
        back,
    )
    wires = [[(1.55, 0.15, 3.98), (1.9, 0.1, 3.6), (2.0, 0.1, 3.1), (1.75, 0, 2.8), (1.8, 0, 2.2), (1.7, 0, 1.8)],
             [(2.1, 0, 0.7), (2.35, 0, 0.2), (2.1, -0.1, -0.4), (1.6, -0.1, -0.3)]]  # fmt: skip
    k.add(
        "piechur_druty",
        f.gather([czesci.wire(q, 0.022, 60, 7) for q in wires]),
        brass,
        back,
    )

    rng = np.random.default_rng(4)
    n = 240
    x = rng.uniform(-2.2, 1.5, n)
    roots = np.stack([x, rng.uniform(-0.5, 0.2, n), np.full(n, 0.03)], -1)
    ways = np.stack(
        [-0.35 + 0.12 * x + rng.normal(0, 0.05, n), -np.ones(n), np.zeros(n)], -1
    )
    k.add(
        "piechur_fredzle",
        czesci.hairs(
            roots, ways, rng.uniform(0.7, 1.5, n), 0.03, (0, 0, 0), 0.03, 8, 5, 2
        ),
        brass,
        root,
    )
    return root
