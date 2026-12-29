# ABOUTME: Broken loop of stone with stones and two small suns that float inside it.
# ABOUTME: The upper arc, the pebble, the tooth, the cone and each sun are separate parts with the origin in the middle.
import zaplecze  # noqa: F401

import forma as f
import kamien
import kit as k
import rzezba as r
import zielnik as z

PATTERN = "organic made from stone ... Dali_1.jpg: pęknięta obręcz jak ósemka, osobny łuk u góry, lewitujące kamienie, dwa białe słońca"
SIZE = (5.45, 2.50, 6.84)  # metres: x, y, z
PARTS = (
    "petla_luk",
    "petla_kamyk",
    "petla_zab",
    "petla_stozek",
    "petla_slonce_gora",
    "petla_slonce_dol",
)


def spot(x, y, *rest):
    """From the picture to metres: x, z and other values that stay."""
    return (x - 785) / 200, rest[0], (1425 - y) / 200, rest[1]


LOOP = [spot(*q) for q in (
    (770, 95, 0.25, 0.1), (690, 95, 0.2, 0.15), (590, 115, 0.12, 0.18), (460, 185, 0.05, 0.21), (355, 330, 0, 0.24),
    (310, 510, 0, 0.27), (335, 640, 0, 0.33), (400, 700, 0, 0.42), (335, 790, 0, 0.35), (302, 920, 0, 0.28),
    (345, 1110, 0, 0.29), (470, 1255, 0, 0.33), (620, 1330, 0, 0.4), (800, 1350, 0, 0.42), (970, 1325, 0, 0.38),
    (1130, 1220, 0, 0.31), (1250, 1060, 0, 0.28), (1285, 890, 0, 0.25), (1245, 760, 0, 0.28), (1165, 710, 0, 0.35),
    (1115, 640, 0, 0.45), (1115, 595, 0, 0.42),
)]  # fmt: skip
ARC = [spot(*q) for q in (
    (715, 330, -0.35, 0.42), (720, 255, -0.35, 0.46), (775, 170, -0.35, 0.38), (900, 115, -0.35, 0.27),
    (1040, 115, -0.35, 0.2), (1150, 165, -0.35, 0.18), (1232, 232, -0.35, 0.11),
)]  # fmt: skip
SUNS = {"gora": spot(1025, 322, -0.1, 0.25)[:3], "dol": spot(873, 1035, -0.3, 0.25)[:3]}


def carved(forms, low, high, cuts=(), voxel=0.035, seed=0, melt=0.15, flat=False):
    """Stone from melted forms, lit by the two suns."""
    clay = r.Clay(low, high, voxel)
    for form in forms:
        clay.add(form, melt)
    for form in cuts:
        clay.cut(form, 0.2)
    clay.carve(kamien.rough(2.5, 0.035, seed)).carve(kamien.rough(8, 0.016, seed + 50))
    if flat:
        clay.cut(r.slab((0, 0, -0.5), (9, 9, 1.0), 0.0))
    return kamien.warm(clay, clay.shape(), [(q, 1.0) for q in SUNS.values()], 1.3)


def part(root, name, shape, look):
    """A floating stone; its origin is in its middle."""
    middle = (shape.verts.min(0) + shape.verts.max(0)) / 2
    moved = f.Shape(shape.verts - middle, shape.faces, shape.s, shape.c)
    return k.add(name, moved, look, root, loc=middle)


def figure():
    root = k.empty("petla")
    look = kamien.pumice(
        "petla_kamien", ["#55504A", "#8C8880", "#B8B2A4"], "#FFD27A", 0.75, 9, 0.3
    )
    pale = kamien.pumice(
        "petla_jasny", ["#7C6E58", "#B0A084", "#D8CCB0"], "#FFD27A", 0.75, 11, 0.22
    )
    loop = carved(
        [kamien.strap(LOOP, 2.6, 70)],
        (-3.2, -1.6, -0.3),
        (3.2, 1.6, 7.3),
        seed=1,
        flat=True,
    )
    k.add("petla_obrecz", loop, look, root)
    arc = carved(
        [kamien.strap(ARC, 1.8, 40)], (-1.3, -1.7, 4.6), (3.0, 1.0, 7.3), seed=2
    )
    part(root, "petla_luk", arc, look)
    x, y, w, _ = spot(507, 432, -0.2, 0)
    part(root, "petla_kamyk", carved([r.ball((x, y, w), (0.42, 0.34, 0.33))], (x - 0.7, y - 0.7, w - 0.6), (x + 0.7, y + 0.7, w + 0.6), voxel=0.025, seed=3), pale)  # fmt: skip
    x, y, w, _ = spot(690, 700, -0.15, 0)
    tooth = [
        r.slab((x, y, w), (1.45, 1.2, 1.1), 0.35),
        r.limb([(x - 0.15, y, w - 0.3, 0.6), (x - 0.12, y, w - 1.0, 0.34)]),
    ]
    dents = [
        r.ball((x + 0.02, y - 0.3, w + 0.62), (0.16, 0.3, 0.2)),
        r.ball((x - 0.3, y + 0.2, w + 0.66), (0.2, 0.3, 0.14)),
    ]
    part(root, "petla_zab", carved(tooth, (x - 1.2, y - 1.1, w - 1.7), (x + 1.2, y + 1.1, w + 1.0), dents, seed=4, melt=0.3), pale)  # fmt: skip
    x, y, w, _ = spot(893, 850, -0.45, 0)
    cone = [
        r.ball((x, y, w + 0.12), (0.88, 0.7, 0.3)),
        r.limb([(x, y, w - 0.05, 0.6), (x - 0.1, y, w - 0.72, 0.2)]),
    ]
    dents = [r.ball((x - 0.1, y - 0.1, w + 0.44), (0.16, 0.14, 0.14))]
    part(root, "petla_stozek", carved(cone, (x - 1.2, y - 1.1, w - 1.2), (x + 1.2, y + 1.1, w + 0.7), dents, seed=5, melt=0.3), pale)  # fmt: skip
    core, shine = (
        z.light("petla_slonce", "#FFF6E0", 2.0),
        z.halo("petla_blask", "#FFE2A0", 1.3),
    )
    for side, place in SUNS.items():
        sun = k.empty(f"petla_slonce_{side}", root, place)
        k.add(f"petla_kula_{side}", f.ball(0.24), core, sun)
        k.add(f"petla_blask_{side}", f.ball(0.65), shine, sun)
    return root
