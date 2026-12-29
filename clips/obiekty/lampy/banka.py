# ABOUTME: Glass bubble lantern on thin cords, with air bubbles in the glass and a disc of light below it.
# ABOUTME: banka_wahadlo swings the whole lantern from the top of the cords; banka_krazek is the disc.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import zielnik as z

PATTERN = "organic inside light buble_1.jpg: kula z pęcherzykami, kremowy kołnierz, pęk linek, świecący krążek"
SIZE = (3.00, 3.00, 9.72)  # metres: x, y, z
PARTS = ("banka_wahadlo", "banka_krazek")
R = 1.5  # radius of the glass
LOOKS = {  # glass, heart, strength, body, stain
    "bursztyn": ("#D2B8A4", "#FFDC98", 1.5, 0.42, "#DCC4A4"),
    "zielen": ("#4E9A74", "#D8F0A0", 0.9, 0.42, "#7FA84A"),
    "roza": ("#B898A0", "#FFE8E8", 2.0, 0.5, "#C8B0A8"),
}


def build(name, parent=None, top=10.0, look="bursztyn", disc=True, specks=420, seed=0):
    """A lantern that hangs from the height `top`; its names start with `name`. Returns the swinging part."""
    rng = np.random.default_rng(seed)
    swing = k.empty(f"{name}_wahadlo", parent, (0, 0, top))
    centre = np.array((0, 0, R + 0.36 - top))
    tint, heart, strength, body, stain = LOOKS[look]
    k.add(
        f"{name}_szklo",
        f.ball(R, steps=48, sides=64),
        z.bubble(f"{name}_szklo", tint, heart, strength, body, stain),
        swing,
        loc=centre,
    )
    ways = czesci.spread(specks, seed) + rng.normal(0, 0.05, (specks, 3))
    dots = [
        f.ball(q, w * R * rng.uniform(0.9, 0.975), 5, 6)
        for q, w in zip(rng.uniform(0.012, 0.034, specks), f.unit(ways), strict=True)
    ]
    k.add(
        f"{name}_pecherzyki",
        f.gather(dots),
        z.light(f"{name}_pecherzyki", "#FFF6DC", 1.1),
        swing,
        loc=centre,
    )
    cream = k.paint(
        f"{name}_kolnierz", ["#CDBB9C", "#EEDFC2", "#FBF2DE"], wrinkles=0.2, rough=0.5
    )
    clay = k.paint(f"{name}_kapturek", ["#5E5048", "#8A7A6E", "#A89888"], rough=0.7)
    rim = [(-0.1, 0.42), (0, 0.5), (0.07, 0.56), (0.12, 0.52), (0.14, 0.1)]
    dome = [(0.1, 0.36), (0.2, 0.36), (0.32, 0.27), (0.4, 0.1), (0.41, 0.01)]
    neck = centre + (0, 0, R)
    k.add(f"{name}_kolnierz", f.upright(f.lathe(rim, 30, 48)), cream, swing, loc=neck)
    k.add(f"{name}_kapturek", f.upright(f.lathe(dome, 24, 40)), clay, swing, loc=neck)
    cords = []
    low, long = neck[2] + 0.33, -neck[2] - 0.33
    for i in range(5):
        a = i * 1.26 + rng.uniform(-0.3, 0.3)
        steps = np.linspace(0, 1, 6)
        sag = 0.12 * np.sin(np.pi * steps) * rng.uniform(-1, 1, (2, 6))
        x = 0.18 * np.cos(a) * (1 - 0.15 * steps) + sag[0]
        y = 0.18 * np.sin(a) * (1 - 0.15 * steps) + sag[1]
        cords.append(
            czesci.wire(list(zip(x, y, low + long * steps, strict=True)), 0.02, 40, 6)
        )
    k.add(
        f"{name}_linki",
        f.gather(cords),
        k.paint(f"{name}_linki", ["#BDB59A", "#EEE8D0"], rough=0.5),
        swing,
    )
    if disc:
        plate = [(-0.03, 0.02), (-0.03, 0.95), (0, 1.04), (0.03, 0.95), (0.03, 0.02)]
        k.add(
            f"{name}_krazek",
            f.upright(f.lathe(plate, 24, 56)),
            z.light(f"{name}_krazek", "#FFF6DC", 1.35),
            swing,
            loc=(0, 0, 0.33 - top),  # it touches the ball,
        )
    return swing


def figure(look="bursztyn"):
    root = k.empty("banka")
    build("banka", root, look=look)
    return root
