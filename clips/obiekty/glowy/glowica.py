# ABOUTME: Porous stone in the form of a head without a face: an oval window, and a small lamp on a thread.
# ABOUTME: glowica_wahadlo is the thread with the lamp; it swings from the upper edge of the window.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kamien
import kit as k
import rzezba as r
import zielnik as z

PATTERN = "organic made from stone ... Beksiński_2.jpg: porowata kopuła na szyi, owalne okno na wylot, głębokie bruzdy, żółta lampka na nitce"
SIZE = (5.07, 3.80, 7.01)  # metres: x, y, z
PARTS = ("glowica_wahadlo",)
LAMP = (0.75, 0.0, 3.4)
HOOK = 5.62


def figure():
    root = k.empty("glowica")
    clay = r.Clay((-2.9, -2.4, -0.2), (2.9, 2.4, 7.3), 0.04)
    clay.add(r.ball((0, 0, 4.6), (2.45, 1.75, 2.4)))
    clay.add(
        r.limb(
            [
                (0.05, 0, 3.6, 1.75),
                (0.05, 0, 2.3, 1.3),
                (0, 0, 1.2, 0.78),
                (0, 0, 0.7, 0.95),
            ]
        ),
        0.5,
    )
    clay.add(r.ball((0, 0, 0.45), (1.38, 1.2, 0.85)), 0.35)
    ridges = [  # tendons between the dome and the foot
        [(-1.35, -1.35, 5.0, 0.36), (-1.3, -1.6, 3.6, 0.42), (-0.85, -1.5, 2.4, 0.4), (-0.4, -1.15, 1.4, 0.36), (-0.1, -1.0, 0.1, 0.3)],
        [(2.0, -1.0, 4.4, 0.34), (1.75, -1.3, 3.0, 0.38), (0.95, -1.45, 1.95, 0.38), (0.15, -1.25, 1.35, 0.3)],
        [(-2.2, -0.35, 4.4, 0.36), (-1.95, -0.6, 3.2, 0.34), (-1.3, -0.75, 2.0, 0.3), (-0.8, -0.7, 1.1, 0.26), (-1.05, -0.8, 0.3, 0.24)],
        [(1.9, 0.6, 3.4, 0.3), (1.2, 0.4, 2.0, 0.3), (0.75, 0.1, 1.0, 0.25)],
        [(-0.9, 1.4, 4.4, 0.3), (-0.7, 1.4, 2.8, 0.28), (-0.2, 1.0, 1.5, 0.25)],
        [(0.9, 1.4, 4.4, 0.3), (0.9, 1.3, 2.8, 0.28), (0.3, 0.9, 1.4, 0.25)],
    ]  # fmt: skip
    for line in ridges:
        clay.add(r.limb(line), 0.16)
    # stone behind the left furrow, so that the furrow does not go through
    clay.add(r.ball((-1.25, 0.1, 2.8), (0.55, 0.75, 1.0)), 0.3)
    grooves = [
        [(-2.15, -1.15, 4.8, 0.5), (-1.98, -1.25, 3.7, 0.54), (-1.5, -1.35, 2.6, 0.5), (-0.88, -1.2, 1.6, 0.36), (-0.66, -1.25, 0.8, 0.24)],
        [(1.8, -1.6, 3.4, 0.2), (1.4, -1.75, 2.5, 0.3), (0.75, -1.75, 1.95, 0.32), (0.15, -1.55, 1.6, 0.26)],
        [(2.35, -0.6, 4.4, 0.24), (2.2, -0.75, 3.4, 0.24), (1.45, -0.85, 2.1, 0.26), (0.95, -0.85, 1.2, 0.24)],
        [(-0.1, -1.75, 2.2, 0.2), (0.25, -1.5, 1.45, 0.24), (0.42, -1.35, 0.85, 0.26), (0.6, -1.4, 0.4, 0.12)],
        [(0.0, 1.6, 4.6, 0.3), (0.1, 1.5, 3.0, 0.25), (0.0, 1.1, 1.4, 0.2)],
    ]  # fmt: skip
    for line in grooves:
        clay.cut(r.limb(line), 0.08)
    # the dark cave at the left
    clay.cut(r.ball((-1.98, -1.1, 4.1), (0.42, 1.05, 1.0)), 0.06)
    # the window: a tunnel that opens to the viewer
    clay.cut(r.ball((0.42, 0, 4.05), (1.18, 7, 1.58)), 0.1)
    clay.cut(r.ball((0.32, -2.0, 4.0), (1.5, 1.5, 2.0)), 0.07)
    # its lower edge is a wedge, and small bites break the oval
    clay.cut(r.ball((0.55, -1.6, 2.75), (0.5, 0.75, 0.6)), 0.12)
    rng = np.random.default_rng(12)
    for a in np.radians((5, 28, 105, 128, 150, 172, 196, 218, 243, 290, 312, 338)):
        size = rng.uniform(0.16, 0.27)
        place = (0.42 + 1.2 * np.cos(a), rng.uniform(-0.9, -0.3), 4.05 + 1.6 * np.sin(a))  # fmt: skip
        clay.cut(r.ball(place, (size, 2.2 * size, 1.3 * size)), 0.12)
    clay.carve(kamien.rough(2.2, 0.07, 1)).carve(kamien.rough(7, 0.04, 2))
    rng = np.random.default_rng(4)
    skin = clay.shape()
    # holes on the dome, but not in the window
    outside = lambda p: np.hypot((p[:, 0] - 0.4) / 1.5, (p[:, 2] - 4.05) / 1.9) > 1
    dome = lambda p, n: ((p[:, 2] > 4.4) + 0.12) * outside(p)
    places, _ = czesci.sow(skin, 260, dome, 3)
    kamien.holes(clay, places, 0.05 + 0.2 * rng.random(260) ** 2.2)
    clay.cut(r.slab((0, 0, -0.5), (6, 6, 1.0), 0.0))
    stone = kamien.warm(clay, clay.shape(), [(LAMP, 1.0)], 1.3)
    look = kamien.pumice(
        "glowica_kamien", ["#50544E", "#98A49E", "#D8E4DE"], "#FFB030", 1.0, 9, 0.3
    )
    k.add("glowica_kamien", stone, look, root)
    swing = k.empty("glowica_wahadlo", root, (LAMP[0], 0, HOOK))
    thread = k.paint("glowica_nitka", ["#1A140C", "#3A2C18"])
    down = LAMP[2] - HOOK
    k.add(
        "glowica_nitka",
        f.tube([(0, 0, 0.15, 0.014), (0, 0, down, 0.014)], 4, 8),
        thread,
        swing,
    )
    k.add(
        "glowica_lampka",
        f.ball(0.15),
        z.light("glowica_lampka", "#FFF8D8", 2.0),
        swing,
        loc=(0, 0, down),
    )
    k.add(
        "glowica_blask",
        f.ball(0.5),
        z.halo("glowica_blask", "#FFD040", 1.4),
        swing,
        loc=(0, 0, down),
    )
    return root
