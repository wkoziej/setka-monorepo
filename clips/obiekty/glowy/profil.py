# ABOUTME: Stone wheel with a hollow; the edge of the hollow is the profile of a sleeping face. A candle lights it.
# ABOUTME: profil_plomien is the flame; its origin is at the wick, so it can lean and flicker.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kamien
import kit as k
import rzezba as r
import zielnik as z

PATTERN = "organic made from stone ... Beksiński_5.jpg: okrągły kamień, zagłębienie z krawędzią w kształcie profilu, plaster otworów, świeca w niszy"
SIZE = (6.97, 2.50, 6.88)  # metres: x, y, z
PARTS = ("profil_plomien",)
R = 3.45
EDGE = (  # the hollow in pixels of the picture; the left side is the face
    (480, 250), (500, 350), (560, 430), (630, 455), (672, 510), (688, 580), (680, 630), (715, 690), (760, 745),
    (815, 800), (800, 826), (742, 842), (776, 866), (776, 886), (738, 900), (778, 922), (768, 946), (722, 964),
    (772, 992), (764, 1022), (722, 1040), (660, 1035), (625, 1090), (600, 1200), (800, 1250), (1000, 1210),
    (1180, 1010), (1300, 790), (1325, 550), (1230, 330), (1050, 205), (800, 150), (590, 180),
)  # fmt: skip
CANDLE = (1043, 612)
PITS = ((430, 760, 0.25), (412, 362, 0.13), (312, 470, 0.14), (228, 480, 0.13), (262, 565, 0.11), (515, 558, 0.09),
        (258, 650, 0.1), (186, 705, 0.14), (215, 825, 0.11), (240, 925, 0.13), (283, 1070, 0.14), (350, 1135, 0.13),
        (385, 1230, 0.13), (458, 910, 0.1), (445, 1135, 0.08), (510, 1175, 0.08), (340, 737, 0.06), (380, 858, 0.06),
        (385, 645, 0.06), (335, 785, 0.07), (270, 855, 0.07))  # fmt: skip


def spot(x, y):
    """From the picture to metres in the plane of the wheel."""
    return (x - 780) / 192, (720 - y) / 192 + R


def wheel(radius, deep, round_):
    """Thick disc round the y axis with round edges."""

    def distance(p):
        q = (
            np.stack(
                [np.hypot(p[..., 0], p[..., 2] - R) - radius, np.abs(p[..., 1]) - deep],
                -1,
            )
            + round_
        )
        return (
            np.linalg.norm(np.maximum(q, 0), axis=-1)
            + np.minimum(q.max(-1), 0)
            - round_
        )

    return (
        distance,
        np.array((-radius, -deep, R - radius)),
        np.array((radius, deep, R + radius)),
    )


def hollow(line, floor):
    """Everything in front of `floor` inside the closed line."""
    line = np.array([spot(*q) for q in line])

    def distance(p):
        # all depths have the same outline, so one layer is enough
        q = p[:, 0][:, :, [0, 2]]
        best, inside = np.full(q.shape[:2], np.inf), np.zeros(q.shape[:2], bool)
        for a, b in zip(line, np.roll(line, -1, 0), strict=True):
            way = b - a
            t = np.clip((q - a) @ way / (way @ way), 0, 1)
            best = np.minimum(best, np.linalg.norm(q - a - t[..., None] * way, axis=-1))
            up = (a[1] > q[..., 1]) != (b[1] > q[..., 1])
            rise = way[1] if way[1] else 1e-9
            inside ^= up & (q[..., 0] < way[0] * (q[..., 1] - a[1]) / rise + a[0])
        flat = np.where(inside, -best, best)[:, None]
        return np.maximum(flat, p[..., 1] - floor)

    return distance, np.array((line[:, 0].min(), -2.0, line[:, 1].min())), np.array((line[:, 0].max(), floor, line[:, 1].max()))  # fmt: skip


def cell(place, size, turn):
    """Oval hole: size is half of its length, depth and width; turn is its angle in the plane of the wheel."""
    ball = r.ball((0, 0, 0), size)[0]
    a, b = np.cos(turn), np.sin(turn)
    way = np.array([[a, 0, b], [0, 1, 0], [-b, 0, a]])
    far = np.array((max(size[0], size[2]), size[1], max(size[0], size[2])))
    place = np.array(place)
    return lambda p: ball((p - place) @ way.T), place - far, place + far


def figure():
    root = k.empty("profil")
    rng = np.random.default_rng(6)
    clay = r.Clay((-3.7, -1.5, -0.2), (3.7, 1.3, 7.2), 0.035)
    clay.add(wheel(R, 1.05, 0.55))
    clay.cut(hollow(EDGE, -0.25), 0.1)
    # nose, lips and chin: small round forms that throw shadows
    for x, y, size in (
        (762, 795, (0.28, 0.34, 0.16)),
        (742, 874, (0.17, 0.25, 0.06)),
        (744, 932, (0.17, 0.27, 0.08)),
        (706, 1006, (0.3, 0.3, 0.17)),
    ):
        a, b = spot(x, y)
        clay.add(r.ball((a, -1.0, b), size), 0.14)
    # cheek and brow: the face falls back to the left of its edge
    for x, y, size in ((560, 640, 0.4), (600, 830, 0.32), (640, 960, 0.2)):
        a, b = spot(x, y)
        clay.add(r.ball((a, -0.85, b), (size * 1.3, 0.5, size * 1.5)), 0.35)
    a, b = spot(655, 690)  # the closed eye
    for left, right, height in (
        (690, 800, 842),
        (665, 770, 900),
        (690, 760, 964),
    ):  # nostril, mouth, chin
        q, w = spot(left, height - 6), spot(right, height)
        clay.cut(
            r.limb(
                [
                    (q[0], -1.12, q[1], 0.02),
                    ((q[0] + w[0]) / 2, -1.1, w[1], 0.035),
                    (w[0], -1.0, w[1], 0.04),
                ]
            ),
            0.12,
        )
    clay.cut(
        r.limb(
            [
                (a - 0.28, -1.12, b - 0.05, 0.07),
                (a, -1.2, b - 0.14, 0.11),
                (a + 0.25, -1.1, b - 0.08, 0.07),
            ]
        ),
        0.12,
    )
    x, y = spot(*CANDLE)
    clay.cut(r.ball((x, -0.55, y + 0.55), (0.72, 0.85, 0.72)), 0.15)
    clay.carve(kamien.rough(2.0, 0.05, 1)).carve(kamien.rough(8, 0.026, 2))
    # honeycomb of holes in the hollow, away from the candle and from the face
    line = np.array([spot(*q) for q in EDGE])
    holes = []  # middle, half width, points along the axis
    for size in np.linspace(0.21, 0.055, 14000):
        a, b = rng.uniform((-1.6, 0.8), (2.9, 6.5))
        turn = np.arctan2(b - y - 0.35, a - x) + rng.normal(
            0, 0.35
        )  # rays from the flame
        long = size * rng.uniform(1.2, 1.9)
        axis = np.linspace(size - long, long - size, 5)[:, None] * (
            np.cos(turn),
            np.sin(turn),
        ) + (a, b)
        gap = np.linalg.norm(line - axis[:, None], axis=-1).min()
        in_hole = (
            all(clay.at((q[0], -0.7, q[1])) > 0.1 for q in axis) and gap > size + 0.02
        )
        near = np.hypot(*(axis - (x, y + 0.35)).T).min() < 0.75 + size
        if (
            in_hole
            and not near
            and all(
                np.linalg.norm(axis[:, None] - q, axis=-1).min() > size + w + 0.045
                for q, w in holes
            )
        ):
            holes.append((axis, size))
            clay.cut(cell((a, -0.22, b), (long, 0.42, size), turn), 0.06)
    for a, b, w in PITS:
        q = spot(a, b)
        clay.cut(r.ball((q[0], -0.98, q[1]), (w, 0.4, w * 1.15)), 0.07)
    clay.cut(r.slab((0, 0, -0.42), (8, 8, 1.0), 0.0))
    fire = (x, -0.62, y + 0.45)
    stone = kamien.warm(
        clay, clay.shape(), [(fire, 0.8), ((x - 0.3, -2.1, y + 0.4), 0.4)], 1.35, 0.2
    )
    look = kamien.pumice(
        "profil_kamien",
        ["#5C574F", "#989086", "#C4BCB0"],
        "#FF8E3C",
        0.62,
        11,
        0.36,
        "#2A231C",
    )
    k.add("profil_kamien", stone, look, root)
    wax = [(-0.22, 0.09), (0, 0.075), (0.22, 0.07), (0.25, 0.05), (0.24, 0.005)]
    k.add(
        "profil_swieca",
        f.upright(f.lathe(wax, 30, 24)),
        z.light("profil_swieca", "#FFC040", 1.0),
        root,
        loc=(x, -0.62, y),
    )
    flame = k.empty("profil_plomien", root, (x, -0.62, y + 0.24))
    tongue = [(0, 0.01), (0.06, 0.07), (0.16, 0.1), (0.3, 0.06), (0.44, 0.005)]
    k.add(
        "profil_ogien",
        f.upright(f.lathe(tongue, 40, 24)),
        z.light("profil_ogien", "#FFF4C8", 1.8),
        flame,
    )
    k.add(
        "profil_blask",
        f.ball(0.42),
        z.halo("profil_blask", "#FFC060", 0.9),
        flame,
        loc=(0, 0, 0.2),
    )
    return root
