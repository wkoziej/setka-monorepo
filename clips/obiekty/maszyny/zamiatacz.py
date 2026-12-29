# ABOUTME: Rusty sweeper with goggle eyes on a box head, an ornate green chest plate, spring legs and a long broom.
# ABOUTME: zamiatacz_miotla swings from the shoulder; head, eyes, legs and the cable are separate parts.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 76b74ed764a21a5c_6.jpg: pudełkowa głowa z dwoma okularami, szyja z pierścieni, zielona ozdobna płyta, sprężynowe nogi, miotła, kabel"
SIZE = (7.55, 3.70, 7.10)  # metres: x, y, z
PARTS = ("zamiatacz_glowa", "zamiatacz_oko_l", "zamiatacz_oko_p", "zamiatacz_miotla", "zamiatacz_noga_l", "zamiatacz_noga_p", "zamiatacz_kabel")  # fmt: skip


def gear(r, deep, teeth):
    form = f.lathe(
        [(-deep / 2, 0.02), (-deep / 2, r), (deep / 2, r), (deep / 2, 0.02)],
        24,
        teeth * 8,
        relief=lambda s, t: 0.035 * np.sign(np.sin(teeth * t)),
    )
    return f.turned(form, 90, 2)


def figure():
    root = k.empty("zamiatacz")
    rust = m.rust(
        "zamiatacz_rdza", ("#3E2014", "#744028", "#A4684A"), "#3C3228", 0.35, 1.2
    )
    dark = m.rust(
        "zamiatacz_ciemny", ("#14100C", "#30261C", "#54442F"), "#5C301A", 0.3, 1.6
    )
    plate = d.carved(
        "zamiatacz_plyta",
        ["#22403C", "#44685F", "#7C9080"],
        "#8E7C58",
        "#2A1C10",
        scale=2.4,
        depth=0.05,
        wear="#6E4020",
    )
    copper = k.paint(
        "zamiatacz_miedz",
        ["#5A2C18", "#A05C3C", "#CC9068"],
        rough=0.35,
        coat=0.2,
        metal=0.2,
    )
    body = k.empty("zamiatacz_korpus", root, (0.3, 0, 1.25), (0, 0, -24))
    k.add(
        "zamiatacz_skrzynia",
        m.block(2.35, 1.7, 2.9, (0, 0, 0), 1.0, 0.07, 0.08),
        rust,
        body,
    )
    sheet = d.outline(
        [(-1.1, 0.12), (1.1, 0.12), (1.1, 2.8), (-1.1, 2.8)], 160, soft=False
    )
    k.add("zamiatacz_blacha", d.board(sheet, -0.95, -0.8, 0.04), plate, body)
    k.add(
        "zamiatacz_rama",
        f.tube(
            [(x, -0.96, w, 0.05) for x, w in sheet],
            200,
            10,
            closed=True,
            hint=(0, 1, 0),
        ),
        rust,
        body,
    )
    lines = [m.moved(m.grille(1.1, 1.3, 7, 0, 0.022, 9), (0, -0.98, 1.6))]
    lines += [
        m.moved(f.turned(d.coil(0.17, 0.02, 2.2), 90 * i, 1), (x, -0.98, w))
        for i, (x, w) in enumerate(
            ((-0.72, 0.36), (0.72, 0.36), (0.72, 2.55), (-0.72, 2.55))
        )
    ]
    k.add("zamiatacz_ornament", f.gather(lines), rust, body)
    studs = [(x, -0.97, w) for x in (-1.02, 1.02) for w in np.linspace(0.3, 2.6, 7)]
    k.add("zamiatacz_nity", m.bolts(studs, 0.05), copper, body)
    k.add(
        "zamiatacz_spod",
        f.gather(
            [
                f.tube([(x, y, 0.1, 0.07), (x, y, -0.22 - 0.1 * (i % 3), 0.06)], 5, 10)
                for i, (x, y) in enumerate(
                    (x, y) for x in np.linspace(-0.8, 0.8, 7) for y in (-0.5, 0.3)
                )
            ]
        ),
        dark,
        body,
    )

    neck = [
        f.tube(
            f.ring(0.95 - 0.03 * i, 0.95 - 0.03 * i, 0.08, n=33),
            60,
            10,
            closed=True,
            hint=(0, 1, 0),
        )
        for i in range(5)
    ]
    neck = [f.turned(q, 90, 0, (0, 0, 3.0 + 0.15 * i)) for i, q in enumerate(neck)]
    neck.append(f.tube([(0, 0, 2.8, 0.7), (0, 0, 3.75, 0.7)], 10, 32))
    k.add("zamiatacz_szyja", f.gather(neck), dark, body)
    head = k.empty("zamiatacz_glowa", body, (0, 0, 3.72))
    k.add(
        "zamiatacz_czaszka",
        m.block(2.05, 1.6, 1.75, (0, 0, 0.1), 1.03, 0.07, 0.1),
        rust,
        head,
    )
    k.add(
        "zamiatacz_kolnierz",
        m.block(2.2, 1.75, 0.2, (0, 0, 0.0), 1.0, 0.04, 0.03),
        rust,
        head,
    )
    k.add(
        "zamiatacz_nos",
        m.block(0.3, 0.2, 0.9, (0, -0.82, 0.25), 0.8, 0.04, 0.04),
        rust,
        head,
    )
    rails = [
        f.tube(
            [
                (-0.95, y, 1.82, 0.035),
                (-0.9, y, 2.05, 0.035),
                (0.9, y, 2.05, 0.035),
                (0.95, y, 1.82, 0.035),
            ],
            40,
            8,
        )
        for y in (-0.65, 0.6)
    ]
    rails.append(f.tube([(0, -0.65, 2.03, 0.035), (0.1, 0.6, 2.03, 0.035)], 6, 8))
    k.add("zamiatacz_porecz", f.gather(rails), dark, head)
    k.add(
        "zamiatacz_glowa_nity",
        m.bolts(
            [(x, -0.84, w) for x in (-0.9, 0.9) for w in (0.35, 1.0, 1.65)]
            + [(x, -0.9, 0.1) for x in np.linspace(-0.9, 0.9, 6)],
            0.055,
        ),
        copper,
        head,
    )
    for side, x, r in (("l", -0.6, 0.44), ("p", 0.62, 0.44)):
        eye = k.empty(f"zamiatacz_oko_{side}", head, (x, -0.78, 0.8))
        tube = [
            m.moved(
                m.ribbed([(0, 0.1, 0, r), (0, -0.32, 0, 0.95 * r)], 12, 0.05), (0, 0, 0)
            ),
            m.moved(gear(0.92 * r, 0.12, 18), (0, -0.62, 0)),
        ]
        k.add(f"zamiatacz_tubus_{side}", f.gather(tube), dark, eye)
        rims = [
            m.moved(
                f.tube(
                    f.ring(q * r, q * r, 0.03, n=33), 60, 8, closed=True, hint=(0, 1, 0)
                ),
                (0, -0.7, 0),
            )
            for q in (0.66, 0.84)
        ]
        k.add(f"zamiatacz_obrecz_{side}", f.gather(rims), copper, eye)
        k.add(
            f"zamiatacz_soczewka_{side}",
            f.ball((0.55 * r, 0.3 * r, 0.55 * r), (0, -0.7, 0)),
            copper,
            eye,
        )

    for side, way in (("l", -1), ("p", 1)):
        leg = k.empty(f"zamiatacz_noga_{side}", body, (1.7 * way, 0, 2.55))
        for i, y in enumerate((-0.42, 0.35)):
            pot = [
                (-0.35, 0.02),
                (-0.33, 0.24),
                (0.3, 0.25),
                (0.36, 0.2),
                (0.42, 0.24),
                (0.55, 0.2),
                (0.56, 0.02),
            ]
            k.add(
                f"zamiatacz_cylinder_{side}_{i}",
                f.upright(f.lathe(pot, 50, 28), (0.05 * way, y, 0)),
                rust,
                leg,
            )
            path = [
                (0.05 * way, y, -0.3, 0.17),
                (0.02 * way, y, -1.4, 0.16),
                (0.12 * way, y - 0.05, -2.6, 0.16),
                (0.3 * way, y - 0.2, -3.45, 0.18),
            ]
            k.add(
                f"zamiatacz_sprezyna_{side}_{i}",
                m.ribbed(path, 10, 0.16, 20),
                dark,
                leg,
            )
        rods = [
            f.tube([(-0.7 * way, y, 0.1, 0.06), (0, y, 0.1, 0.06)], 5, 10)
            for y in (-0.25, 0, 0.2)
        ]
        k.add(f"zamiatacz_lacznik_{side}", f.gather(rods), dark, leg)
        k.add(
            f"zamiatacz_beczka_{side}",
            f.turned(m.disc(0.46, 1.1, 3), 90 * way, 2, (-0.1 * way, 0, -2.05)),
            rust,
            leg,
        )
        foot = [
            m.block(*q, 0.94, 0.05, 0.08)
            for q in (
                (1.3, 1.4, 0.24, (0, 0, -3.72)),
                (1.1, 1.2, 0.24, (0, 0, -3.5)),
                (0.85, 0.95, 0.3, (0, 0, -3.28)),
            )
        ]
        rng = np.random.default_rng(way + 5)
        n = 260
        roots = np.stack(
            [
                rng.uniform(-0.6, 0.6, n),
                rng.uniform(-0.65, 0.6, n),
                rng.uniform(-3.62, -3.5, n),
            ],
            -1,
        )
        bristle = czesci.hairs(
            roots,
            np.stack(
                [1.2 * roots[:, 0], 1.2 * roots[:, 1] - 0.2, -np.full(n, 0.7)], -1
            ),
            0.27,
            0.045,
            (0, 0, -0.2),
            0.0,
            5,
            5,
            1,
        )
        bristle.verts[:, 2] = np.maximum(bristle.verts[:, 2], -3.78)
        k.add(f"zamiatacz_stopa_{side}", f.gather([*foot, bristle]), dark, leg)

    broom = k.empty("zamiatacz_miotla", root, (-0.45, -0.75, 4.35))
    grip = [
        (0.1, 0.1, 0.15, 0.13),
        (-0.25, -0.15, -0.25, 0.14),
        (-0.75, -0.35, -1.25, 0.13),
    ]
    k.add("zamiatacz_reka", m.ribbed(grip, 9, 0.12, 20), dark, broom)
    k.add(
        "zamiatacz_kij",
        f.tube(
            [
                (-0.7, -0.33, -1.15, 0.1),
                (-1.6, -0.75, -2.9, 0.1),
                (-1.95, -0.9, -3.75, 0.09),
            ],
            40,
            16,
        ),
        rust,
        broom,
    )
    k.add(
        "zamiatacz_przegub",
        f.gather(
            [
                f.ball(0.17, (-1.98, -0.92, -3.8)),
                m.moved(
                    m.ribbed([(-0.45, 0, 0, 0.09), (0.05, 0, 0.05, 0.09)], 8, 0.1),
                    (-2.0, -0.92, -3.95),
                ),
            ]
        ),
        rust,
        broom,
    )
    k.add(
        "zamiatacz_szczotka",
        m.block(1.75, 0.6, 0.13, (-2.35, -0.95, -4.12), 0.92, 0.04, 0.04),
        dark,
        broom,
    )
    rng = np.random.default_rng(1)
    n = 700
    roots = np.stack(
        [
            -2.35 + rng.uniform(-0.85, 0.85, n),
            -0.95 + rng.uniform(-0.3, 0.3, n),
            np.full(n, -4.1),
        ],
        -1,
    )
    ways = np.stack(
        [0.5 * (roots[:, 0] + 2.35), 0.8 * (roots[:, 1] + 0.95) - 0.15, -np.ones(n)], -1
    )
    straw = k.paint("zamiatacz_wlosie", ["#6E4818", "#AC7C34", "#DCB468"], rough=0.8)
    k.add(
        "zamiatacz_wlosie",
        czesci.hairs(roots, ways, 0.27, 0.018, (0, 0, 0), 0.05, 5, 4, 1),
        straw,
        broom,
    )
    cable = k.empty("zamiatacz_kabel", head, (0.9, 0.3, 0.1))
    path = [
        (0, 0, 0, 0.09),
        (0.7, 0.1, 0.0, 0.1),
        (1.15, 0.2, 0.7, 0.1),
        (1.6, 0.3, 1.45, 0.1),
        (2.5, 0.4, 1.8, 0.1),
    ]
    hoses = [
        m.ribbed(path, 9, 0.12, 18),
        m.ribbed(
            [(-0.05, -0.2, 0.75, 0.1), (0.5, -0.1, 0.72, 0.1), (1.1, 0.1, 0.62, 0.08)],
            9,
            0.12,
            18,
        ),
    ]
    k.add("zamiatacz_waz", f.gather(hoses), dark, cable)
    return root
