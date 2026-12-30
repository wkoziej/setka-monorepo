# ABOUTME: Headless giant: a carved box with round shoulders, hanging barrel arms and one leg that stands on a fist.
# ABOUTME: Parts are chained: arm -> forearm -> hand; each origin is in its joint. kolos_noga_tyl is the folded second leg, long enough to stand when its foot slides out.
import zaplecze  # noqa: F401
import numpy as np

import deska as d
import forma as f
import kit as k
import mechanika as m
import przegub

PATTERN = "itoito a1ce3d531dfd1907_1.jpg: skrzynia bez głowy z kratą, kuliste barki, żebrowane stawy, beczkowate przedramiona, noga na pięści"
SIZE = (6.09, 4.27, 7.17)  # metres: x, y, z
PARTS = (
    "kolos_tulow", "kolos_ramie_l", "kolos_przedramie_l", "kolos_dlon_l",
    "kolos_ramie_p", "kolos_przedramie_p", "kolos_dlon_p", "kolos_noga", "kolos_golen", "kolos_piesc", "kolos_noga_tyl", "kolos_golen_tyl_kolano", "kolos_stopa_tyl_kostka",
)  # fmt: skip

FOLDED = (28, -4, 0)  # turn of the second leg at rest
SLIDE = 1.16  # how far its foot slides out of the shin, so that it stands on the ground: loc (0, 0, -SLIDE)
LEGS = {
    "przod": przegub.Leg(("kolos_noga", "kolos_golen", "kolos_piesc"), (0, -0.85), (0, -2.1)),
    "tyl": przegub.Leg(
        ("kolos_noga_tyl", "kolos_golen_tyl_kolano", "kolos_stopa_tyl_kostka"), (0, -0.85), (0, -1.55 - SLIDE),
        base=tuple(-q for q in FOLDED),
    ),
}  # fmt: skip


def hoops(r, long):
    """Two metal bands round a barrel that hangs from the origin."""
    rings = [
        f.turned(
            f.tube(
                f.ring(0.93 * r, 0.93 * r, 0.055, n=33),
                60,
                8,
                closed=True,
                hint=(0, 1, 0),
            ),
            90,
            0,
            (0, 0, w),
        )
        for w in (-0.14 * long, -0.88 * long)
    ]
    return f.gather(rings)


def figure():
    root = k.empty("kolos")
    red = d.carved(
        "kolos_rzezba",
        ["#3A1C12", "#6E3420", "#985034"],
        "#94603E",
        scale=2.5,
        depth=0.05,
        wear="#4A463C",
    )
    dark = d.carved(
        "kolos_ciemny",
        ["#1E1C18", "#3C3830", "#5A5448"],
        "#8A7458",
        scale=2.8,
        depth=0.05,
        wear="#5C2C1A",
    )
    wood = k.paint("kolos_deski", ["#2A1610", "#64301C", "#96543A"], scale=1.4, wrinkles=1.0, patches=("#2C2A24", 0.4), rough=0.8)  # fmt: skip
    iron = m.rust("kolos_zelazo", ("#1E1C1A", "#3E3A34", "#625C50"), "#5E2C18", 0.3)
    brass = k.paint(
        "kolos_miedz", ["#5A3018", "#A0623A", "#C89468"], rough=0.45, metal=0.2
    )

    body = k.empty("kolos_tulow", root, (0.2, 0, 4.5), (0, 3, 20))
    k.add(
        "kolos_skrzynia",
        m.block(2.3, 1.9, 1.9, (0, 0, 0.25), 1.35, 0.05, 0.05, -0.25),
        iron,
        body,
    )
    k.add(
        "kolos_podwozie",
        m.block(2.1, 1.7, 0.6, (0, 0, -0.25), 1.12, 0.08, 0.2),
        red,
        body,
    )
    k.add(
        "kolos_wieko",
        m.block(3.2, 2.0, 0.14, (0, -0.22, 2.12), 1.0, 0.04, 0.03),
        red,
        body,
    )
    seams = [f.tube([(-1.2 - 0.12 * i, -0.98 - 0.08 * i, 0.55 + 0.55 * i, 0.025), (1.2 + 0.12 * i, -0.98 - 0.08 * i, 0.55 + 0.55 * i, 0.025)], 4, 8) for i in range(3)]  # fmt: skip
    seams.append(f.turned(m.grille(1.2, 0.62, 5, 0, 0.03, 7), 0, 0, (0.3, -1.12, 1.35)))
    seams.append(
        f.turned(m.grille(1.0, 0.2, 2, 0, 0.025, 0), 0, 0, (0.35, -1.17, 1.88))
    )
    seams.append(f.tube([(-0.3, -1.15, 1.6, 0.03), (-0.55, -1.18, 1.2, 0.03), (-0.75, -1.12, 0.7, 0.03), (-0.95, -1.08, 0.5, 0.03)], 30, 8))  # fmt: skip
    seams.append(f.tube([(0.3, 0, 2.2, 0.04), (0.3, 0, 2.7, 0.008)], 5, 8))
    k.add("kolos_okucia", f.gather(seams), brass, body)
    k.add(
        "kolos_sruby",
        m.bolts([(x, -0.95, 0.3) for x in np.linspace(-0.9, 0.9, 7)], 0.09),
        brass,
        body,
    )

    joints = {  # side: shoulder, elbow and wrist below it, turn of the arm
        "l": ((-1.75, -0.1, 1.45), (-0.85, -0.3, -1.55), (-0.25, -0.1, -2.0), 1),
        "p": ((1.75, 0.1, 1.05), (0.75, -0.1, -1.4), (0.2, -0.1, -1.95), -1),
    }
    for side, (place, elbow, wrist, way) in joints.items():
        arm = k.empty(f"kolos_ramie_{side}", body, place)
        big = 0.62 if side == "l" else 0.48
        k.add(
            f"kolos_bark_{side}", f.turned(m.disc(big, 0.75, 2), -20 * way, 2), red, arm
        )
        k.add(
            f"kolos_bark_kula_{side}",
            f.ball(0.92 * big, (0.1 * way, 0.25, 0.05)),
            iron,
            arm,
        )
        k.add(
            f"kolos_obojczyk_{side}",
            f.turned(m.disc(0.42, 0.6, 2), -30 * way, 2, (-0.72 * way, -0.15, -0.35)),
            red,
            arm,
        )
        k.add(
            f"kolos_klocek_{side}",
            m.block(0.62, 0.55, 0.55, (-1.05 * way, 0.05, -0.15), 1, 0.05, 0.05),
            dark,
            arm,
        )
        e = np.array(elbow)
        path = [
            (-0.6 * way, 0, -0.3, 0.3),
            (*(0.75 * e + (-0.1 * way, 0, 0.1)), 0.27),
            (*e, 0.3),
        ]
        k.add(f"kolos_harmonia_{side}", m.ribbed(path, 6, 0.14), iron, arm)
        fore = k.empty(f"kolos_przedramie_{side}", arm, elbow, (0, 6 * way, 0))
        k.add(
            f"kolos_beczka_{side}", m.barrel(0.5, 1.95, 13, 0.14, way + 3), wood, fore
        )
        k.add(f"kolos_obrecze_{side}", hoops(0.5, 1.95), iron, fore)
        palm = k.empty(
            f"kolos_dlon_{side}", fore, (0, 0, -2.1), (0, -6 * way, 25 * way)
        )
        k.add(
            f"kolos_nadgarstek_{side}",
            m.ribbed([(0, 0, 0.25, 0.22), (0, 0, -0.1, 0.2)], 8, 0.12),
            iron,
            palm,
        )
        k.add(f"kolos_reka_{side}", m.hand(0.95, 0.8, 3), dark, palm)

    leg = k.empty("kolos_noga", root, (0.0, -0.15, 4.4))
    k.add(
        "kolos_udo",
        m.ribbed(
            [(0, 0, 0.1, 0.42), (-0.05, 0, -0.5, 0.38), (-0.05, 0, -0.9, 0.4)], 6, 0.14
        ),
        iron,
        leg,
    )
    shin = k.empty("kolos_golen", leg, (-0.05, 0, -0.85))
    k.add("kolos_golen_beczka", m.barrel(0.58, 2.1, 15, 0.14, 9), wood, shin)
    k.add("kolos_golen_obrecze", hoops(0.58, 2.1), iron, shin)
    k.add(
        "kolos_golen_sruby",
        m.bolts([(-0.3, -0.52, -0.2), (0.25, -0.54, -0.2)], 0.1),
        brass,
        shin,
    )
    fist = k.empty("kolos_piesc", shin, (0.02, 0, -2.1))
    k.add(
        "kolos_kostka",
        m.ribbed([(0, 0, 0.1, 0.3), (0, 0, -0.45, 0.32)], 8, 0.13),
        iron,
        fist,
    )
    knuckles = [f.ball((0.52, 0.5, 0.5), (0, 0.05, -0.92))]
    for i, x in enumerate((-0.36, -0.12, 0.12, 0.35)):
        knuckles.append(m.ribbed([(x, -0.1, -0.5, 0.15), (1.1 * x, -0.5, -0.8, 0.16), (1.05 * x, -0.45, -1.2, 0.15), (x, -0.1, -1.3, 0.12)], 5, 0.08))  # fmt: skip
    knuckles.append(
        m.ribbed(
            [(0.4, -0.2, -0.8, 0.13), (0.7, -0.4, -1.1, 0.12), (0.6, -0.6, -1.3, 0.08)],
            5,
            0.08,
        )
    )
    k.add("kolos_kulak", f.gather(knuckles), red, fist)
    back = k.empty("kolos_noga_tyl", root, (0.5, 0.6, 4.4), FOLDED)
    k.add(
        "kolos_udo_tyl",
        m.ribbed([(0, 0, 0.1, 0.42), (0, 0, -0.9, 0.4)], 6, 0.14),
        iron,
        back,
    )
    shin = k.empty("kolos_golen_tyl_kolano", back, (0, 0, -0.85))
    foot = k.empty("kolos_stopa_tyl_kostka", shin, (0, 0, -1.55))
    k.add("kolos_kolano_tyl", f.ball(0.36, (0, 0, 0.02)), iron, shin)
    k.add(
        "kolos_golen_tyl",
        m.moved(m.barrel(0.5, 1.7, 11, 0.12, 4), (0, 0, 0.05)),
        dark,
        shin,
    )
    stump = [
        m.ribbed([(0, 0, 0.0, 0.3), (0, 0.05, -0.4, 0.26)], 8, 0.13),
        f.ball((0.34, 0.36, 0.28), (0, 0.08, -0.55)),
        # piston, hidden in the shin while the leg is folded
        m.ribbed([(0, 0, 1.4, 0.24), (0, 0, 0.0, 0.24)], 6, 0.08),
    ]
    k.add("kolos_stopa_tyl", f.gather(stump), iron, foot)
    return root
