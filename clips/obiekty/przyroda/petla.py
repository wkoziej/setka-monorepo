# ABOUTME: Broken loop of stone with stones and two small suns that float inside it.
# ABOUTME: The upper arc, the pebble, the tooth, the cone and each sun are separate parts with the origin in the middle.
import zaplecze  # noqa: F401

import forma as f
import kamien
import kit as k
import rzezba as r
import zielnik as z

PATTERN = "organic made from stone ... Dali_1.jpg: pęknięta obręcz jak ósemka, osobny łuk u góry, lewitujące kamienie, dwa białe słońca"
SIZE = (5.45, 1.94, 6.84)  # metres: x, y, z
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
    (1040, 115, -0.35, 0.2), (1150, 165, -0.35, 0.18), (1232, 232, -0.35, 0.16),
)]  # fmt: skip
SUNS = {"gora": spot(1025, 322, -0.1, 0.25)[:3], "dol": spot(873, 1035, -0.3, 0.25)[:3]}


def carved(
    forms, low, high, cuts=(), voxel=0.035, seed=0, melt=0.15, flat=False, face=None
):
    """Stone from melted forms, lit by the two suns. face: (y, half depth) of flat front and back sides."""
    clay = r.Clay(low, high, voxel)
    for form in forms:
        clay.add(form, melt)
    for form in cuts:
        clay.cut(form, 0.2)
    if face:
        for side in (-1, 1):
            middle = face[0] + side * (face[1] + 1)
            clay.cut(r.slab((0, middle, 3.5), (9, 2, 9), 0.0), 0.04)
    clay.carve(kamien.rough(2.5, 0.035, seed)).carve(kamien.rough(8, 0.016, seed + 50))
    if flat:
        clay.cut(r.slab((0, 0, -0.5), (9, 9, 1.0), 0.0))
    return kamien.warm(clay, clay.shape(), [(q, 1.0) for q in SUNS.values()], 1.7)


def part(root, name, shape, look, turn=0):
    """A floating stone; its origin is in its middle. turn: how much it leans to the viewer, in degrees."""
    middle = (shape.verts.min(0) + shape.verts.max(0)) / 2
    moved = f.Shape(shape.verts - middle, shape.faces, shape.s, shape.c)
    return k.add(name, f.turned(moved, turn, 0), look, root, loc=middle)


def figure():
    root = k.empty("petla")
    look = kamien.pumice(
        "petla_kamien", ["#454648", "#747574", "#A8A8A2"], "#FFD27A", 1.15, 9, 0.3
    )
    pale = kamien.pumice(
        "petla_jasny", ["#7A7468", "#ACA594", "#D8D2C0"], "#FFD27A", 1.0, 11, 0.22
    )
    loop = carved(
        [kamien.strap(LOOP, 2.7, 70)],
        (-3.2, -1.6, -0.3),
        (3.2, 1.6, 7.3),
        seed=1,
        flat=True,
        face=(0, 0.5),
    )
    k.add("petla_obrecz", loop, look, root)
    # lumps on the inner side of the arc catch the light
    lumps = [r.ball(spot(u, v, -0.35, 0)[:3], (q, 1.3 * q, q)) for u, v, q in ((800, 285, 0.27), (848, 212, 0.22), (945, 172, 0.16))]  # fmt: skip
    arc = carved(
        [kamien.strap(ARC, 2.4, 40), *lumps],
        (-1.3, -1.7, 4.6),
        (3.0, 1.0, 7.3),
        seed=2,
        face=(-0.35, 0.42),
    )
    part(root, "petla_luk", arc, look)
    x, y, w, _ = spot(507, 432, -0.2, 0)
    part(root, "petla_kamyk", carved([r.ball((x, y, w), (0.42, 0.34, 0.33))], (x - 0.7, y - 0.7, w - 0.6), (x + 0.7, y + 0.7, w + 0.6), voxel=0.025, seed=3), pale)  # fmt: skip
    x, y, w, _ = spot(680, 692, -0.15, 0)
    tooth = [
        r.slab((x, y, w), (1.45, 1.2, 1.1), 0.35),
        r.ball((x - 0.5, y - 0.1, w + 0.2), (0.4, 0.5, 0.45)),
        r.limb([(x - 0.24, y, w - 0.35, 0.54), (x - 0.14, y, w - 0.95, 0.44)]),
    ]
    dents = [
        r.ball((x + 0.02, y, w + 0.55), (0.3, 0.28, 0.24)),
        r.ball((x - 0.42, y + 0.2, w + 0.66), (0.3, 0.4, 0.13)),
        r.ball((x + 0.62, y - 0.5, w - 0.1), (0.2, 0.3, 0.4)),
    ]
    part(root, "petla_zab", carved(tooth, (x - 1.2, y - 1.1, w - 1.7), (x + 1.2, y + 1.1, w + 1.0), dents, seed=4, melt=0.3), pale, 26)  # fmt: skip
    x, y, w, _ = spot(905, 846, -0.5, 0)
    cone = [
        r.ball((x, y, w + 0.1), (0.9, 0.74, 0.34)),
        r.limb(
            [
                (x, y, w - 0.02, 0.7),
                (x - 0.06, y + 0.03, w - 0.3, 0.45),
                (x - 0.12, y + 0.05, w - 0.48, 0.3),
            ]
        ),
    ]
    dents = [
        r.slab((x, y, w + 0.76), (3, 3, 1.0), 0.0),
        r.ball((x - 0.05, y, w + 0.3), (0.5, 0.4, 0.2)),
    ]
    part(root, "petla_stozek", carved(cone, (x - 1.2, y - 1.1, w - 1.2), (x + 1.2, y + 1.1, w + 0.7), dents, seed=5, melt=0.3), pale, 25)  # fmt: skip
    core, shine = (
        z.light("petla_slonce", "#FFF6E0", 2.0),
        z.halo("petla_blask", "#FFE2A0", 1.3),
    )
    for side, place in SUNS.items():
        sun = k.empty(f"petla_slonce_{side}", root, place)
        k.add(f"petla_kula_{side}", f.ball(0.24), core, sun)
        k.add(f"petla_blask_{side}", f.ball(0.65), shine, sun)
    return root
