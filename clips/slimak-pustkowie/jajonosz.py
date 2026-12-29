# ABOUTME: Fat racer with a fish face and a dome with eyes; he carries a huge egg before him.
# ABOUTME: The egg is a separate object, because it falls off in the race.

import forma as f
import jazda
import kit as k
import motor

EGG_AT = (2.75, 0, 4.35)
EGG_SIZE = (1.12, 1.45)  # radius, half of the height
EYES = (
    [(-1.7, -0.3, 6.35, 0.5), (-2.2, -0.35, 6.75, 0.26), (-2.65, -0.4, 7.45, 0.12), (-2.95, -0.4, 8.05, 0.1), (-3.0, -0.4, 8.2, 0.17)],
    [(0.55, -0.3, 6.35, 0.48), (1.05, -0.35, 6.65, 0.24), (1.45, -0.4, 7.2, 0.12), (1.8, -0.4, 7.75, 0.09), (1.88, -0.4, 7.9, 0.16)],
)  # fmt: skip
FAN = (
    [(-1.7, -0.2, 3.6, 0.42), (-2.2, -0.25, 4.3, 0.25), (-2.55, -0.3, 5.1, 0.09), (-2.65, -0.3, 5.5, 0.1)],
    [(-1.8, -0.2, 3.5, 0.42), (-2.6, -0.25, 3.95, 0.24), (-3.2, -0.3, 4.5, 0.08), (-3.45, -0.3, 4.8, 0.09)],
    [(-1.8, -0.2, 3.3, 0.4), (-2.8, -0.25, 3.45, 0.2), (-3.8, -0.3, 3.4, 0.07), (-4.4, -0.3, 3.0, 0.012)],
    [(-1.8, -0.2, 3.1, 0.38), (-2.6, -0.25, 2.95, 0.2), (-3.5, -0.3, 2.6, 0.08), (-4.2, -0.3, 2.1, 0.012)],
)  # fmt: skip


def egg_paint():
    return k.paint("egg", ["#8E7258", "#C5AC8C", "#EBDCBE"], scale=0.7, wrinkles=0.35,
                   patches=("#A98B72", 0.2), rough=0.5, coat=0.12, bump=0.6)  # fmt: skip


def egg(parent, loc=(0, 0, 0)):
    """Whole egg; its centre is the origin."""
    return k.add("egg", f.egg(*EGG_SIZE), egg_paint(), parent, loc=loc)


def figure(rider=True, with_egg=True):
    bone = k.paint("j_bone", ["#8C7C62", "#CDBE9C", "#F0E6CB"], scale=1.3, wrinkles=0.5,
                   patches=("#7C5E40", 0.2), rough=0.45, coat=0.15)  # fmt: skip
    rubber = k.paint(
        "j_rubber", ["#0F2429", "#1F3E44", "#3B5E61"], scale=1.6, rough=0.75
    )
    metal = k.paint(
        "j_metal",
        ["#4B3A28", "#7F6748", "#B59B72"],
        scale=2,
        wrinkles=0.7,
        rough=0.4,
        metal=0.3,
    )
    skin = k.paint("j_skin", ["#4E4336", "#8A7A64", "#BCAC90"], scale=1.2, ribs=0.8, rib_rate=17,
                   wrinkles=0.6, rough=0.6)  # fmt: skip
    cloth = k.paint("j_cloth", ["#5B5441", "#928970", "#C4B898"], scale=1.3, ribs=0.4, rib_rate=20,
                    wrinkles=0.7, rough=0.8)  # fmt: skip
    knit = k.paint("j_knit", ["#1D1F14", "#3E3F26", "#6E6A3C"], scale=1.0, cracks=0.9, crack_scale=11,
                   wrinkles=1.0, rough=0.9, sheen=0.2, dark="#12140D")  # fmt: skip
    dome = k.paint(
        "j_dome",
        ["#8B8A78", "#BDB99F", "#E3DFC4"],
        scale=1.0,
        bands=0.8,
        wrinkles=0.4,
        rough=0.55,
    )
    glass = k.glass("j_glass", "#8FA09C", 0.1)
    black = k.glass("j_black", "#040303", 0.7)
    shell = egg_paint()

    frame, bike = motor.stage("jajonosz")
    motor.wheel("j_rear", frame, motor.BACK, rubber, metal)
    motor.wheel("j_front", frame, motor.AHEAD, rubber, metal)
    motor.chassis("j", bike, metal, skin, bone, metal)
    guard = [
        f.tube(f.ring(1.32, 1.32, 0.12, a, b), 90, 24, wide=3.2, hint=(0, 0, 1))
        for a, b in ((15, 190), (0, 150))
    ]
    k.add("j_guard_rear", guard[0], bone, bike, loc=(-1.9, 0, 1.2))
    k.add("j_guard_front", guard[1], bone, bike, loc=(2.25, 0, 1.2))
    k.add("j_pipe", f.tube([(0.9, -0.5, 1.2, 0.09), (0.4, -0.62, 0.62, 0.11), (-1.0, -0.7, 0.75, 0.13), (-2.3, -0.75, 1.25, 0.16)],
                           wall=0.25, depth=0.5), metal, bike)  # fmt: skip
    k.add(
        "j_seat",
        f.tube(
            [(-2.2, 0, 2.55, 0.25), (-1.2, 0, 2.5, 0.45), (0.1, 0, 2.6, 0.4)], wide=1.3
        ),
        skin,
        bike,
    )
    k.add(
        "j_tank",
        f.lathe([(-0.8, 0), (-0.55, 0.45), (0.05, 0.62), (0.6, 0.45), (0.85, 0)]),
        shell,
        bike,
        loc=(0.75, 0, 2.75),
    )
    k.add(
        "j_knob",
        f.shell(0.13, turns=4, growth=1.8, spire=0.7),
        metal,
        bike,
        loc=(0.55, -0.62, 2.8),
    )
    k.add(
        "j_lamp",
        f.shell(0.62, turns=3, growth=2.0, deep=1.1, spire=0.2),
        skin,
        bike,
        loc=(1.6, -0.1, 3.75),
    )
    # two arms hold the egg
    hold = [(1.5, -0.35, 3.0, 0.16), (2.2, -0.75, 2.95, 0.12), (2.8, -0.9, 3.35, 0.07)]
    k.add("j_hold", f.gather([f.tube(p) for p in motor.both(hold)]), bone, bike)
    if with_egg:
        egg(bike, EGG_AT)

    if not rider:
        return frame
    motor.ride("jajonosz", 11, 1.2)

    ripple = lambda seed: f.cloth(2.6, 0.1, seed)
    k.add("j_torso", f.tube([(-1.1, 0, 3.05, 0.95), (-1.05, 0, 3.8, 1.2), (-0.75, 0, 4.7, 1.12), (-0.45, 0, 5.4, 0.75)],
                            140, 90, relief=f.folds(1.2, 0.02, 3)), knit, bike)  # fmt: skip
    arm = [
        (-0.75, -0.98, 4.75, 0.46),
        (-0.4, -1.4, 4.1, 0.42),
        (0.25, -1.3, 3.7, 0.32),
        (0.98, -0.95, 3.85, 0.2),
    ]
    leg = [
        (-1.0, -0.55, 3.0, 0.62),
        (-0.1, -1.0, 3.05, 0.6),
        (0.4, -1.1, 2.6, 0.46),
        (0.2, -1.1, 1.9, 0.36),
        (0.0, -1.1, 1.4, 0.31),
    ]
    boot = [
        (0.0, -1.1, 1.5, 0.3),
        (0.0, -1.1, 1.15, 0.28),
        (0.3, -1.12, 0.95, 0.26),
        (0.7, -1.15, 0.88, 0.2),
    ]
    motor.limbs("j", bike, arm, leg, boot, cloth, cloth, skin, ripple)
    for i, p in enumerate(FAN):
        o = k.add(f"j_fan_{i}", f.tube(p, relief=f.folds(6, 0.06, i)), skin, bike)
        jazda.soft(o, "fan", p, (-0.35, 0, 0.12), (0, 0.25, 0), 4 + 2 * i)

    head = k.empty("j_head", bike, loc=(0.3, 0, 5.25), rot=(0, 24, -6))
    k.add("j_face", f.lathe([(-0.95, 0), (-0.75, 0.62), (-0.1, 0.92), (0.55, 0.82), (1.0, 0.52), (1.2, 0.3), (1.22, 0)],
                            120, 80, relief=f.folds(7, 0.03, 4)), skin, head)  # fmt: skip
    k.add("j_mouth", f.ball((0.34, 0.36, 0.16)), black, head, loc=(1.05, 0, -0.28))
    for side in (-1, 1):
        eye = k.empty(
            f"j_eye_{side}", head, loc=(0.25, side * 0.8, 0.32), rot=(0, 0, side * 70)
        )
        k.add("j_ball", f.ball(0.25), glass, eye)
        k.add("j_pupil", f.ball((0.05, 0.1, 0.1)), black, eye, loc=(0.23, 0, 0))
        lids = [
            f.tube(f.ring(q, q, 0.055, n=41), sides=14, closed=True, hint=(1, 0, 0))
            for q in (0.24, 0.35)
        ]
        k.add("j_lid", f.gather(lids), skin, eye, rot=(0, 0, 90))
    cap = k.empty("j_cap", bike, loc=(0, 0, 0))
    k.add("j_dome", f.gather([f.ball((1.5, 1.35, 1.12), (-0.55, 0, 6.6), 70, 90),
                              f.ball((0.7, 0.9, 0.6), (-1.6, 0, 6.1), 50, 60)]), dome, cap)  # fmt: skip
    for i, p in enumerate(EYES):
        o = k.add(f"j_feeler_{i}", f.tube(p, relief=f.folds(6, 0.06, 8 + i)), skin, cap)
        jazda.soft(o, "feeler", p, (-0.4, 0, -0.05), (0, 0.2, 0), 6 + 3 * i)
    motor.nod(head, 12, 0.7)
    motor.nod(cap, 15, 0.5)
    return frame
