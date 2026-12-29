# ABOUTME: Veiled rider: a ribbed hood that bends over like a trunk, on a bike of olive shells.
# ABOUTME: He looks only at his front wheel, so he never sees the sea.
import forma as f
import kit as k
import motor


def figure():
    olive = k.paint("z_olive", ["#3B3D26", "#67643F", "#938B5E", "#BDB284"], scale=0.8, wrinkles=0.5,
                    patches=("#5A5230", 0.25), rough=0.42, coat=0.25)  # fmt: skip
    rubber = k.paint(
        "z_rubber", ["#0E1012", "#1D2124", "#33383A"], scale=1.6, rough=0.75
    )
    metal = k.paint(
        "z_metal",
        ["#5A4A30", "#927C50", "#C4AE7A"],
        scale=2,
        wrinkles=0.7,
        rough=0.35,
        metal=0.4,
    )
    wraps = k.paint("z_wraps", ["#2E1F14", "#64462B", "#9B7649"], scale=1.4, ribs=0.9, rib_rate=16,
                    wrinkles=0.7, rough=0.7)  # fmt: skip
    hood = k.paint("z_hood", ["#3C5152", "#7C9793", "#BFCFC0"], scale=1.0, ribs=1.0, rib_rate=15,
                   wrinkles=0.6, low=("#5E5A3C", 3.6, 4.8), rough=0.55)  # fmt: skip
    brim = k.paint(
        "z_brim", ["#7E6C52", "#B7A382", "#DCCDA8"], scale=2, bands=0.8, rough=0.6
    )
    black = k.glass("z_black", "#020202", 0.9)

    frame, bike = motor.stage("zakapturzony")
    motor.wheel("z_rear", frame, motor.BACK, rubber, metal, spokes=14)
    motor.wheel("z_front", frame, (2.55, 0, motor.WHEEL), rubber, metal, spokes=14)

    # full round shells instead of fenders
    rump = k.add(
        "z_rump",
        f.ball((1.55, 1.0, 1.5), steps=80, sides=80),
        olive,
        bike,
        loc=(-1.95, 0, 2.05),
    )
    hole = k.add("z_hole", f.turned(f.lathe([(-0.9, 0), (-0.9, 0.95), (0.9, 0.8), (0.9, 0)]), 90, 2), black, bike,
                 loc=(-2.3, -0.75, 1.45), rot=(0, 0, -14))  # fmt: skip
    k.cut(rump, hole)
    k.add("z_belly", f.tube([(0.35, 0, 0.85, 0.5), (0.65, 0, 1.4, 0.8), (0.95, 0, 2.3, 0.86), (1.15, 0, 3.1, 0.66), (1.25, 0, 3.4, 0.35)],
                            110, 72, wide=0.85), olive, bike)  # fmt: skip
    for z, size in ((2.65, 0.2), (2.05, 0.28)):
        k.add(
            "z_medal",
            f.shell(size, turns=5, growth=1.6, spire=0.3),
            metal,
            bike,
            loc=(1.0, -0.76, z),
        )
    arc = [(2.55 + 1.3 * x, 0, 1.2 + 1.3 * z, w) for x, z, w in
           ((-0.93, -0.35, 0.12), (-0.85, 0.5, 0.35), (-0.2, 1.0, 0.44), (0.65, 0.8, 0.44), (1.08, 0.1, 0.36), (1.02, -0.5, 0.14))]  # fmt: skip
    k.add("z_front_shell", f.tube(arc, 140, 56, wide=1.6, hint=(0, 0, 1)), olive, bike)
    funnel = f.lathe(
        [
            (0.1, 0.78),
            (0.0, 0.86),
            (-0.3, 1.06),
            (-0.36, 1.14),
            (-0.24, 1.18),
            (0.0, 1.0),
            (0.12, 0.84),
        ],
        steps=70,
        sides=72,
        hollow=True,
    )
    k.add("z_funnel", funnel, olive, bike, loc=(2.5, -0.32, 1.2), rot=(0, 0, 90))
    motor.drum("z_drum", bike, (-0.05, -0.95, 1.15), 0.52, 0.24, metal, metal)
    k.add("z_box", f.ball((0.9, 0.6, 0.75)), black, bike, loc=(-0.3, 0, 1.55))
    k.add(
        "z_pipe",
        f.tube(
            [
                (-0.3, -0.95, 0.9, 0.12),
                (-1.4, -1.1, 1.0, 0.15),
                (-3.6, -1.15, 1.25, 0.16),
            ],
            wall=0.3,
            depth=0.8,
        ),
        metal,
        bike,
    )
    fork = [
        (1.35, -0.4, 3.45, 0.17),
        (1.75, -0.5, 2.5, 0.19),
        (2.2, -0.62, 1.7, 0.16),
        (2.5, -0.68, 1.15, 0.13),
    ]
    k.add(
        "z_fork",
        f.gather([f.tube(p, relief=f.folds(2, 0.04, 1)) for p in motor.both(fork)]),
        metal,
        bike,
    )
    bar = [(0.75, -0.8, 3.75, 0.08), (1.15, -0.5, 3.8, 0.1), (1.35, 0, 3.7, 0.12)]
    k.add(
        "z_bar",
        f.tube([*bar, *f.mirrored(bar[:2])[::-1]], relief=f.folds(6, 0.1, 2)),
        metal,
        bike,
    )

    ripple = lambda seed: f.folds(6, 0.1, seed=seed)
    k.add("z_torso", f.tube([(-0.95, 0, 3.0, 0.72), (-0.95, 0, 3.6, 0.56), (-0.65, 0, 4.4, 0.6), (-0.4, 0, 4.9, 0.4)],
                            200, 72, relief=ripple(1)), wraps, bike)  # fmt: skip
    arm = [
        (-0.5, -0.6, 4.65, 0.33),
        (-0.15, -0.9, 4.1, 0.3),
        (0.35, -0.95, 3.85, 0.22),
        (0.78, -0.82, 3.82, 0.14),
    ]
    leg = [
        (-0.95, -0.35, 3.05, 0.5),
        (-0.1, -0.85, 3.1, 0.46),
        (0.3, -1.0, 2.7, 0.38),
        (0.25, -1.0, 2.0, 0.3),
        (0.15, -1.0, 1.55, 0.27),
    ]
    boot = [(0.15, -1.0, 1.7, 0.29), (0.1, -1.0, 1.4, 0.3), (0.3, -1.0, 1.25, 0.24)]
    motor.limbs("z", bike, arm, leg, boot, wraps, wraps, wraps, ripple)

    veil = k.empty("z_veil", bike)
    fold = f.folds(4.2, 0.05, 5)
    trunk = [(-1.45, 0, 3.75, 0.42), (-1.3, 0, 4.5, 0.55), (-1.0, 0, 5.5, 0.6), (-0.55, 0, 6.4, 0.66), (0.2, 0, 6.85, 0.74),
             (0.85, 0, 6.35, 0.72), (0.95, 0, 5.75, 0.62)]  # fmt: skip
    chest = [
        (0.85, 0, 5.75, 0.5),
        (0.45, 0, 5.2, 0.62),
        (0.05, 0, 4.6, 0.8),
        (-0.25, 0, 3.95, 0.72),
    ]
    k.add("z_trunk", f.tube(trunk, 260, 80, relief=fold), hood, veil)
    k.add("z_chest", f.tube(chest, 160, 80, relief=fold), hood, veil)
    face = k.empty("z_face", veil, loc=(1.05, 0, 5.85), rot=(0, 62, 0))
    k.add("z_brim", f.lathe([(-0.1, 0.55), (0.02, 0.82), (0.14, 0.86), (0.16, 0.76), (0.0, 0.5)], steps=50, sides=80,
                            relief=lambda s, t: 0.02 * (t * 0 + 1)), brim, face)  # fmt: skip
    k.add(
        "z_dark",
        f.lathe([(-0.05, 0), (0.0, 0.7), (0.06, 0.7), (0.05, 0)], steps=24),
        black,
        face,
    )
    k.add(
        "z_nose",
        f.tube(
            [(0.0, 0, 0.05, 0.36), (0.45, 0, 0.0, 0.24), (0.85, 0, -0.05, 0.11)],
            relief=ripple(9),
        ),
        hood,
        face,
    )
    k.add(
        "z_ring",
        f.tube(
            [
                (0.8, 0, 0.0, 0.05),
                (1.0, 0, 0.12, 0.085),
                (1.12, 0, 0.32, 0.08),
                (1.02, 0, 0.5, 0.03),
            ]
        ),
        brim,
        face,
    )
    motor.ride("zakapturzony", 5, 0.8)
    motor.nod(veil, 10, 0.5)
    return frame
