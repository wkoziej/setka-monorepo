# ABOUTME: Test frame "olbrzym": the giant with cracked skin and a stack of shells on its back.
# ABOUTME: In the finale the whole world of the clip turns out to be this stack.
import forma as f
import kit as k
import oddech

HORIZON = "#CDBC84"


def tentacle(points, relief=None):
    return f.tube(points, steps=70, sides=24, relief=relief)


def figure():
    """The giant with its stack of shells and its breath. Returns the empty that carries it all."""
    skin = k.paint(
        "skin",
        ["#3B2E2C", "#6B5540", "#927A55", "#A88C62"],
        scale=0.7,
        cracks=0.35,
        bump=0.6,
        crack_scale=1.5,
        wrinkles=0.6,
        low=("#1C0F2A", 0.2, 3.0),
        rough=0.5,
        coat=0.15,
    )
    ribbed = k.paint(
        "ribbed",
        ["#4E3A30", "#86694A", "#AE8D62", "#CDB48A"],
        scale=0.7,
        ribs=0.8,
        rib_rate=34,
        cracks=0.15,
        crack_scale=2.2,
        low=("#2A1836", 0.0, 2.3),
        rough=0.42,
        coat=0.25,
    )
    core = k.paint(
        "core",
        ["#33241F", "#5E4534", "#8A6A4A"],
        scale=1.0,
        ribs=0.9,
        rib_rate=46,
        rough=0.45,
        coat=0.2,
    )
    slate = k.paint(
        "slate",
        ["#20242B", "#3E4646", "#5D6150", "#76694C"],
        scale=1.0,
        cracks=0.6,
        crack_scale=4.0,
        wrinkles=0.8,
        rough=0.45,
        coat=0.3,
    )
    pale = k.paint(
        "pale",
        ["#6A5A48", "#A3937A", "#D2C5A6"],
        scale=1.2,
        ribs=1.0,
        rib_rate=60,
        rough=0.5,
        coat=0.2,
    )
    rust = k.paint(
        "rust",
        ["#3E2A20", "#6E4A35", "#94694A"],
        scale=1.5,
        ribs=0.7,
        rib_rate=9,
        wrinkles=0.8,
        rough=0.6,
    )

    # the big shell is the whole back of the giant
    growth = f.folds(9, 0.018, seed=2)
    back = k.empty("back", loc=(-3.0, -0.7, 2.6))
    k.add(
        "shell_big",
        f.shell(
            3.5,
            turns=1.35,
            growth=3.0,
            deep=1.0,
            end=-0.9,
            turn=-1,
            relief=growth,
            sides=72,
        ),
        ribbed,
        back,
    )
    k.add(
        "shell_core",
        f.shell(
            1.15,
            turns=6,
            growth=2.1,
            deep=1.2,
            spire=0.55,
            end=-0.6,
            turn=-1,
            relief=f.folds(12, 0.03, seed=5),
        ),
        core,
        back,
        loc=(-0.05, -0.45, -0.05),
    )

    wrinkle = f.folds(2.2, 0.03, seed=8)
    parts = [
        f.tube(
            [
                (-2.6, 0.5, 1.6, 1.1),
                (-1.0, 0.3, 1.8, 1.4),
                (0.5, 0, 2.1, 1.6),
                (1.9, 0, 3.1, 1.15),
                (3.2, 0, 4.0, 0.68),
                (4.2, -0.05, 4.5, 0.5),
                (4.75, -0.05, 4.62, 0.4),
            ],
            steps=120,
            sides=64,
            relief=wrinkle,
        ),
        # the foot and its roots
        f.tube(
            [
                (-6.6, 0.3, 0.05, 0.05),
                (-5.6, 0.4, 0.2, 0.25),
                (-4.2, 0.5, 0.45, 0.55),
                (-2.0, 0.3, 0.8, 1.0),
                (-0.6, 0, 0.75, 1.05),
                (0.9, 0, 0.7, 0.9),
                (1.7, 0, 0.3, 0.4),
            ],
            relief=wrinkle,
        ),
        tentacle(
            [
                (1.2, -0.3, 0.35, 0.3),
                (2.6, -0.6, 0.12, 0.13),
                (4.2, -0.5, 0.06, 0.06),
                (5.4, -0.9, 0.03, 0.02),
            ]
        ),
        tentacle(
            [(1.2, 0.3, 0.45, 0.3), (2.4, 0.4, 0.3, 0.12), (3.9, 0.3, 0.08, 0.03)]
        ),
        # feelers
        tentacle(oddech.FEELERS[0]),
        tentacle(oddech.FEELERS[1]),
        tentacle(oddech.FEELERS[2]),
        # the saddle under the second snail
        f.tube([(-1.6, 0, 3.6, 0.9), (0.2, 0, 3.7, 1.0), (1.7, 0, 3.7, 0.55)]),
    ]
    k.merge("body", [k.add("part", p, skin) for p in parts], 0.035, soften=14)

    # the second snail: a sphere that wears its spiral on the side
    middle = k.empty("middle", loc=(0.35, -0.1, 5.05))
    bulb = [
        f.lathe(
            [
                (-1.62, 0),
                (-1.45, 0.62),
                (-0.7, 1.24),
                (0.2, 1.4),
                (1.1, 1.1),
                (1.5, 0.55),
                (1.62, 0),
            ],
            relief=f.folds(3, 0.015, seed=4),
        ),
        f.tube([(-0.9, 0, 0.6, 0.75), (-0.2, 0, 1.0, 0.75), (0.7, 0, 0.95, 0.65)]),
    ]
    k.merge("bulb", [k.add("part", p, slate, middle) for p in bulb], 0.03, soften=16)
    k.add(
        "shell_middle",
        f.shell(
            1.15,
            turns=7,
            growth=1.75,
            deep=0.8,
            spire=0.35,
            end=-1.2,
            relief=f.folds(14, 0.03, seed=6),
        ),
        pale,
        middle,
        loc=(0.2, -1.2, 0),
    )
    for i, h in enumerate(oddech.HORNS):
        k.add(f"horn_{i}", tentacle(h, f.folds(3.5, 0.06, seed=i)), rust, middle)

    # the third shell and its thin loop
    top = k.empty("top", middle, loc=(-0.4, -0.05, 2.25))
    k.add(
        "shell_top",
        f.shell(
            1.2,
            turns=1.4,
            growth=2.7,
            deep=1.0,
            end=-1.4,
            relief=f.folds(16, 0.035, seed=9),
        ),
        pale,
        top,
    )
    k.add(
        "top_core",
        f.shell(0.48, turns=6, growth=1.8, deep=1.2, spire=0.4, end=-1.0),
        core,
        top,
        loc=(0, -0.2, 0),
    )
    loop = [
        (-0.25, 0, 0.55, 0.3),
        (-0.42, 0, 1.2, 0.07),
        (-0.75, 0, 1.7, 0.03),
        (-0.6, 0, 2.1, 0.025),
        (0, 0, 2.25, 0.025),
        (0.55, 0, 2.05, 0.03),
        (0.6, 0, 1.6, 0.035),
        (0.42, 0, 1.2, 0.07),
        (0.25, 0, 0.55, 0.3),
    ]
    k.add("loop", tentacle(loop), rust, top)

    oddech.animate()
    root = k.empty("giant")
    for name in ("back", "body", "middle"):
        k.obj(name).parent = root
    return root


def build():
    k.sky(
        [
            (0.0, HORIZON),
            (0.02, "#D0C190"),
            (0.07, "#A9AD84"),
            (0.16, "#8A917C"),
            (0.27, "#7F796B"),
            (0.36, "#6E625A"),
        ],
        fill="#87907F",
        fill_strength=0.42,
    )
    k.ground(
        ["#33222F", "#59434A", "#7D6760"],
        HORIZON,
        near=33,
        end=95,
        dunes=0.5,
        bump=0.12,
    )
    figure()

    k.lamp("key", (-7, -11, 11), (-1.5, 0, 3.2), 3500, "#FFDFAC", 6)
    k.lamp("rim", (9, 9, 6), (0, 0, 4), 1300, "#E9DDBB", 5)
    k.lamp("cold", (-11, 5, 7), (-1, 0, 4), 1100, "#A6D0CC", 5)
    k.camera((0.6, -31, 2.7), (0.6, 0, 4.75), 60)
    return {"brush": 3, "grain": 0.02}
