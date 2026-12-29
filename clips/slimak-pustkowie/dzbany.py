# ABOUTME: Motorcycle without a rider: jars and a gourd with a bird's head have grown on it.
# ABOUTME: Its handlebar is free, because nobody steers.
import numpy as np

import forma as f
import jazda
import kit as k
import motor

BEAK = [
    (-0.72, 0, 7.3, 0.3),
    (-0.3, 0, 7.45, 0.16),
    (0.25, 0, 7.75, 0.05),
    (0.95, 0, 8.0, 0.012),
]
BEARD = [
    (-0.4, 0, 7.15, 0.1),
    (-0.25, 0, 6.85, 0.04),
    (-0.2, 0, 6.4, 0.03),
    (0.0, 0, 5.95, 0.01),
]


def figure():
    clay = k.paint("d_clay", ["#352C22", "#5E4F3D", "#837055", "#A59074"], scale=0.9, wrinkles=0.8,
                   patches=("#7A4E33", 0.2), rough=0.7)  # fmt: skip
    flesh = k.paint("d_flesh", ["#5B4338", "#94725F", "#C2A18A"], scale=1.0, cracks=0.25, crack_scale=9,
                    ribs=0.4, rib_rate=12, wrinkles=0.8, low=("#55522E", 3.6, 6.2), rough=0.6)  # fmt: skip
    rubber = k.paint(
        "d_rubber", ["#1B2433", "#34435A", "#5C6C80"], scale=1.6, rough=0.75
    )
    metal = k.paint(
        "d_metal",
        ["#33302A", "#5E594C", "#8C8570"],
        scale=2,
        wrinkles=0.8,
        rough=0.45,
        metal=0.3,
    )
    dark = k.paint(
        "d_dark",
        ["#15151A", "#2F3034", "#57554F"],
        scale=2,
        wrinkles=1.0,
        rough=0.5,
        coat=0.2,
    )
    black = k.glass("d_black", "#050505", 0.6)
    glass = k.glass("d_glass", "#B9C2AE", 0.1)

    frame, bike = motor.stage("dzbany")
    front = (2.75, 0, motor.WHEEL)
    motor.wheel("d_rear", frame, motor.BACK, rubber, metal, wide=2.1, spokes=16)
    motor.wheel("d_front", frame, front, rubber, metal, wide=1.9, spokes=16)
    k.add("d_disc_rear", f.gather([f.turned(f.plate(0.72, 1.62, 0, 180, 0.06), 0, 1, (0, y, 0)) for y in (-0.42, 0.42)]
                                  + [f.tube(f.ring(1.6, 1.6, 0.06, 0, 180), 60, 12, wide=8, hint=(0, 0, 1))]),
          clay, bike, loc=(-1.9, 0, 1.25))  # fmt: skip
    k.add("d_disc_front", f.gather([f.plate(0.72, 1.45, 48, 188, 0.06)]
                                   + [f.tube(f.ring(1.42, 1.42, 0.05, 48, 188), 60, 12, wide=7, hint=(0, 0, 1))]),
          clay, bike, loc=(2.75, 0, 1.2))  # fmt: skip

    # the engine is a nest of spirals
    rng = np.random.default_rng(3)
    nest = [f.ball((1.0, 0.45, 0.72), (0.5, 0, 1.45))]
    for x, z in (
        (-0.1, 1.75),
        (0.45, 1.85),
        (1.0, 1.7),
        (0.1, 1.2),
        (0.7, 1.25),
        (1.2, 1.2),
        (0.4, 0.9),
    ):
        form = f.shell(rng.uniform(0.2, 0.34), turns=4, growth=1.7, spire=0.4)
        nest.append(f.turned(form, 0, 1, (x, -0.42 - 0.05 * rng.random(), z)))
    k.add("d_engine", f.gather(nest), dark, bike)
    pipes = [
        [
            (-1.9, y, 1.15, 0.08),
            (-0.5, y, 0.65, 0.09),
            (1.2, y, 0.62, 0.1),
            (1.7, y, 1.2, 0.09),
            (1.95, y, 2.5, 0.08),
        ]
        for y in (-0.42, 0.42)
    ]
    pipes += [
        [(2.0, y, 3.0, 0.07), (2.4, y, 2.0, 0.06), (2.75, y, 1.15, 0.07)]
        for y in (-0.3, 0.3)
    ]
    k.add("d_pipes", f.gather([f.tube(p, sides=16) for p in pipes]), metal, bike)
    k.add("d_seat", f.tube([(-0.9, 0, 2.35, 0.62), (0.2, 0, 2.35, 0.32), (1.0, 0, 2.65, 0.48), (1.7, 0, 2.95, 0.36), (2.0, 0, 3.05, 0.25)],
                           wide=1.1), clay, bike)  # fmt: skip
    k.add("d_leg", f.gather([f.tube(p, relief=f.folds(6, 0.05, 2)) for p in motor.both(
        [(0.75, -0.42, 2.45, 0.3), (0.8, -0.62, 1.8, 0.27), (1.2, -0.68, 1.1, 0.17), (0.9, -0.66, 0.7, 0.12), (0.0, -0.6, 0.72, 0.07)])]),
          flesh, bike)  # fmt: skip
    # empty eye of the headlamp
    lamp = [
        (0, 0),
        (0.0, 0.3),
        (0.45, 0.42),
        (1.0, 0.52),
        (1.02, 0.46),
        (0.5, 0.36),
        (0.1, 0.0),
    ]
    k.add(
        "d_lamp", f.lathe(lamp, steps=90), clay, bike, loc=(2.0, 0, 3.3), rot=(0, 4, 0)
    )
    k.add(
        "d_lamp_dark",
        f.lathe([(0.5, 0), (0.55, 0.38), (0.6, 0)], steps=16),
        black,
        bike,
        loc=(2.0, 0, 3.3),
        rot=(0, 4, 0),
    )
    bar = [
        (1.95, -0.15, 3.2, 0.05),
        (1.6, -0.4, 4.0, 0.05),
        (1.3, -0.45, 4.6, 0.055),
        (0.95, -0.45, 4.62, 0.085),
        (0.65, -0.45, 4.55, 0.09),
    ]
    k.add(
        "d_bar",
        f.gather([f.tube(p, relief=f.folds(9, 0.08, 1)) for p in motor.both(bar)]),
        metal,
        bike,
    )

    # the jar in the place of the rider
    k.add("d_jar", f.tube([(-0.75, 0, 2.3, 0.6), (-0.6, 0, 2.9, 0.82), (-0.2, 0, 3.6, 0.62), (0.2, 0, 4.15, 0.3), (0.42, 0, 4.45, 0.22), (0.46, 0, 4.52, 0.2)],
                          130, 72, relief=f.folds(3, 0.02, 5)), clay, bike)  # fmt: skip
    k.add(
        "d_jar_eyes",
        f.gather([f.ball(0.055, (0.55, y, 4.68)) for y in (-0.09, 0.09)]),
        black,
        bike,
    )
    # the bowl and the gourd that lives in it
    bowl = [
        (0, 0),
        (0.02, 0.7),
        (0.4, 1.35),
        (1.0, 1.72),
        (1.6, 1.86),
        (1.62, 1.76),
        (1.0, 1.6),
        (0.5, 1.2),
        (0.2, 0),
    ]
    nest = k.empty("d_nest", bike, loc=(-1.8, 0, 2.45), rot=(0, -7, 0))
    k.add("d_bowl", f.upright(f.lathe(bowl, steps=130, sides=96)), clay, nest)
    gourd = k.empty("d_gourd", bike)
    k.add("d_body", f.tube([(-1.75, 0, 3.2, 1.1), (-1.8, 0, 4.0, 1.5), (-1.6, 0, 5.0, 1.12), (-1.3, 0, 5.8, 0.5), (-1.25, 0, 6.5, 0.36),
                            (-1.15, 0, 7.05, 0.42), (-0.8, 0, 7.3, 0.36)], 200, 90, relief=f.folds(2, 0.025, 6)), flesh, gourd)  # fmt: skip
    for y in (-1, 1):
        k.add("d_eye", f.ball(0.13), glass, gourd, loc=(-0.82, y * 0.33, 7.36))
        k.add(
            "d_pupil",
            f.ball((0.06, 0.03, 0.06)),
            black,
            gourd,
            loc=(-0.78, y * 0.45, 7.36),
        )
    for name, p in (("d_beak", BEAK), ("d_beard", BEARD)):
        o = k.add(name, f.tube(p, relief=f.folds(8, 0.05, 1)), flesh, gourd)
        jazda.soft(o, "soft", p, (-0.4, 0, 0.1), (0, 0.15, 0), 6)
    # a small mouth that looks back
    k.add("d_tail", f.tube([(-3.0, 0, 3.0, 0.42), (-3.5, 0, 3.05, 0.4), (-4.0, 0, 3.2, 0.4)], relief=f.folds(5, 0.05, 3),
                           wall=0.2, depth=0.5), flesh, bike)  # fmt: skip
    motor.ride("dzbany", 3, 0.9)
    motor.nod(gourd, 14, 0.9)
    return frame
