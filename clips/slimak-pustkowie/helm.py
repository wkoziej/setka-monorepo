# ABOUTME: A helmet on wheels: the rider has become his vehicle and only his eye looks out.
# ABOUTME: The eye in the slot is a copy of the hero's eye, so he can see what waits for him.
import forma as f
import jazda
import kit as k
import motor

TRUNK = [(1.55, -0.3, 3.35, 0.72), (2.2, -0.35, 3.3, 0.62), (2.85, -0.4, 3.7, 0.4), (3.25, -0.4, 4.6, 0.25), (3.6, -0.4, 5.6, 0.16),
         (3.8, -0.4, 6.15, 0.2), (3.9, -0.4, 6.3, 0.22)]  # fmt: skip
HORN = [
    (0.3, 0, 5.0, 0.75),
    (0.45, 0, 5.4, 0.3),
    (0.75, 0, 6.0, 0.15),
    (1.1, 0, 6.7, 0.1),
    (1.2, 0, 6.9, 0.17),
]
ROLLER = 0.8


def figure():
    felt = k.paint("h_felt", ["#38352A", "#625D49", "#898268", "#ABA287"], scale=0.7, wrinkles=0.9,
                   patches=("#6A6238", 0.2), rough=0.8, sheen=0.15)  # fmt: skip
    ear = k.paint(
        "h_ear",
        ["#4C4438", "#867A5E", "#B9AB82"],
        scale=1.2,
        ribs=0.9,
        rib_rate=30,
        rough=0.6,
    )
    hide = k.paint(
        "h_hide",
        ["#34302A", "#6A6250", "#9C9272"],
        scale=1.2,
        ribs=0.9,
        rib_rate=14,
        rough=0.6,
    )
    mud = k.paint(
        "h_mud", ["#231A18", "#4A3830", "#75604B"], scale=1.4, wrinkles=1.0, rough=0.8
    )
    brass = k.paint(
        "h_brass", ["#5E5330", "#94834A", "#C9B878"], scale=3, rough=0.4, metal=0.3
    )
    black = k.glass("h_black", "#020202", 0.95)
    lens = k.glass("h_lens", "#10181C", 0.08)
    rim = k.paint(
        "h_rim", ["#2E4A50", "#5C8088", "#8FB0B0"], scale=1.4, rough=0.4, coat=0.3
    )

    frame, car = motor.stage("helm")
    for name, x, y in (("h_rear", -1.75, 0), ("h_front", 0.75, 0)):
        root = k.empty(f"{name}_root", frame, loc=(x, y, ROLLER))
        roller = [
            (-1.25, 0),
            (-1.25, 0.5),
            (-1.05, 0.78),
            (-0.6, 0.8),
            (0.6, 0.8),
            (1.05, 0.78),
            (1.25, 0.5),
            (1.25, 0),
        ]
        grooves = lambda s, t: (
            0.035
            * f.np.sign(f.np.sin(9 * t + 2 * f.np.sign(s)))
            * (abs(s) > 0.45)
            * (abs(s) < 1.1)
        )
        k.add(
            name, f.lathe(roller, 160, 160, relief=grooves), mud, root, rot=(0, 0, 90)
        )
        k.add(
            f"{name}_hub",
            f.shell(0.42, turns=5, growth=1.6, spire=0.3),
            brass,
            root,
            loc=(0, -1.27, 0),
        )
    guard = f.tube(f.ring(1.0, 1.0, 0.1, 20, 200), 60, 20, wide=5, hint=(0, 0, 1))
    k.add("h_guard", guard, felt, car, loc=(-1.85, -0.75, 0.85))
    k.add("h_belly", f.ball((1.9, 0.95, 0.75)), mud, car, loc=(-0.3, 0, 1.35))
    hoses = [
        [
            (x, -0.95, 1.7, 0.09),
            (x + 0.15, -1.15, 1.25, 0.09),
            (x - 0.1, -1.0, 0.8, 0.08),
        ]
        for x in (-0.9, -0.4, 0.1)
    ]
    k.add("h_hoses", f.gather([f.tube(p) for p in hoses]), mud, car)

    # the helmet: a hollow bell that leans back
    bell = k.empty("h_bell", car, loc=(-0.35, 0, 1.55), rot=(0, -13, 0))
    out = [(0, 1.98), (0.25, 2.0), (1.4, 1.95), (2.6, 1.72), (3.5, 1.15), (3.95, 0)]
    inside = [(3.7, 0), (3.3, 1.05), (2.5, 1.55), (1.4, 1.78), (0.25, 1.84), (0, 1.84)]
    form = f.upright(f.lathe([*out, *inside], steps=200, sides=140))
    form.verts *= (1.08, 0.88, 1)
    dome = k.add("h_dome", form, felt, bell)
    slot = k.add(
        "h_slot",
        f.ball((1.0, 0.95, 0.5), steps=50, sides=50),
        black,
        bell,
        loc=(1.25, -1.05, 2.45),
        rot=(0, 14, -25),
    )
    k.cut(dome, slot)
    k.add(
        "h_inside",
        f.ball((1.5, 1.2, 1.3), steps=50, sides=50),
        black,
        bell,
        loc=(-0.3, 0.15, 1.9),
    )
    a = f.np.radians(f.np.linspace(0, 360, 61))
    trim = [(2.17 * f.np.cos(t), 1.77 * f.np.sin(t), z) for t in a for z in (0.1,)]
    k.add(
        "h_trim",
        f.tube(
            [(*p, 0.075) for p in trim],
            400,
            20,
            relief=f.folds(6, 0.15, 1),
            closed=True,
        ),
        felt,
        bell,
    )
    k.add(
        "h_seam",
        f.tube(
            [(x * 0.985, y * 0.985, z + 0.42, 0.035) for x, y, z in trim],
            300,
            10,
            relief=f.folds(9, 0.4, 2),
            closed=True,
        ),
        brass,
        bell,
    )
    side = k.empty("h_ear_root", bell, loc=(-0.65, -1.42, 1.85), rot=(-14, 0, 8))
    k.add(
        "h_ear",
        f.shell(
            1.3, turns=8, growth=1.45, spire=0.75, deep=0.6, relief=f.folds(9, 0.05, 3)
        ),
        ear,
        side,
    )
    k.add(
        "h_ear_tip",
        f.shell(0.24, turns=4, growth=1.6, spire=1.4),
        brass,
        side,
        loc=(0, -0.62, 0),
    )
    for x, z in ((-1.75, 0.75), (-0.2, 0.62), (0.55, 0.8), (0.75, 1.35), (1.3, 1.0)):
        y = -0.88 * 1.97 * f.np.sqrt(max(1 - (x / 2.13) ** 2, 0))
        k.add("h_rivet", f.ball(0.075), brass, bell, loc=(x, y, z))

    # the hero's eye in the dark slot
    eye = k.empty("h_eye", bell, loc=(1.05, -1.0, 2.38), rot=(0, 0, -52))
    k.add(
        "h_eye_rim",
        f.lathe([(-0.12, 0.3), (-0.02, 0.4), (0.1, 0.37), (0.06, 0.28)], steps=40),
        rim,
        eye,
    )
    k.add(
        "h_lens",
        f.shell(0.33, turns=5, growth=1.75, deep=0.5, spire=0.35),
        lens,
        eye,
        rot=(0, 0, 90),
    )

    skin = f.folds(8, 0.05, 5)
    for name, p, back in (
        ("h_trunk", TRUNK, (-0.55, 0, 0.05)),
        ("h_horn", HORN, (-0.5, 0, 0.0)),
    ):
        o = k.add(
            name,
            f.tube(p, 180, 60, relief=skin),
            hide if name == "h_trunk" else felt,
            car,
        )
        jazda.soft(o, "soft", p, back, (0, 0.25, 0), 5)
    k.add(
        "h_trunk_eye",
        f.shell(0.2, turns=4, growth=1.7, spire=0.5),
        ear,
        car,
        loc=(1.75, -1.05, 3.45),
    )
    motor.ride("helm", 8, 1.1)
    k.sway(
        eye,
        rot=lambda i: (
            0,
            6 * motor.r.wave(i, 1, 20),
            16 * motor.r.wave(motor.r.pause(i, 60, 40), 1),
        ),
    )
    return frame
