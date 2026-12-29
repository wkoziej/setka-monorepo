# ABOUTME: Racer with an amber visor, a dark sphere on the head and a drill on the front of the bike.
# ABOUTME: figure() builds the motorcycle, with or without the rider, and its endless motion.
import numpy as np

import forma as f
import jazda
import kit as k
import motor

HOOK = [(3.35, 0, 3.45, 0.3), (3.3, 0, 4.05, 0.17), (3.55, 0, 4.55, 0.11),
        (4.1, 0, 4.8, 0.06), (4.9, 0, 4.72, 0.012)]  # fmt: skip
SPIKES = (
    [(-0.95, 0, 5.2, 0.42), (-1.15, 0, 5.8, 0.25), (-1.4, 0, 6.7, 0.1), (-1.6, 0, 7.6, 0.05)],
    [(-1.9, 0, 5.4, 0.3), (-2.3, 0, 5.75, 0.14), (-2.75, 0, 6.2, 0.07), (-2.9, 0, 6.5, 0.05)],
    [(-1.95, 0, 4.4, 0.3), (-2.4, 0, 4.75, 0.15), (-2.8, 0, 5.25, 0.08), (-3.15, 0, 5.35, 0.04)],
)  # fmt: skip


def figure(rider=True):
    hide = k.paint("w_hide", ["#1E1610", "#3E2E20", "#66503A"], scale=1.3, ribs=0.7,
                   rib_rate=22, wrinkles=0.9, rough=0.6)  # fmt: skip
    ochre = k.paint("w_ochre", ["#5E4C33", "#8E7750", "#B59C70"], scale=1.1, wrinkles=0.7,
                    patches=("#4A3A2B", 0.25), rough=0.45, coat=0.2)  # fmt: skip
    rubber = k.paint(
        "w_rubber", ["#14171A", "#262B2E", "#40474A"], scale=1.6, rough=0.75
    )
    metal = k.paint("w_metal", ["#4A4437", "#857A62", "#B9AD8E"], scale=2, wrinkles=0.6,
                    patches=("#5B3A26", 0.25), rough=0.35, metal=0.4)  # fmt: skip
    pale = k.paint("w_pale", ["#5C6C6C", "#93A7A6", "#C5D2CB"], scale=1.8, wrinkles=0.8,
                   patches=("#6A4E36", 0.3), rough=0.5)  # fmt: skip
    wraps = k.paint("w_wraps", ["#33241A", "#6B4E33", "#9C7A50"], scale=1.4, ribs=0.8,
                    rib_rate=20, wrinkles=0.7, rough=0.75)  # fmt: skip
    boring = k.paint("w_drill", ["#2A1A15", "#5A3324", "#8A4B31"], scale=1.5, ribs=1.0,
                     rib_rate=7, wrinkles=0.8, patches=("#8D8371", 0.25), rough=0.45,
                     coat=0.2)  # fmt: skip
    brass = k.paint(
        "w_brass", ["#5E5330", "#94834A", "#C9B878"], scale=3, rough=0.35, metal=0.4
    )
    black = k.glass("w_black", "#050404", 0.6)

    frame, bike = motor.stage("wiertacz")
    motor.wheel("w_rear", frame, motor.BACK, rubber, metal)
    motor.wheel("w_front", frame, motor.AHEAD, rubber, metal)
    motor.chassis("w", bike, metal, hide, pale, brass)
    k.add("w_rump", f.lathe([(-2.9, 0), (-2.75, 0.55), (-2.0, 0.92), (-1.2, 0.88), (-0.5, 0.6), (-0.3, 0)]),
          hide, bike, loc=(0, 0, 2.35))  # fmt: skip
    bulb = k.add("w_bulb", f.ball((1.12, 0.75, 1.12), steps=60, sides=60), ochre, bike,
                 loc=(-1.75, -0.45, 1.65))  # fmt: skip
    hole = k.add("w_hole", f.turned(f.lathe([(-1, 0), (-1, 0.62), (1, 0.72), (1, 0)]), 90, 2),
                 black, bike, loc=(-1.95, -1.0, 1.35))  # fmt: skip
    k.cut(bulb, hole)
    k.add("w_tank", f.lathe([(-0.75, 0), (-0.6, 0.5), (0.2, 0.68), (1.1, 0.55), (1.45, 0.25), (1.5, 0)]),
          ochre, bike, loc=(0, 0, 2.62))  # fmt: skip
    k.add("w_case", f.ball((0.62, 0.3, 0.4)), ochre, bike, loc=(0.35, -0.5, 1.95))
    k.add(
        "w_badge",
        f.shell(0.24, turns=4, growth=1.8, spire=0.3),
        boring,
        bike,
        loc=(0.3, -0.78, 1.95),
    )
    k.add("w_pipe", f.tube([(0.4, -0.6, 0.8, 0.09), (-0.6, -0.72, 0.72, 0.11), (-1.6, -0.85, 0.85, 0.15),
                            (-3.1, -0.9, 1.05, 0.17)], wall=0.25, depth=0.6), pale, bike)  # fmt: skip
    # the drill with its rack
    k.add("w_drill", f.lathe([(1.7, 0), (1.75, 0.34), (2.4, 0.5), (3.4, 0.56), (4.3, 0.33), (5.2, 0.13), (6.2, 0.02)],
                             relief=lambda s, t: 0.13 * np.abs(np.sin(s * 5.2 + 0.4 * np.sin(t))), steps=200),
          boring, bike, loc=(0, 0, 3.05))  # fmt: skip
    k.add("w_hook", f.tube(HOOK, relief=f.folds(9, 0.05, 2)), boring, bike)
    claws = [
        f.tube([(x, 0, 2.65, 0.1), (x + 0.12, 0, 2.35, 0.05), (x, 0, 2.05, 0.01)])
        for x in (3.4, 3.9)
    ]
    k.add("w_claws", f.gather(claws), boring, bike)
    rack = [
        f.tube([(1.6, y, z, 0.035), (3.3, y, z, 0.035)], sides=10)
        for y in (-0.5, 0.5)
        for z in (2.2, 2.5)
    ]
    rack += [
        f.tube([(x, y, 2.2, 0.03), (x, y, 2.52, 0.03)], sides=10)
        for x in np.linspace(1.7, 3.3, 6)
        for y in (-0.5, 0.5)
    ]
    k.add("w_rack", f.gather(rack), metal, bike)

    jazda.soft(k.obj("w_hook"), "hook", HOOK, (-0.45, 0, 0.25), (0, 0.15, 0), 4)
    if not rider:
        return frame
    motor.ride("wiertacz", 7)

    ripple = lambda seed: f.folds(5.5, 0.09, seed=seed)
    parts = [
        f.tube([(-1.1, 0, 3.0, 0.72), (-1.0, 0, 3.7, 0.74), (-0.5, 0, 4.5, 0.8), (0.0, 0, 5.0, 0.6)],
               200, 72, relief=ripple(1)),
        f.tube([(-0.35, 0, 4.7, 0.62), (0.1, 0, 5.1, 0.6)], relief=ripple(2)),
    ]  # fmt: skip
    k.add("w_torso", f.gather(parts), wraps, bike)
    arm = [
        (-0.3, -0.72, 4.6, 0.38),
        (0.05, -1.05, 4.0, 0.34),
        (0.55, -0.98, 3.75, 0.26),
        (0.98, -0.85, 3.88, 0.17),
    ]
    leg = [
        (-1.0, -0.4, 3.05, 0.52),
        (-0.2, -0.85, 3.2, 0.5),
        (0.35, -1.0, 2.85, 0.4),
        (0.25, -1.0, 2.1, 0.3),
        (0.1, -1.0, 1.45, 0.25),
    ]
    boot = [
        (0.1, -1.0, 1.6, 0.27),
        (0.08, -1.0, 1.25, 0.25),
        (0.3, -1.02, 1.08, 0.23),
        (0.65, -1.05, 1.02, 0.17),
    ]
    motor.limbs("w", bike, arm, leg, boot, wraps, wraps, hide, ripple)

    # the backpack: a thick tube from the neck to the hips
    sack = [(0.0, 0, 5.35, 0.5), (-0.7, 0, 5.5, 0.6), (-1.45, 0, 5.0, 0.62), (-1.8, 0, 4.2, 0.62),
            (-1.7, 0, 3.4, 0.5), (-1.35, 0, 3.0, 0.3)]  # fmt: skip
    k.add("w_sack", f.tube(sack, 200, 64, relief=f.folds(4, 0.06, 7)), hide, bike)
    k.add("w_bud", f.ball(0.55, steps=40, sides=40), hide, bike, loc=(-1.75, 0, 5.3))
    for i, p in enumerate(SPIKES):
        o = k.add(f"w_spike_{i}", f.tube(p, relief=f.folds(7, 0.05, i)), hide, bike)
        jazda.soft(o, "spike", p, (-0.4, 0, -0.08), (0, 0.2, 0), 5 + 2 * i)

    amber = k.paint("w_amber", ["#7A3208", "#D2700F", "#F5A62B"], scale=0.9, wrinkles=0.4,
                    patches=("#8E9C93", 0.2), rough=0.3, coat=0.5, bump=0.4)  # fmt: skip
    globe = k.paint("w_globe", ["#2B4A52", "#5E8C96", "#A4CDD0"], scale=1.0, bands=0.6, wrinkles=0.9,
                    patches=("#5B4632", 0.3), low=("#1C1411", 6.2, 7.5), rough=0.35, coat=0.35)  # fmt: skip
    head = k.empty("w_head", bike, loc=(0.35, 0, 5.55), rot=(0, 8, -8))
    k.add(
        "w_globe", f.ball(1.18, steps=90, sides=90), globe, head, loc=(-0.15, 0, 1.45)
    )
    k.add(
        "w_visor",
        f.lathe(
            [(-0.6, 0), (-0.45, 0.55), (0.0, 0.66), (0.45, 0.5), (0.78, 0.24), (0.8, 0)]
        ),
        amber,
        head,
    )
    k.add(
        "w_nozzle",
        f.lathe(
            [
                (0.7, 0),
                (0.7, 0.25),
                (0.85, 0.27),
                (0.9, 0.17),
                (1.02, 0.2),
                (1.1, 0.12),
                (1.12, 0),
            ],
            steps=60,
        ),
        black,
        head,
    )
    k.add(
        "w_collar",
        f.gather(
            [
                f.lathe(
                    [(x, 0.6), (x + 0.02, 0.74), (x + 0.12, 0.74), (x + 0.14, 0.6)],
                    steps=20,
                )
                for x in (-0.12, 0.06)
            ]
        ),
        hide,
        head,
    )
    motor.nod(head, 9)
    return frame
