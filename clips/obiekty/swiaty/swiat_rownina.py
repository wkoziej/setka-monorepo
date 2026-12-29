# ABOUTME: Evening plain with standing rocks: the sample world, which shows the contract of a background.
# ABOUTME: figure() builds the far things, mood() makes sky, ground and light, CAMERA is the first view.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k

PATTERN = "wzór własny, przykład kontraktu świata"
SIZE = (107.37, 81.76, 44.00)  # metres: x, y, z
PARTS = ()
CAMERA = ((0, -40, 5), (0, 0, 9), 40)  # place, aim, lens


def figure():
    root = k.empty("swiat_rownina")
    rock = k.paint(
        "swiat_rownina_skala",
        ["#4A2C24", "#8C5A42", "#C49468"],
        scale=0.25,
        wrinkles=1.0,
        rough=0.95,
    )
    rng = np.random.default_rng(3)
    for i, (x, y, high) in enumerate(
        ((-34, 60, 22), (-14, 95, 34), (26, 80, 28), (52, 120, 44))
    ):
        side = [(0, 0.3), (0.2, 0.2), (0.6, 0.15), (0.85, 0.2), (1, 0.02)]
        form = f.upright(
            f.lathe(
                [(q, r * rng.uniform(0.8, 1.2)) for q, r in side],
                50,
                32,
                relief=f.folds(6, 0.2, i),
            )
        )
        k.add(f"swiat_rownina_skala_{i}", form, rock, root, loc=(x, y, 0), size=high)
    return root


def mood(scroll=None):
    """Sky, ground and light. scroll: speed of the ground, for a drive."""
    far = "#D9B08A"
    k.sky(
        [(0, far), (0.06, "#C89A86"), (0.2, "#86788C"), (0.5, "#3E4A66")],
        fill="#8E90A4",
        fill_strength=0.45,
    )
    k.ground(
        ["#6A4630", "#A4744C", "#D0A47A"],
        far,
        near=50,
        end=220,
        dunes=0.3,
        bump=0.06,
        scroll=scroll,
    )
    k.lamp("sun", (-60, -50, 50), (0, 40, 8), 160000, "#FFD6A0", 10)
    k.lamp("sky_light", (50, -40, 40), (0, 40, 8), 40000, "#9CB0E0", 20)
