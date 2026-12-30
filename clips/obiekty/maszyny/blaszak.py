# ABOUTME: Sea-green tin robot: a cube with a mouth slot, a can for a head, thin arms and knees like pots.
# ABOUTME: Head, arms, hands, hips, knees and ankles have their origins in the joints; blaszak_linka is the cord in its right hand.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import mechanika as m
import przegub

PATTERN = "itoito e0c4a89433cf1f04_4.jpg: morski sześcian ze szczeliną, głowa jak puszka, cienkie łukowe ramiona, gruby rękaw, płaskie stopy, linka"
SIZE = (4.98, 3.38, 7.00)  # metres: x, y, z
PARTS = (
    "blaszak_tulow", "blaszak_glowa", "blaszak_ramie_l", "blaszak_dlon_l", "blaszak_ramie_p", "blaszak_dlon_p",
    "blaszak_rekaw", "blaszak_linka", "blaszak_biodro_l", "blaszak_golen_l", "blaszak_kostka_l",
    "blaszak_biodro_p", "blaszak_golen_p", "blaszak_kostka_p",
)  # fmt: skip

HIP, KNEE, ANKLE = 2.95, 2.15, 0.36  # heights of the joints; the hip lies in the belly
LEGS = {q: przegub.Leg(tuple(f"blaszak_{part}_{q}" for part in ("biodro", "golen", "kostka")), (0, KNEE - HIP), (0, ANKLE - KNEE)) for q in "lp"}  # fmt: skip


def figure():
    root = k.empty("blaszak")
    sea = m.rust(
        "blaszak_blacha", ("#35504A", "#5C827A", "#86AAA0"), "#7A3C1E", 0.24, 0.9
    )
    dark = m.rust("blaszak_ciemny", ("#1C2220", "#38443E", "#5A665C"), "#6A3218", 0.32)
    edge = k.paint(
        "blaszak_rdza", ["#34160E", "#6A3220", "#965A3A"], scale=2, wrinkles=0.8
    )
    body = k.empty("blaszak_tulow", root, (0, 0, 2.55), (0, 0, -28))
    k.add(
        "blaszak_szescian",
        m.block(2.5, 2.3, 2.1, (0, 0, 0.6), 1.02, 0.05, 0.05),
        sea,
        body,
    )
    belly = f.lathe(
        [(-0.75, 0.02), (-0.72, 0.85), (-0.35, 1.05), (0.1, 1.2), (0.12, 0.02)], 40, 48
    )
    k.add("blaszak_brzuch", f.upright(belly, (0, 0, 0.55)), dark, body)
    rng = np.random.default_rng(2)
    a = rng.uniform(0, f.TAU, 700)
    q = rng.uniform(0.5, 1.0, 700)
    roots = np.stack([q * np.cos(a), q * np.sin(a), -0.05 + 0.4 * (q - 0.5)], -1)
    k.add("blaszak_strzepy", m.drips(roots, 0.1, 0.45, 0.035, 3, 0.25), dark, body)
    ribs = [
        f.tube([(x, -1.16, 1.65, 0.035), (x, -1.17, 2.55, 0.035)], 8, 8)
        for x in np.linspace(-1.05, 1.05, 17)
    ]
    k.add("blaszak_zebra", f.gather(ribs), sea, body)
    lines = [
        ((-1.25, -1.15), (1.25, -1.15)),
        ((1.25, -1.15), (1.25, 1.15)),
        ((-1.25, -1.15), (-1.25, 1.15)),
    ]
    rims = [
        f.tube([(*p, w, 0.028), (*q, w, 0.028)], 20, 8, relief=f.folds(6, 0.3, 1))
        for p, q in lines
        for w in (0.62, 2.7)
    ]
    rims += [
        f.tube(
            [(x, -1.15, 0.62, 0.028), (x, -1.15, 2.7, 0.028)],
            20,
            8,
            relief=f.folds(6, 0.3, 2),
        )
        for x in (-1.25, 1.25)
    ]
    k.add("blaszak_krawedzie", f.gather(rims), edge, body)
    spots = np.stack(
        [rng.uniform(-1.1, 1.1, 18), np.full(18, -1.18), rng.uniform(1.1, 2.55, 18)], -1
    )
    k.add("blaszak_nity", m.bolts(spots, 0.03), edge, body)
    mouth = [
        f.box((1.3, 0.12, 0.2), (0, -1.17, 1.5)),
        f.box((0.62, 0.12, 0.26), (0, -1.16, 1.3)),
    ]
    k.add("blaszak_szczelina", f.gather(mouth), dark, body)
    k.add(
        "blaszak_warga",
        f.gather([f.box((1.45, 0.16, 0.05), (0, -1.2, w)) for w in (1.62, 1.39)]),
        sea,
        body,
    )
    lids = [m.moved(f.upright(f.lathe([(0, 0.3), (0.08, 0.28), (0.09, 0.02)], 10, 28)), (x, y, 2.7)) for x, y in ((-0.8, 0.5), (0.9, -0.6), (0.85, 0.6))]  # fmt: skip
    k.add("blaszak_pokrywki", f.gather(lids), dark, body)

    head = k.empty("blaszak_glowa", body, (0.05, 0, 2.72))
    k.add(
        "blaszak_szyja",
        m.ribbed([(0, 0, -0.05, 0.3), (0, 0, 0.5, 0.33)], 8, 0.12),
        dark,
        head,
    )
    can = [(0.38, 0.02), (0.4, 0.36), (0.55, 0.4), (0.6, 0.42), (0.62, 0.39), (1.45, 0.41), (1.55, 0.36), (1.58, 0.3), (1.63, 0.28), (1.64, 0.02)]  # fmt: skip
    k.add("blaszak_puszka", f.upright(f.lathe(can, 80, 56)), sea, head)
    face = [f.box((0.06, 0.06, 0.34), (-0.16, -0.4, 1.12)), f.box((0.16, 0.06, 0.05), (-0.1, -0.42, 0.96)), f.ball(0.035, (0.08, -0.41, 0.8))]  # fmt: skip
    k.add("blaszak_twarz", f.gather(face), edge, head)

    for side, way in (("l", -1), ("p", 1)):
        arm = k.empty(f"blaszak_ramie_{side}", body, (1.3 * way, 0.45, 2.2))
        k.add(
            f"blaszak_bark_{side}",
            f.turned(
                m.ribbed([(-0.1, 0, 0, 0.32), (0.3, 0, 0, 0.26)], 7, 0.1),
                0 if way > 0 else 180,
                2,
            ),
            dark,
            arm,
        )
        path = [
            (0.15, 0, 0.02, 0.17),
            (0.75, -0.05, -0.5, 0.17),
            (1.05, -0.1, -1.4, 0.16),
            (1.1, -0.12, -2.15, 0.15),
        ]
        path = [(x * way, *rest) for x, *rest in path]
        k.add(
            f"blaszak_rura_{side}",
            f.tube(path, 60, 20, relief=f.folds(1.5, 0.03, way + 2)),
            sea,
            arm,
        )
        palm = k.empty(
            f"blaszak_dlon_{side}", arm, (1.1 * way, -0.12, -2.15), (0, 0, 28)
        )
        k.add(
            f"blaszak_mankiet_{side}",
            m.ribbed([(0, 0, 0.15, 0.2), (0, 0, -0.15, 0.2)], 7, 0.14),
            dark,
            palm,
        )
        k.add(f"blaszak_reka_{side}", m.hand(0.85, 0.4, 5 + way), dark, palm)
    # the thick sleeve in front of the right shoulder
    sleeve = k.empty("blaszak_rekaw", body, (1.35, -0.6, 2.15))
    k.add(
        "blaszak_rekaw_bark",
        f.turned(m.disc(0.45, 0.5, 3), 90, 2, (0.05, 0, 0)),
        dark,
        sleeve,
    )
    k.add(
        "blaszak_rekaw_rura",
        m.ribbed(
            [(0.2, 0, 0, 0.24), (0.42, 0, -0.35, 0.22), (0.45, 0, -0.85, 0.22)], 3, 0.08
        ),
        sea,
        sleeve,
    )
    tube = (
        [(-0.7, 0.02), (-0.72, 0.3), (-0.8, 0.34), (-1.55, 0.34)]
        + [(-1.6 - 0.08 * i, 0.36 - 0.05 * (i % 2) - 0.008 * i) for i in range(8)]
        + [(-2.25, 0.26), (-2.27, 0.02)]
    )
    k.add(
        "blaszak_rekaw_puszka",
        f.turned(f.lathe(tube, 110, 48), -90, 1, (0.45, 0, 0)),
        sea,
        sleeve,
    )
    fingers = [
        f.tube(
            [
                (0.45 + x, -0.05, -2.2, 0.065),
                (0.45 + 1.1 * x, -0.12, -2.42, 0.06),
                (0.45 + x, 0.04, -2.58, 0.045),
            ],
            14,
            8,
        )
        for x in (-0.18, -0.06, 0.06, 0.18)
    ]
    k.add("blaszak_rekaw_palce", f.gather(fingers), dark, sleeve)

    for side, x, y in (("l", -0.8, -0.35), ("p", 0.95, 0.15)):
        pots = [
            f.ball((0.5, 0.5, 0.45), (x, y, 2.2)),
            f.upright(
                f.lathe(
                    [
                        (0.62, 0.02),
                        (0.65, 0.28),
                        (0.72, 0.37),
                        (1.35, 0.37),
                        (1.45, 0.3),
                        (1.48, 0.02),
                    ],
                    50,
                    40,
                ),
                (x, y, 0),
            ),
            m.ribbed([(x, y, 1.4, 0.24), (x, y, 1.95, 0.27)], 7, 0.12),
            m.ribbed([(x, y, 0.15, 0.24), (x, y, 0.7, 0.2)], 7, 0.12),
        ]
        hip = k.empty(f"blaszak_biodro_{side}", root, (0.7 * x, y, HIP))
        shin = k.empty(f"blaszak_golen_{side}", hip, (0.3 * x, 0, KNEE - HIP))
        ankle = k.empty(f"blaszak_kostka_{side}", shin, (0, 0, ANKLE - KNEE))
        thigh = m.ribbed([(0, 0, 0, 0.2), (0.3 * x, 0, KNEE - HIP, 0.24)], 7, 0.12)
        k.add(f"blaszak_udo_{side}", thigh, dark, hip)
        low = m.moved(f.gather(pots), (-x, -y, -KNEE))
        k.add(f"blaszak_noga_{side}", low, dark, shin)
        k.add(
            f"blaszak_kolano_{side}",
            m.block(0.72, 0.5, 0.62, (0, -0.32, 2.0 - KNEE), 0.95, 0.12, 0.1),
            sea,
            shin,
        )
        foot = f.lathe(
            [
                (0, 0.02),
                (0, 0.8),
                (0.08, 0.79),
                (0.1, 0.62),
                (0.26, 0.5),
                (0.42, 0.3),
                (0.44, 0.02),
            ],
            40,
            56,
            relief=lambda s, t: 0.012 * np.sin(9 * t),
        )
        k.add(
            f"blaszak_stopa_{side}",
            f.Shape(
                (g := f.upright(foot)).verts * (0.95, 1.15, 1) - (0, 0, ANKLE),
                g.faces,
                g.s,
                g.c,
            ),
            dark,
            ankle,
        )
    cord = k.empty("blaszak_linka", k.obj("blaszak_dlon_p"), (0.1, -0.1, -0.8))
    k.add(
        "blaszak_sznur",
        czesci.wire(
            [
                (0, 0, 0),
                (0.08, -0.05, -0.7),
                (0.0, -0.1, -1.35),
                (-0.3, -0.15, -1.66),
                (-0.45, -0.2, -1.68),
            ],
            0.028,
            60,
            8,
        ),
        edge,
        cord,
    )
    return root
