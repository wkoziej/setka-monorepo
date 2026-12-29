# ABOUTME: Snail shell with two feelers: the sample object, which shows the contract of the library.
# ABOUTME: The feelers are separate objects with s from root (0) to tip (1), so a film can bend them.
import zaplecze  # noqa: F401

import forma as f
import kit as k

PATTERN = "wzór własny, przykład kontraktu"
SIZE = (2.21, 0.87, 1.33)  # metres: x, y, z
PARTS = ("muszla_rog_l", "muszla_rog_r")


def figure():
    root = k.empty("muszla")
    horn = k.paint(
        "muszla_rogowina",
        ["#4A2C1C", "#9A6A44", "#DDBB8C"],
        scale=1.4,
        ribs=0.6,
        rib_rate=18,
        rough=0.5,
    )
    flesh = k.paint(
        "muszla_cialo",
        ["#4E4336", "#8A7A64", "#BCAC90"],
        scale=1.2,
        wrinkles=0.8,
        rough=0.6,
    )
    k.add(
        "muszla_spirala",
        f.shell(1.0, spire=0.5, relief=f.folds(12, 0.05, 2)),
        horn,
        root,
        loc=(0, 0, 1.0),
    )
    for side, y in (("l", 0.22), ("r", -0.22)):
        form = f.tube(
            [
                (0.55, 0.6 * y, 0.45, 0.08),
                (1.2, 1.3 * y, 0.8, 0.045),
                (1.45, 1.6 * y, 1.3, 0.03),
                (1.5, 1.7 * y, 1.42, 0.06),
            ],
            50,
            14,
        )
        k.add(f"muszla_rog_{side}", form, flesh, root)
    return root
