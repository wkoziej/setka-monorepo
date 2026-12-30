# ABOUTME: The film "Pobudka": a tin giant answers one dying window and wakes the whole flying fortress.
# ABOUTME: One timeline for all shots: his body, head and arms, the light of each window and of the lamps.
import olbrzym as o  # opens the way to the library
import bmesh
import bpy
import numpy as np
from mathutils import Euler, Vector
from mathutils.bvhtree import BVHTree

import blaszak
import ciag
import fabula
import forma as f
import kit as k
import scena as z
import swiat_grzbiet
import twierdza

T, track = ciag.tick, ciag.track
SIZE, PLACE = 36 / 7, (1, -18, 0)  # the giant, 36 m high, looks to +y
FRONT = 28  # the turn that brings his body from the pose of the model to the front
# the fortress: turned so that one flat wall looks at the giant, its front is near y = 38
TOWER_SIZE, TOWER_PLACE, TOWER_TURN = 4.5, (1, 56, 5), -42
NIGHT = 0.12


def keys(*points):
    """A track from (bar, beat, value)."""
    return track(*((T(bar, beat), value) for bar, beat, value in points))


# --- the tin giant ---
PITCH = keys(
    (1, 1, 3), (2, 4, 3), (3, 1, 0), (5, 4, 0), (6, 3, -3), (10, 4, -3), (11, 1, 5), (15, 4, 5), (16, 1, -9), (17, 1, -9), (17, 3, 3),
    (21, 3, 3), (21, 4, 12), (22, 1, 14), (22, 3, 23), (25, 4, 23), (26, 1, 17), (29, 4, 17), (30, 3, 12), (32, 4, 12), (33, 3, 0),
    (34, 1, 0), (34, 3, -8), (35, 1, -8), (35, 3, 3), (41, 1, 3), (41, 3, 5),
)  # fmt: skip
TURN = keys(
    (14, 4, 0), (16, 1, 0), (16, 3, -18), (17, 1, -18), (17, 3, 20), (27, 4, 20), (30, 3, 0),
)  # fmt: skip
# the head: (to his right, down, roll) in degrees
ROAD, WINDOW, HAND = (0, 18, 0), (0, -11, 0), (55, 36, 0)
NEXT, TOP, RIGHT = (5, -12, 0), (0, -36, 0), (18, -20, 0)
HEAD = keys(
    (1, 1, ROAD), (3, 3, ROAD), (4, 1, WINDOW), (4, 2, WINDOW), (4, 3, (0, -11, 9)), (5, 4, (0, -11, 9)), (6, 1.5, HAND), (6, 2, HAND), (6, 3, WINDOW),
    (10, 4, WINDOW), (11, 1.8, (0, 6, -7)), (13, 1, (0, -11, -7)), (14, 2, (0, -11, -7)), (14, 3, (5, -12, -7)), (15, 1, NEXT), (15, 3, NEXT), (16, 3, TOP),
    (17, 4, TOP), (18, 1.5, WINDOW), (18, 4, WINDOW), (20, 1, TOP), (21, 1.3, TOP), (21, 2.5, (30, 8, 0)), (22, 1, (30, 8, 0)), (22, 3, (30, 14, 18)),
    (25, 4, (30, 14, 18)), (26, 1.5, (18, -20, 8)), (26, 2.5, (18, -20, 8)), (26, 3.5, (48, 34, 8)), (27, 2.5, (48, 34, 8)), (27, 3.5, (18, -20, 8)), (29, 4, (18, -20, 8)), (30, 3, (0, -11, 8)),
    (32, 4, (0, -11, 8)), (33, 3, WINDOW), (33, 4, WINDOW), (34, 2, (0, -14, 0)), (35, 1, (0, -14, 0)), (35, 3.5, (0, 26, 0)), (38, 4, (0, 26, 0)), (39, 2, WINDOW),
    (41, 2, WINDOW), (41, 4, (0, 11, 0)),
)  # fmt: skip
# his right arm (the _l part of the model, on the side of the cameras): up to the front, away from the body
LIFT = keys(
    (6, 3, 0), (7, 1, 24), (7, 2, 4), (7, 3, 24), (7, 4, 4), (8, 4, 4), (9, 1, 45), (9, 3, 45), (10, 1, 5), (11, 1, 0), (11, 3, 38), (12, 1, 38), (12, 3, 65),
    (13, 1, 65), (14, 1, 40), (15, 1, 4), (16, 1, 4), (16, 3, -12), (17, 1, -12), (17, 2, 65), (17, 3, 135), (23, 1, 135), (23, 3, 130), (24, 1, 110), (26, 4, 110),
    (27, 1, 118), (27, 2, 118), (27, 3, 110), (28, 1, 110), (28, 3, 90), (29, 1, 65), (29, 3, 36), (30, 3, 12), (31, 1, 12), (31, 3, 0), (39, 1, 0), (39, 3, 8), (40, 1, 8), (40, 3, 0),
)  # fmt: skip
AWAY = keys(
    (11, 1, 0), (12, 3, 12), (14, 1, 8), (15, 1, 0), (16, 1, 0), (16, 3, 38), (17, 1, 38), (17, 3, 55), (23, 3, 55), (24, 1, 46), (27, 3, 46), (28, 3, 38), (29, 3, 18), (31, 3, 0),
)  # fmt: skip
PALM = keys(
    (6, 3, 0), (6, 4, 12), (11, 3, 12), (12, 3, 22), (16, 4, 22), (17, 3, 35), (26, 4, 35), (27, 1, 39), (27, 3, 35), (30, 3, 14), (31, 3, 0), (39, 1, 0), (39, 3, 6), (40, 3, 0),
)  # fmt: skip
# his left arm shields the can of the head: 0 hangs, 1 is in front of the face
SHIELD = keys(
    (21, 1, 0), (21, 3, 1), (22, 4, 1), (23, 1, 1.02), (23, 2, 0.95), (23, 3, 1), (25, 4, 1), (26, 1, 0.82), (32, 4, 0.82), (33, 1, 0.4), (33, 3, 0),
)  # fmt: skip
CORD = keys((17, 1, 0), (17, 3, -24), (18, 1, 12), (18, 3, -5), (19, 1, 0), (31, 1, 0), (31, 3, 8), (32, 2, 0))  # fmt: skip
LOW = keys((21, 4, 0), (22, 1, 0.65), (22, 3, 1.45), (23, 1, 1.45), (23, 2, 1.34), (23, 3, 1.45), (32, 4, 1.45), (33, 3, 0))  # fmt: skip

# the pose of the left arm in front of the face, from its rest direction to the direction of the head
SHIELD_TURN = np.degrees(Vector((1.1, -0.12, -2.15)).rotation_difference(Vector((-1.75, -1.2, 1.5))).to_euler("XYZ"))  # fmt: skip


def body(frame):
    return PITCH(frame), 0, FRONT + TURN(frame)


def head(frame):
    right, down, roll = HEAD(frame)
    return down, roll, -right


def right_arm(frame):
    up, away = LIFT(frame), AWAY(frame)
    a = np.radians(up)
    return -up, away * np.cos(a), -away * np.sin(a)


def left_arm(frame):
    return tuple(SHIELD(frame) * SHIELD_TURN)


def cord(frame):
    """The cord is in the hand of the _p arm: it keeps hanging down when the arm and the body turn."""
    rest = Euler((0, 0, np.radians(-28))).to_matrix()
    palm = Euler((0, 0, np.radians(28))).to_matrix()
    bent = Euler(np.radians((PITCH(frame), 0, -28 + FRONT + TURN(frame)))).to_matrix()
    arm = Euler(np.radians(left_arm(frame))).to_matrix()
    hand = Euler(np.radians((38 * SHIELD(frame), 0, 28))).to_matrix()
    swing = Euler((np.radians(CORD(frame)), 0, 0)).to_matrix()
    return tuple(np.degrees(((bent @ arm @ hand).inverted() @ rest @ palm @ swing).to_euler()))  # fmt: skip


# --- the light of the windows ---
# the first window: it blinks, it answers, and it wakes up again at the end
FIRST_LIGHT = keys(
    (1, 1, 0), (1, 1.4, 0.3), (1, 2, 0), (1, 2.7, 0), (1, 3, 0.16), (1, 3.5, 0.03), (1, 4, 0.02), (2, 2.4, 0.02), (2, 3, 0.2), (2, 4, 0.02), (3, 1, 0.02),
    (4, 4, 0.02), (5, 1, 0.24), (5, 2, 0), (5, 2.7, 0), (5, 3, 0.12), (5, 4, 0), (7, 4, 0.02), (8, 1.4, 0.02), (8, 2, 0.34), (8, 3, 0.3), (8, 4, 0.08),
    (8, 4.6, 0.08), (9, 3, 0.55), (10, 1, 0.5), (10, 3, 0.1), (12, 4, 0.1), (13, 1, 0.42), (13, 2.5, 0.42), (13, 3, 0.2), (13, 4, 0.2), (14, 1, 0.75),
    (18, 1, 1), (31, 1, 1), (31, 3, 0.35), (31, 4, 0.3), (32, 1, 0), (36, 2, 0), (36, 3, 0.02), (37, 2, 0.24), (39, 4, 0.24), (40, 1, 0.36), (40, 4, 0.34), (41, 1, 0.24),
)  # fmt: skip
# the window beside it answers his last small gesture
ANSWER = keys((40, 1, 0), (40, 3, 0.3), (41, 1, 0.12), (41, 3, 0.3))
# the part of the wall that the return of the arm has put out again
DARK = keys(
    (24, 1.5, 0), (24, 2.5, 0.18), (27, 1.5, 0.18), (27, 2.3, 0.09), (27, 2.7, 0.09), (27, 3.3, 0.18), (28, 4, 0.2), (29, 1.3, 0.5), (29, 3, 0.75), (30, 1, 0.9), (30, 4, 0.91), (31, 3, 1.05),
)  # fmt: skip
EDGE = keys((14, 1.5, 0), (14, 3, 1), (15, 1, 1), (15, 3, 0))  # the rim round the next window  # fmt: skip
EMBER = keys((18, 3, 0), (19, 1, 1), (29, 1, 1), (29, 3, 0.4), (31, 1, 0))
SCREEN = keys((19, 1, 0), (19, 3, 1), (23, 4, 1), (24, 2, 0), (27, 1, 0), (27, 2, 0.3), (27, 3, 0))  # fmt: skip


def ignite(at):
    """0 to 1 in four frames from the beat `at` of the film."""
    return track((at, 0), (at + 0.3, 1))


def wall():
    """The flat front of the fortress as a tree for rays."""
    bpy.context.view_layer.update()
    verts, faces = [], []
    for o_ in k.obj("twierdza").children_recursive:
        if o_.type != "MESH" or o_.name in ("twierdza_sople", "twierdza_antena"):
            continue
        base = len(verts)
        verts += [o_.matrix_world @ v.co for v in o_.data.vertices]
        faces += [[base + i for i in p.vertices] for p in o_.data.polygons]
    return BVHTree.FromPolygons(verts, faces)


def front(tree, x, h, wide, high):
    """y just before the plates in this rectangle."""
    hits = []
    for dx in (-0.45, 0, 0.45):
        for dz in (-0.45, 0, 0.45):
            place = tree.ray_cast(Vector((x + dx * wide, 0, h + dz * high)), Vector((0, 1, 0)))[0]  # fmt: skip
            if place is not None:
                hits.append(place.y)
    if not hits:
        raise ValueError(f"no wall behind the window at x {x:.1f}, z {h:.1f}")
    return min(hits) - 0.2


def places():
    """Centres of the windows in the metres of the model: seven on three rows of the cube, three on eight rows of the tower."""
    cube = [(0.9 * i, w) for w in (8.35, 9.4, 10.45) for i in range(-3, 4)]
    tower = [(x, 12.9 + 1.17 * j) for j in range(8) for x in (4.25, 5.2, 6.15)]
    s, (px, _, pz) = TOWER_SIZE, TOWER_PLACE
    return [(px + s * x, pz + s * w) for x, w in cube + tower]


def glow(name, color, last, level, most):
    """Dark glass that shines with most * level(frame of the shot)."""
    n = k.shader(name)
    skin = n("ShaderNodeBsdfPrincipled", {"Base Color": k.rgba("#1C2A3C"), "Roughness": 0.3, "Emission Color": k.rgba(color), "Specular IOR Level": 0.3})  # fmt: skip
    n("ShaderNodeOutputMaterial", {0: skin})
    path = f'nodes["{skin.node.name}"].inputs["Emission Strength"].default_value'
    k.move(n.material.node_tree, path, lambda i: most * level(i), None, last)
    return n.material


def windows(last, now):
    """Builds all windows. Returns the part of the wall that shines, as a function of the frame of the film."""
    tree, spots = wall(), places()
    high, wide = 2.0, 2.9
    first = min(spots, key=lambda q: (q[0] - 1) ** 2 + (q[1] - 43) ** 2)
    beside = min((q for q in spots if q[0] > first[0] + 1 and abs(q[1] - first[1]) < 1), key=lambda q: q[0])  # fmt: skip
    others = [q for q in spots if q != first]
    xs, hs = np.array([q[0] for q in spots]), np.array([q[1] for q in spots])
    # the upper right goes out first
    score = lambda q: (q[1] - hs.min()) / np.ptp(hs) + 0.45 * (q[0] - xs.min()) / np.ptp(xs)  # fmt: skip
    rank = {q: n / len(others) for n, q in enumerate(sorted(others, key=score, reverse=True))}  # fmt: skip
    frame_look = k.paint("pobudka_rama", ["#2C4058", "#4C6684", "#8098B4"], scale=0.5, rough=0.5, metal=0.3)  # fmt: skip
    levels = []

    def light_of(q):
        if q == first:
            return FIRST_LIGHT
        x, h = q
        row, half = h - hs.min(), 0.5 * (hs.max() - hs.min())
        if row < 1:  # the lowest row runs to both sides
            start = T(18, 1.5) + 2 * abs(x - first[0]) / np.ptp(xs)
        elif row < half:
            start = T(18, 3.5) + 1.8 * row / half
        else:
            start = T(19, 1.3) + 2.4 * (row - half) / half
        on = ignite(start)
        late = ANSWER if q == beside else lambda frame: 0
        return lambda frame: on(frame) * (1 - float(np.clip((DARK(frame) - rank[q]) * 25, 0, 1))) + late(frame)  # fmt: skip

    for n, q in enumerate(spots):
        x, h = q
        y = front(tree, x, h, wide, high)
        level = light_of(q)
        levels.append(level)
        color, most = ("#FFAE3C", 3.4) if q in (first, beside) else ("#FFE2A8", 1.25)
        look = glow(f"okno_{n}", color, last, now(level), most)
        k.add(f"pobudka_rama_{n}", f.box((wide + 0.5, 0.3, high + 0.5), (x, y + 0.2, h)), frame_look)  # fmt: skip
        k.add(f"pobudka_okno_{n}", f.box((wide, 0.2, high), (x, y - 0.02, h)), look)
        if q == beside:
            rim = glow("obwodka", "#FFD890", last, now(EDGE), 2.0)
            bars = [f.box((wide + 0.3, 0.1, 0.12), (x, y - 0.14, h + s * high / 2)) for s in (-1, 1)]  # fmt: skip
            bars += [f.box((0.12, 0.1, high), (x + s * wide / 2, y - 0.14, h)) for s in (-1, 1)]  # fmt: skip
            k.add("pobudka_obwodka", f.gather(bars), rim)
    return lambda frame: float(np.mean([level(frame) for level in levels]))


def inner_glow(material, level, last):
    """The ember and the screen of the model: their own strength times level(frame of the shot)."""
    tree = bpy.data.materials[material].node_tree
    skin = next(n for n in tree.nodes if n.type == "BSDF_PRINCIPLED")
    math = skin.inputs["Emission Strength"].links[0].from_node
    most = math.inputs[1].default_value
    path = f'nodes["{math.name}"].inputs[1].default_value'
    k.move(tree, path, lambda i: most * level(i), None, last)


def clear_trees():
    """The trees between the giant and the fortress would hide the wall: they leave the scene."""
    for name in ("swiat_grzbiet_pnie", "swiat_grzbiet_liscie"):
        mesh = k.obj(name).data
        cut = bmesh.new()
        cut.from_mesh(mesh)
        near = [v for v in cut.verts if 0 < v.co.y < 66]
        bmesh.ops.delete(cut, geom=near, context="VERTS")
        cut.to_mesh(mesh)
        cut.free()


def night():
    """The ridge at night: a dark blue sky, and the haze of its far things gets dark too."""
    swiat_grzbiet.mood(light=NIGHT)
    k.sky([(-0.5, "#070A14"), (0.02, "#1C2C4C"), (0.2, "#101C38"), (0.5, "#060A18")], fill="#34467A", fill_strength=0.75)  # fmt: skip
    for mat in bpy.data.materials:
        if mat.name.startswith("swiat_grzbiet"):
            for node in mat.node_tree.nodes:
                if node.type == "EMISSION":
                    node.inputs["Color"].default_value = k.rgba("#152038")


def lamp(name, loc, aim, color, size, last, power):
    """An area lamp with power(frame of the shot) watts."""
    light = k.lamp(name, loc, aim, power(1), color, size)
    k.move(light.data, "energy", power, None, last)


def stage(last, now, shot):
    swiat_grzbiet.figure()
    clear_trees()
    night()
    z.put(twierdza, TOWER_PLACE, TOWER_SIZE, TOWER_TURN)
    shine = windows(last, now)
    inner_glow("twierdza_zar", now(EMBER), last)
    inner_glow("twierdza_ekran", now(SCREEN), last)
    o.giant(blaszak, last, PLACE, 90, SIZE, down=now(LOW))
    z.move_part("blaszak_tulow", last, rot=now(body))
    z.move_part("blaszak_glowa", last, rot=now(head))
    z.move_part("blaszak_ramie_l", last, rot=now(right_arm))
    z.move_part("blaszak_dlon_l", last, rot=now(lambda i: (0, 0, PALM(i))))
    z.move_part("blaszak_ramie_p", last, rot=now(left_arm))
    z.move_part("blaszak_dlon_p", last, rot=now(lambda i: (38 * SHIELD(i), 0, 0)))
    z.move_part("blaszak_linka", last, rot=now(cord))
    # the night: a cold moon on the side of the cameras and a rim from behind the fortress
    k.lamp("moon", (60, -50, 60), (0, 12, 30), 70000, "#7C98D8", 14)
    k.lamp("rim", (-50, 20, 70), (1, -18, 24), 45000, "#5C80D0", 10)
    k.lamp("wall", (30, -10, 90), (1, 40, 50), 32000, "#5878B8", 16)
    k.lamp("side", (50, 16, 24), (1, -18, 24), 42000, "#8CA4E0", 12)
    # the light of the windows on the road and on the giant
    lamp("wave", (1, 30, 50), (1, -16, 12), "#FFE4B4", 26, last, now(lambda i: 1 + 110000 * shine(i)))  # fmt: skip
    lamp("near", (6, 14, 30), (1, -20, 30), "#FFD8A0", 8, last, now(lambda i: 1 + 900 * FIRST_LIGHT(i) + 9000 * shine(i)))  # fmt: skip
    return z.LOOK


FIRST_AT = (1, 37, 42.6)
HEAD_AT = (1, -18, 32)
CAMERAS = {
    "ostatnie_swiatlo": [(0, (8, 21, 43.6), FIRST_AT, 85)],
    "cala_sciana": [(0, (62, -78, 39), (1, 27, 41), 24), (7, (59, -74, 39), (1, 27, 41), 24)],
    "co_to_bylo": [(0, (19, -5, 34), (1, -18, 31), 52)],
    "dwa_blyski": [(0, (12, 8, 43.6), FIRST_AT, 50)],
    "sprobuje": [(0, (28, -3, 23), (6, -17, 28), 28), (1.5, (28, -3, 23), (7, -17, 25), 28), (3, (28, -3, 23), (6, -17, 28), 28)],
    "powtorzenie": [(0, (49, -12, 19), (2, 0, 24), 22), (7, (52, -14, 19), (2, 0, 24), 22)],
    "uslyszalo": [(0, (34, -38, 30), (2, 6, 27), 28), (7, (32, -35, 30), (2, 6, 27), 28)],
    "teraz_ja": [(0, (38, -6, 21), (5, -14, 25), 27), (7, (38, -6, 21), (6, -13, 27), 27)],
    "odpowiedz": [(0, (7, 16, 42.6), (2, 37, 42.6), 70), (4, (7, 16, 42.6), (2, 37, 42.6), 70), (7, (9, 16, 42.6), (4, 37, 42.6), 70)],
    "jeszcze_wiecej": [(0, (34, -7, 23), (4, -17, 27), 30), (7, (37, -6, 23), (4, -17, 27), 30)],
    "wielki_gest": [(0, (36, -43, 12), (2, -15, 20), 22), (2.5, (36, -43, 12), (2, -15, 27), 22)],
    "pobudka": [(0, (53, -60, 83), (1, 28, 44), 18), (11, (63, -70, 91), (1, 28, 44), 18)],
    "za_jasno": [(0, (22, -2, 33), (1, -18, 31), 50), (1, (22, -2, 33), (1, -18, 31), 50), (3, (22, -2, 32), (1, -17, 30), 50)],
    "pod_sciana": [(0, (34, 12, 36), (1, -13, 27), 25)],
    "ciemny_kawalek": [(0, (20, -37, 26), (8, 8, 36), 22), (1, (20, -37, 26), (8, 8, 36), 22), (5, (20, -37, 26), (10, 38, 62), 22)],
    "sprawdzam": [(0, (31, 3, 29), (5, -16, 29), 30)],
    "odwrotny_gest": [(0, (61, -5, 32), (1, 12, 36), 22), (11, (61, -17, 32), (1, 12, 36), 22)],
    "ostatni_rzad": [(0, (15, 7, 44.6), FIRST_AT, 50), (7, (13, 11, 44.6), FIRST_AT, 50)],
    "udalo_sie": [(0, (36, -45, 16), (1, -18, 22), 24), (11, (32, -41, 16), (1, -18, 22), 24)],
    "dobranoc": [(0, (6, 18, 42.6), FIRST_AT, 85)],
    "po_cichu": [(0, (40, -50, 30), (1, 16, 33), 28), (9, (40, -50, 30), (1, 16, 33), 28), (15, (50, -64, 34), (1, 20, 37), 26)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS))
