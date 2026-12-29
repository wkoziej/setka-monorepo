# ABOUTME: Picture 18: the green giant head with a mask and goggles, and the rust rider on its crown.
# ABOUTME: The head looks to -y; the rider is made in his own axes, where he looks to +x.
import numpy as np

import czesci as p
import glowa
import glowy
import rzezba as z
import forma as f
import kit as k


def head(parent=None):
    root = k.empty("green_head", parent)
    green = k.paint("g_skin", ["#141E1A", "#34483C", "#5A7460", "#84987A"], scale=1.0, ribs=0.45, rib_rate=70, bands=0.0, wrinkles=0.9, dark="#0A100E", rough=0.75, bump=0.7,
                    low=("#5E8A80", -3.1, -1.9))  # fmt: skip
    c = glowa.face(0.0185, heavy=0.5, neck=False, sad=0.04, wrinkles=0.8)
    big = z.Clay((-2.6, -1.9, -3.1), (2.6, 3.0, 1.4), 0.0185)
    at = np.rint((c.low - big.low) / 0.0185).astype(int)
    n = c.d.shape
    big.d[at[0] : at[0] + n[0], at[1] : at[1] + n[1], at[2] : at[2] + n[2]] = c.d
    big.add(
        z.limb(
            [
                (0, 0.28, -0.6, 0.5),
                (0, 0.32, -1.2, 0.52),
                (0, 0.45, -1.8, 0.85),
                (0, 0.6, -2.5, 1.55),
                (0, 0.7, -3.2, 2.3),
            ],
            9,
        ),
        0.25,
    )

    def cords(q):
        """Long folds that run down the neck like roots."""
        x, y, h = q.T
        a = np.arctan2(x, -(y - 0.35))
        deep = np.clip((-0.75 - h) / 0.6, 0, 1) * (
            0.034 + 0.04 * np.clip(-1.3 - h, 0, 1.5)
        )
        return deep * (
            np.sin(21 * a + 1.8 * np.sin(1.7 * h + 3 * a))
            + 0.6 * np.sin(47 * a + 2 * np.sin(2.6 * h))
        )

    big.carve(cords)
    form = big.shape()
    form.s = form.verts[:, 2] + 0.4 * form.verts[:, 1]
    k.add("g_face", form, green, root)

    def scalp(v, n):
        _, y, h = v.T
        return np.where(
            (y > -0.1) & (h > -0.7) & (h < 1.25) & ((y > 0.35) | (h > 0.55)), 1.0, 0.0
        )

    rng = np.random.default_rng(7)
    roots, ways = p.sow(form, 5200, scalp, 2)
    comb = np.stack(
        [
            0.0 * roots[:, 0],
            np.full(len(roots), 1.0),
            -0.35 - 0.7 * np.clip(roots[:, 1], 0, 1),
        ],
        -1,
    )
    hair = k.paint(
        "g_hair", ["#141A1C", "#3A4844", "#66786C", "#9AA288"], scale=2.5, rough=0.7
    )
    k.add(
        "g_hair",
        p.hairs(
            roots,
            0.42 * ways + comb + rng.normal(0, 0.1, ways.shape),
            rng.uniform(0.2, 0.55, len(roots)),
            0.013,
            (0, 0.0, -0.35),
            0.05,
            7,
        ),
        hair,
        root,
    )

    brass = k.paint("g_brass", glowy.GOLD, scale=2.5, rough=0.3, metal=0.5)
    glasses = k.empty("glasses", root, (0, -1.0, 0.02))
    metal = []
    for slot, s in ((0, 1), (1, -1)):
        x = 0.31 * s
        eye = k.empty(f"goggle_{slot}", glasses, (x, 0.0, 0), rot=(0, 0, 20 * s))
        glowy.lens(
            f"glass_{slot}",
            glowy.pane(0.265, 0.265, 0.05),
            eye,
            color="#0A0510",
            slot=slot,
        )
        k.add(
            f"goggle_rim_{slot}",
            f.gather(
                [
                    glowy.frame(glowy.outline(0.275, 0.275), 0.026),
                    glowy.frame(glowy.outline(0.3, 0.3), 0.02, 0.09),
                ]
            ),
            brass,
            eye,
        )
        out = 0.62 * s
        metal += [f.box((0.1, 0.16, 0.12), (out, 0.18, -0.03)), p.wire([(out, 0.15, 0.03), (out + 0.1 * s, 0.4, 0.05), (0.84 * s, 0.85, 0.0)], 0.03),
                  p.wire([(out, 0.1, -0.1), (out + 0.12 * s, 0.45, -0.12), (0.88 * s, 0.6, -0.32), (0.86 * s, 0.3, -0.46), (0.7 * s, -0.05, -0.5)], 0.024),
                  p.wire([(0.84 * s, 0.85, 0.0), (0.93 * s, 1.2, 0.12), (0.92 * s, 1.75, 0.1), (0.88 * s, 1.9, -0.05), (0.9 * s, 1.7, -0.22), (0.92 * s, 1.2, -0.2), (0.86 * s, 0.95, -0.1)], 0.024),
                  p.wire([(0.92 * s, 1.75, -0.02), (0.95 * s, 2.35, 0.0)], 0.035), p.wire([(0.5 * s, 0.02, 0.24), (0.6 * s, 0.05, 0.42), (0.55 * s, 0.0, 0.47)], 0.014)]  # fmt: skip
        spring = lambda s_, t: 0.3 * np.sign(np.sin(s_ * 70))
        metal.append(
            f.tube(
                [(0.8 * s, 0.35, -0.47, 0.035), (0.66 * s, 0.05, -0.5, 0.035)],
                60,
                10,
                relief=spring,
            )
        )
    metal.append(
        p.wire([(-0.08, -0.03, 0.06), (0, -0.07, 0.1), (0.08, -0.03, 0.06)], 0.026)
    )
    k.add("g_wires", f.gather(metal), brass, glasses)

    mask = k.empty("mask", root, (0, -0.72, -0.48), rot=(4, 0, 0))
    tin = k.paint(
        "g_mask",
        ["#1A2A26", "#3E5A50", "#6E8C7C"],
        scale=1.2,
        wrinkles=0.6,
        rough=0.45,
        coat=0.3,
    )
    can = f.lathe(
        [
            (-0.1, 0.44),
            (0.2, 0.5),
            (0.42, 0.52),
            (0.45, 0.56),
            (0.86, 0.57),
            (0.9, 0.53),
            (0.9, 0.5),
            (0.84, 0.48),
        ],
        120,
        90,
        hollow=True,
    )
    k.add("mask_can", f.turned(can, -90, 2), tin, mask)
    rims = [
        f.turned(
            f.tube(
                [
                    (q, *(r * np.array((np.cos(t), np.sin(t)))), 0.028)
                    for t in np.linspace(0, p.TAU, 50)
                ],
                200,
                12,
                closed=True,
            ),
            -90,
            2,
        )
        for q, r in ((0.45, 0.565), (0.89, 0.555))
    ]
    for s in (-1, 1):
        for h in (0.1, -0.12):
            rims.append(
                f.turned(f.shell(0.1, turns=4, growth=1.6), 90, 2, (0.56 * s, -0.3, h))
            )
    rims.append(
        p.wire(
            [
                (0.3, -0.85, -0.25),
                (0.34, -1.15, -0.28),
                (0.32, -1.3, -0.24),
                (0.36, -1.6, -0.3),
            ],
            0.032,
        )
    )
    k.add("mask_rims", f.gather(rims), brass, mask)
    # the grille: a plate full of holes in rings
    holes = []
    for i in range(1, 12):
        q = 0.04 * i
        for t in np.arange(0, p.TAU, 0.052 / q):
            holes.append(f.turned(f.lathe([(0, 0.013), (0.02, 0.014), (0.03, 0.02), (0.0, 0.021)], 8, 7, hollow=True), -90, 2,
                                  (q * np.cos(t + i), -0.84, q * np.sin(t + i))))  # fmt: skip
    k.add(
        "mask_grille",
        f.gather(holes),
        k.paint(
            "g_grille", ["#26342E", "#5E7466", "#9AAA94"], scale=4, rough=0.4, metal=0.3
        ),
        mask,
    )
    k.add(
        "mask_dark",
        f.turned(
            f.lathe([(0.8, 0), (0.8, 0.5), (0.81, 0.5), (0.81, 0)], 12, 60), -90, 2
        ),
        k.glass("mask_black", "#050807", 0.8),
        mask,
    )
    return root


SPINES = "r_spines"


def rider(parent=None):
    """The rider: 1.6 high, his seat at the origin."""
    root = k.empty("rust_rider", parent)
    knit = lambda s, t: (
        0.035 * np.sin(s * 95) * np.sign(np.sin(17 * t)) + 0.02 * np.sin(17 * t)
    )
    rust = k.paint(
        "r_knit",
        ["#1E0C08", "#4E2214", "#7E4026", "#A0623C"],
        scale=1.8,
        wrinkles=0.8,
        rough=0.9,
        sheen=0.2,
    )
    orange = k.paint(
        "r_cloth",
        ["#3A180A", "#7E3E16", "#AE6428", "#CC8644"],
        scale=1.5,
        wrinkles=0.5,
        rough=0.8,
    )
    grey = k.paint(
        "r_hand",
        ["#3A3630", "#7E766A", "#B4AA9A"],
        scale=3,
        ribs=0.6,
        rib_rate=60,
        rough=0.7,
    )
    dark = k.paint("r_spine", ["#0E0A0A", "#2A201C", "#5A4636"], scale=3, rough=0.5)
    body = f.tube([(-0.42, 0, 0.12, 0.27), (-0.38, 0, 0.42, 0.31), (-0.2, 0, 0.8, 0.29), (0.02, 0, 1.1, 0.215), (0.25, 0, 1.33, 0.18), (0.45, 0, 1.4, 0.165), (0.62, 0, 1.36, 0.12), (0.72, 0, 1.33, 0.1)],
                  300, 68, relief=knit)  # fmt: skip
    k.add("r_body", body, rust, root)
    k.add(
        "r_nose",
        f.ball((0.06, 0.055, 0.05), (0.79, 0, 1.38), 16, 16),
        k.glass("r_black", "#060303", 0.6),
        root,
    )
    k.add(
        "r_mouth",
        f.gather(
            [
                p.wire(
                    [(0.8, -0.06, 1.27), (0.7, -0.115, 1.25), (0.56, -0.125, 1.27)],
                    0.012,
                )
            ]
        ),
        k.glass("r_black2", "#060303", 0.6),
        root,
    )
    for s in (-1, 1):
        eye = k.empty(f"r_eye_{s}", root, (0.45, 0.145 * s, 1.47))
        k.add(
            f"r_eyeball_{s}",
            f.ball((0.06, 0.03, 0.06), steps=20, sides=20),
            k.paint(
                "r_white",
                ["#8A9A9A", "#C8D2CE", "#F0F0E6"],
                scale=8,
                rough=0.2,
                coat=0.5,
            ),
            eye,
        )
        k.add(
            f"r_pupil_{s}",
            f.shell(0.03, turns=4, growth=1.7),
            k.glass("r_pupil", "#0A0808", 0.2),
            eye,
            loc=(0.005, 0.028 * s, 0),
        )
        fold = lambda n: f.cloth(7, 0.13, n)
        sleeve = [
            (-0.12, 0.2 * s, 0.86, 0.15),
            (-0.08, 0.36 * s, 0.68, 0.145),
            (0.02, 0.42 * s, 0.48, 0.115),
            (0.04, 0.42 * s, 0.42, 0.11),
        ]
        leg = [
            (-0.36, 0.16 * s, 0.14, 0.2),
            (-0.08, 0.38 * s, 0.17, 0.2),
            (0.16, 0.56 * s, 0.04, 0.165),
            (0.06, 0.72 * s, -0.3, 0.14),
            (-0.05, 0.8 * s, -0.55, 0.1),
        ]
        k.add(f"r_leg_{s}", f.tube(leg, 220, 48, relief=fold(3 + s)), orange, root)
        wraps = f.tube(
            [
                (-0.02, 0.79 * s, -0.48, 0.115),
                (-0.07, 0.83 * s, -0.68, 0.1),
                (-0.09, 0.85 * s, -0.8, 0.075),
            ],
            90,
            30,
            relief=f.folds(16, 0.1, 2),
        )
        foot = f.tube(
            [
                (-0.09, 0.85 * s, -0.8, 0.06),
                (-0.08, 0.86 * s, -0.95, 0.055),
                (0.08, 0.87 * s, -1.0, 0.045),
            ],
            40,
            20,
        )
        k.add(f"r_wraps_{s}", wraps, rust, root)
        k.add(f"r_foot_{s}", foot, grey, root)
        hand = [
            f.tube(
                [
                    (0.04, 0.42 * s, 0.46, 0.055),
                    (0.1, 0.43 * s, 0.32, 0.05),
                    (0.12, 0.44 * s, 0.25, 0.06),
                ],
                30,
                16,
            )
        ]
        for j in range(4):
            hand.append(
                f.tube(
                    [
                        (0.08 + 0.035 * j, 0.45 * s, 0.26, 0.022),
                        (0.1 + 0.035 * j, 0.49 * s, 0.2, 0.02),
                        (0.1 + 0.03 * j, 0.47 * s, 0.15, 0.016),
                    ],
                    12,
                    8,
                )
            )
        arm = k.empty(f"r_arm_{s}", root, (-0.12, 0.2 * s, 0.86))
        for name, form, mat in (
            (f"r_sleeve_{s}", f.tube(sleeve, 180, 44, relief=fold(8 + s)), orange),
            (f"r_hand_{s}", f.gather(hand), grey),
        ):
            form.verts -= (-0.12, 0.2 * s, 0.86)
            k.add(name, form, mat, arm)
    k.add(
        "r_belt",
        f.tube(
            [
                (-0.4 + 0.3 * np.cos(t), 0.3 * np.sin(t), 0.2 + 0.04 * np.cos(t), 0.035)
                for t in np.linspace(0, p.TAU, 30)
            ],
            100,
            10,
            closed=True,
        ),
        orange,
        root,
    )
    # spines along the back and thin loops at the tail
    rng = np.random.default_rng(12)
    line = f.curve(
        [
            (-0.66, 0, 0.1),
            (-0.68, 0, 0.45),
            (-0.44, 0, 0.95),
            (-0.14, 0, 1.28),
            (0.2, 0, 1.5),
            (0.45, 0, 1.55),
        ],
        34,
    )
    roots = line + rng.normal(0, 0.05, line.shape) * (0.3, 1, 0.3)
    ways = np.stack(
        [np.full(34, -0.75), rng.normal(0, 0.28, 34), np.linspace(0.25, 1.1, 34)], -1
    )
    long = rng.uniform(0.35, 0.8, 34)
    long[[6, 12, 17, 27]] = (1.1, 1.25, 1.35, 1.2)
    k.add(
        SPINES,
        p.hairs(roots, ways, long, 0.024, (0.0, 0, 0.22), 0.03, 16, 6, 4),
        dark,
        root,
    )
    k.add(
        "r_threads",
        p.hairs(
            roots[:9],
            ways[:9] + (0, 0, -0.2),
            0.95,
            0.009,
            (-0.2, 0, -0.3),
            0.3,
            26,
            5,
            5,
        ),
        dark,
        root,
    )
    return root


def figure(size=1.0):
    """The head with its rider, looking to +x, its neck in the ground. The eyes are 3 sizes high."""
    root = k.empty("giant_head", size=size)
    turn = k.empty("giant_turn", root, (0, 0, 3.0), rot=(0, 0, 90))
    head(turn)
    seat = k.empty("seat", turn, (0, 0.12, 1.12), rot=(0, 0, -90))
    rider(seat)
    k.shrink(root, size)
    return root
