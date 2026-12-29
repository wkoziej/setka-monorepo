# ABOUTME: Test frame "dziecko": a small snail from odd shells, with red felt horns, on sand.
# ABOUTME: Its horns are the only strong color in the whole clip.
import forma as f
import kit as k

HORNS = [
    [
        (0.35, 0.4, 3.15, 0.42),
        (0.3, 0.4, 3.75, 0.2),
        (0.16, 0.4, 5.0, 0.12),
        (0.0, 0.4, 6.3, 0.075),
    ],
    [
        (0.6, 0.35, 3.2, 0.36),
        (0.78, 0.35, 3.8, 0.17),
        (0.98, 0.35, 4.6, 0.1),
        (1.25, 0.35, 5.2, 0.075),
    ],
    [
        (1.35, 0.5, 2.95, 0.4),
        (1.75, 0.45, 3.6, 0.19),
        (2.05, 0.45, 4.15, 0.1),
        (2.45, 0.45, 4.65, 0.09),
    ],
]


def figure():
    """The child, with its neck towards -x. Returns the empty that carries it."""
    root = k.empty("child")
    red = k.paint(
        "red",
        ["#3E0A10", "#7E1519", "#A5241F", "#B93A2A"],
        scale=1.2,
        ribs=0.6,
        rib_rate=60,
        bands=0.5,
        wrinkles=0.6,
        stripes=("#E6D8CC", 0.8, 0.15),
        patches=("#E9DDD2", 0.4),
        rough=0.5,
        coat=0.2,
    )
    white = k.paint(
        "white",
        ["#A9A6A4", "#D3CFC9", "#ECE7DE"],
        scale=1.2,
        ribs=0.45,
        rib_rate=70,
        wrinkles=0.4,
        patches=("#4A0D16", 0.42),
        dark="#6B5A55",
        rough=0.55,
    )
    cream = k.paint(
        "cream",
        ["#B7A288", "#DCC9AC", "#F0E3CB"],
        scale=1.2,
        ribs=0.5,
        rib_rate=16,
        wrinkles=0.3,
        dark="#7A6048",
        rough=0.5,
        coat=0.1,
    )
    skin = k.paint(
        "skin",
        ["#A98360", "#D0AA88", "#E6C9AC"],
        scale=1.0,
        cracks=0.2,
        crack_scale=11,
        wrinkles=0.3,
        dark="#5E3A26",
        low=("#6B4520", 0.05, 0.9),
        rough=0.5,
        coat=0.1,
    )
    felt = k.paint(
        "felt",
        ["#8E1206", "#C4200C", "#E03616"],
        scale=2,
        rough=0.95,
        sheen=0.7,
        dark="#5A0A05",
    )
    bark = k.paint(
        "bark",
        ["#7B5A4A", "#A98774", "#CDB09A"],
        scale=2,
        ribs=1.0,
        rib_rate=9,
        bands=0.6,
        dark="#4A3026",
    )

    # the two big shells: the red one in front, the white one is an arch behind it
    k.add(
        "shell_white",
        f.shell(
            1.95,
            turns=2,
            growth=2.6,
            deep=0.8,
            end=-1.25,
            turn=-1,
            relief=f.folds(14, 0.02, seed=1),
        ),
        white,
        root,
        loc=(0.75, 0.55, 1.72),
    )
    k.add(
        "shell_low",
        f.shell(
            1.55,
            turns=6,
            growth=2.3,
            deep=1.1,
            spire=0.7,
            end=-2.4,
            turn=1,
            relief=f.folds(16, 0.02, seed=2),
        ),
        red,
        root,
        loc=(0.35, -0.5, 1.33),
    )

    # the white cap with a spout
    cap = k.empty("cap", root, loc=(-0.75, 0.15, 3.15), rot=(0, 35, 0))
    dome = f.lathe(
        [
            (-1.0, 0),
            (-0.9, 0.62),
            (-0.45, 0.95),
            (0.15, 0.9),
            (0.6, 0.62),
            (0.95, 0.3),
            (1.5, 0.14),
            (2.0, 0.09),
            (2.12, 0.13),
            (2.24, 0.14),
            (2.33, 0.09),
            (2.37, 0.0),
        ],
        steps=160,
        relief=f.folds(4, 0.025, seed=3),
    )
    k.add("shell_cap", dome, cream, cap, rot=(0, 0, 180))
    k.add(
        "cap_rim",
        f.lathe([(-0.4, 0.9), (-0.32, 1.03), (-0.2, 1.05), (-0.1, 0.9)], steps=30),
        cream,
        cap,
        rot=(0, 0, 180),
    )

    # the body
    neck = [
        f.tube(
            [
                (0.9, -0.55, 0.3, 0.38),
                (0.0, -0.75, 0.42, 0.5),
                (-0.75, -0.8, 0.72, 0.66),
                (-1.15, -0.8, 1.35, 0.5),
                (-1.45, -0.8, 1.95, 0.33),
                (-1.62, -0.8, 2.25, 0.2),
            ],
            relief=f.folds(3, 0.025, seed=6),
        ),
        f.tube(
            [
                (-1.55, -0.8, 2.1, 0.24),
                (-1.75, -0.8, 2.45, 0.09),
                (-2.0, -0.8, 2.75, 0.065),
                (-2.13, -0.8, 2.85, 0.11),
            ]
        ),
    ]
    k.merge("neck", [k.add("part", p, skin, root) for p in neck], 0.022, soften=8)

    # the empty tube beside the neck
    k.add(
        "tube",
        f.tube(
            [
                (-0.9, -0.6, 0.28, 0.24),
                (-1.5, -0.75, 0.3, 0.27),
                (-2.05, -0.95, 0.34, 0.33),
            ],
            relief=f.folds(6, 0.08, seed=7),
            wall=0.2,
            depth=0.9,
        ),
        bark,
        root,
    )
    for i, h in enumerate(HORNS):
        horn = f.tube(h, steps=70, sides=24, relief=f.folds(9, 0.05, seed=i))
        k.add(f"horn_{i}", horn, felt, root)
        k.add(f"fuzz_{i}", f.fuzz(horn, 26000, 0.06, seed=i), felt, root)
    return root


def build():
    k.sky(
        [(-0.2, "#A07F68"), (0.0, "#A98B70"), (0.2, "#8E8073")],
        fill="#9FA6B4",
        fill_strength=0.75,
    )
    k.ground(
        ["#7C5B48", "#93705A", "#A57F65", "#B58D6F"],
        "#A98B70",
        near=30,
        end=90,
        grain=0.7,
        dunes=0.35,
        bump=0.07,
        streaks=1.0,
    )
    grit = k.paint("grit", ["#5B4A40", "#B07A4C", "#D9C6AE"], scale=3)
    k.add("pebbles", f.pebbles(9000, (-9, 9, -8, 12), (0.008, 0.05), seed=4), grit)
    figure()

    k.lamp("sun", (12, -7, 6.5), (0, 0, 1.5), 4200, "#FFB36B", 1.6)
    k.lamp("sky_light", (-8, -9, 9), (0, 0, 1.5), 900, "#C9D4EA", 7)
    k.camera((0.2, -19, 6.6), (0.2, 0, 3.0), 50, focus=(0, -1.2, 1.8), fstop=0.8)
    return {"brush": 1.5, "grain": 0.015}
