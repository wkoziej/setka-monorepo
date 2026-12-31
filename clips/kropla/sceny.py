# ABOUTME: The film "Kropla": a flying log waits for the large drop of the bowl, rams the bowl to cool its hot drill, and gets a small drop of its own.
# ABOUTME: One timeline for all shots: the way of the log, the heat of the drill, the swing and the fall of the drop, smoke and steam.
import olbrzym as o  # opens the way to the library
import bmesh
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

import ciag
import fabula
import forma as f
import kit as k
import misa
import ryjec
import scena as z
import swiat_grzbiet
import woda
import zielnik

T, track = ciag.tick, ciag.track


def at(bar, beat=1):
    """Frame of the film from the notation of the script."""
    return 1 + 15 * T(bar, beat)


# --- the bowl and its drop, in the world ---
BOWL, BOWL_SIZE, BOWL_TURN = (17.0, -34.0, -0.55), 3.5, -120.18
HANG = Vector(BOWL) + Matrix.Rotation(np.radians(BOWL_TURN), 3, "Z") @ Vector(misa.DROP) * BOWL_SIZE  # fmt: skip
LOW = HANG.z - 1.67 * BOWL_SIZE  # the lowest point of the large drop
SMALL = 0.16 * BOWL_SIZE

# --- the log ---
SIZE = 38 / 10.47
TURN = float(
    -np.degrees(np.arctan2(ryjec.WAY[1], ryjec.WAY[0]))
)  # the face looks to +x
LIFT_REST = float(-np.degrees(np.arcsin(ryjec.WAY[2])))
YAW_REST = -TURN
PIVOT = Vector((0.2, 0.5, -0.15))  # of the drill, in the frame of the face
TIP = 3.08  # end of the drill along its axis
WORK_TIP = Vector((HANG.x, HANG.y, 21.4))  # the end of the drill below the drop


def pose(root, body, face, side):
    """Matrix of the face in the world. body and face: degrees up, side: degrees to +y."""
    return (
        Matrix.Translation(root)
        @ Matrix.Rotation(np.radians(TURN), 4, "Z")
        @ Matrix.Scale(SIZE, 4)
        @ Matrix.Translation(Vector(ryjec.HEAD))
        @ Euler(np.radians((0, LIFT_REST - body, YAW_REST)), "XYZ").to_matrix().to_4x4()
        @ Euler(np.radians((0, -face, side)), "XYZ").to_matrix().to_4x4()
    )


R = WORK_TIP - pose((0, 0, 0), 0, 0, 0) @ (PIVOT + Vector((TIP, 0, 0)))


def near(x, y, up):
    return tuple(R + Vector((x, y, up)))


START, BACK = near(-14, -7, -1.5), near(-7, -3, 0)
RUN, HOT = near(-13, -5, -1.5), near(-3, -1, -0.8)
WAY = track(
    (T(1), START), (T(6, 3), START), (T(7, 3), near(-9.75, -4.1, -1)), (T(8, 3), near(-1.75, -0.6, -0.1)), (T(9, 2), tuple(R)), (T(11, 3), near(0, 0, 0.45)),
    (T(15), tuple(R)), (T(17, 4), tuple(R)), (T(18, 4), RUN), (T(19, 2), RUN), (T(19, 4), near(1.0, 0, 0.3)), (T(20, 3), tuple(R)), (T(27), near(-0.25, 0, 0)), (T(27, 3), tuple(R)), (T(30), tuple(R)),
    (T(30, 4), HOT), (T(33, 3), HOT), (T(34, 4), BACK),
)  # fmt: skip
BODY = track((T(1), 0), (T(2, 2), -3), (T(3), 0), (T(6), 2), (T(9, 2), 0), (T(17), 0), (T(17, 4), -3), (T(19, 3), 0), (T(30), 0), (T(30, 3), -6), (T(32, 3), -4), (T(34, 3), 0), (T(35, 3), 3), (T(38, 3), 2))  # fmt: skip
# face: up, to +y
FACE = track(
    (T(1), (0, 0)), (T(1, 4), (0, 0)), (T(2, 1), (-9, 14)), (T(2, 2), (-3, -14)), (T(2, 3), (-9, 13)), (T(2, 4), (-3, -12)), (T(3), (-12, 0)), (T(3, 2), (0, 0)), (T(3, 3), (9, 13)), (T(4, 4), (9, 13)), (T(5), (-6, 0)), (T(5, 3), (9, 13)),
    (T(6), (0, 13)), (T(9, 2), (0, 0)), (T(11, 3), (0, 0)), (T(12), (-3, 0)), (T(12, 3), (0, 0)), (T(16, 2), (0, 0)), (T(16, 4), (-4, 0)), (T(17, 4), (-8, -4)),
    (T(19), (7, 4)), (T(20), (0, 0)), (T(26), (2, 0)), (T(26, 3), (0, 0)), (T(30), (0, 0)), (T(30, 3), (-7, -4)), (T(32, 3), (-5, 0)), (T(34, 3), (0, 0)),
    (T(35, 3), (5, 0)), (T(38), (5, 0)), (T(38, 3), (3, 0)),
)  # fmt: skip
ROLL = ciag.steady(
    (T(1), 0), (T(1, 3), 540), (T(1, 4), 630), (T(20), 630), (T(20, 2), 720), (T(22), 720), (T(22, 3), 900), (T(24), 900), (T(25), 1260), (T(26, 3), 1800),
    (T(33), 1800), (T(33, 3), 1890), (T(35), 1890), (T(35, 3), 2250),
)  # fmt: skip


def face_of(frame):
    return pose(WAY(frame), BODY(frame), *FACE(frame))


def tip(frame):
    return face_of(frame) @ (PIVOT + Vector((TIP, 0, 0)))


def on_drill(frame, far, up=0.0):
    """Point on the drill, `far` metres from its end towards the goggles."""
    return face_of(frame) @ (PIVOT + Vector((TIP - far / SIZE, 0, up / SIZE)))


# --- the drop: degrees of its swing in the plane of x and height ---
SWING = track(
    (T(4), 0), (T(4, 3), 3), (T(4, 4), 0), (T(12, 4), 0), (T(13), 7), (T(13, 3), -5), (T(14), 3), (T(14, 3), 0), (T(19, 4), 0), (T(20, 1), -14), (T(20, 2.5), 28), (T(20, 4), -17), (T(21, 1.5), 12), (T(21, 3), -6), (T(21, 4), 0),
    (T(22), 0), (T(22, 3), 10), (T(23), -8), (T(23, 3), 5), (T(24), -6), (T(24, 3), 12), (T(25), -17), (T(25, 4), 22), (T(26, 3), -13), (T(27, 2), 8), (T(28), 0),
)  # fmt: skip
FREE, HIT = at(28, 2), at(28, 3)
GAP = LOW - (
    WORK_TIP.z + 0.7
)  # the air between the drop and the top of the end of the drill


def fall(frame):
    return GAP * min(max((frame - FREE) / (HIT - FREE), 0), 1) ** 2


# --- heat: how far it reaches from the end, in metres ---
REACH = track((T(1), 3), (T(14, 4), 3.2), (T(15, 3), 4.5), (T(17), 8.5), (T(20), 4.5), (T(26), 6.5), (T(28, 2), 7))  # fmt: skip
EMBER = track((T(1), 0.5), (T(9, 2), 0.5), (T(15), 0.7), (T(16, 2), 3), (T(17), 5), (T(20), 3), (T(26), 4))  # fmt: skip
GLOW = track((T(1), 1), (T(1, 2), 1.2), (T(28, 2), 1), (T(28, 3), 1), (T(28, 4), 0))  # fmt: skip
SMOKE = track((T(1), 0), (T(1, 2), 0.25), (T(6), 0.3), (T(15), 0.35), (T(16, 2), 1), (T(20), 0.6), (T(28, 2), 1), (T(28, 3), 0))  # fmt: skip
SWIRL = track((T(24, 2), 0), (T(24, 3), 1))

# --- steam: half size of the cloud in metres, how thick it is, the way of its middle from the drop ---
STEAM = track((T(28, 3), 0.8), (T(28, 4), 4.5), (T(29, 3), 9), (T(30, 3), 11), (T(33), 12), (T(37), 14))  # fmt: skip
THICK = track((T(28, 3), 0.7), (T(28, 4), 1), (T(29, 3), 0.45), (T(30, 3), 0.3), (T(32), 0.2), (T(33), 0.14), (T(35), 0.07), (T(37), 0))  # fmt: skip
DRIFT = track((T(28, 3), (-1, 0, 0.5)), (T(30, 3), (-5, -1, 0)), (T(32), (-9, -3, -1)), (T(33, 3), (-7, -2, 3)), (T(37), (-4, 0, 11)))  # fmt: skip


def water_look():
    """Pale water and the light of its crescent."""
    return (
        zielnik.bubble("water", "#8CC8E8", heart="#E4F8FF", strength=1.6, body=0.8),
        zielnik.light("glint", "#FFFFFF", 2.6),
    )


def crescent():
    """The bright half moon on the side of the drop that looks to the cameras, in the metres of the bowl."""
    path = []
    for a, h, r in zip((15, 32, 50, 66, 76), (-1.52, -1.54, -1.45, -1.3, -1.13), (0.006, 0.03, 0.042, 0.028, 0.005), strict=True):  # fmt: skip
        wide = float(np.interp(h, (-1.65, -1.52, -1.3, -1.05), (0.14, 0.3, 0.36, 0.28))) + 0.02  # fmt: skip
        path.append(
            (-wide * np.sin(np.radians(a)), -wide * np.cos(np.radians(a)), h, r)
        )
    return f.tube(path, 40, 8)


def clear_around_drop():
    """Removes the dark threads of the bowl that hang across the large drop and the way of the drill."""
    mesh = k.obj("misa_krople").data
    edit = bmesh.new()
    edit.from_mesh(mesh)
    x, y, _ = misa.DROP
    bmesh.ops.delete(edit, geom=[v for v in edit.verts if np.hypot(v.co.x - x, v.co.y - y) < 1.1], context="VERTS")  # fmt: skip
    edit.to_mesh(mesh)
    edit.free()


def bowl(last, now):
    z.put(misa, BOWL, BOWL_SIZE, BOWL_TURN)
    clear_around_drop()
    water, glint = water_look()
    drop, body = k.obj("misa_kropla"), k.obj("misa_kropla_woda")
    body.data.materials[0] = water
    body.visible_shadow = False
    light = k.add("drop_glint", f.turned(crescent(), -BOWL_TURN, 2), glint, drop)
    swing = Matrix.Rotation(np.radians(-BOWL_TURN), 3, "Z") @ Vector((0, 1, 0))
    k.act(drop, last, rot=now(lambda i: tuple(np.degrees(Matrix.Rotation(np.radians(SWING(i)), 3, swing).to_euler()))))  # fmt: skip
    rest = Vector(misa.DROP)
    k.act(drop, last, loc=now(lambda i: tuple(rest - Vector((0, 0, fall(i) / BOWL_SIZE)))))  # fmt: skip
    gone = at(28, 4) - now(lambda i: i)(1)
    for part in (body, light):
        if gone > 0:
            k.show(part, last, until=gone)
        else:
            part.hide_render = part.hide_viewport = True

    # the small copy that hangs below the end of the drill
    small = k.empty("small_drop", None, (0, 0, 0), size=SMALL)
    copy = body.copy()
    copy.name, copy.parent = "small_drop_water", small
    copy.animation_data_clear()
    bpy.context.scene.collection.objects.link(copy)
    shine = k.add("small_drop_glint", crescent(), glint, small)
    k.act(small, last, loc=now(lambda i: tuple(hang_small(i))), rot=now(lambda i: (0, WOBBLE(i), 0)))  # fmt: skip
    for part in (copy, shine):
        k.show(part, last, first=max(at(28, 4) - now(lambda i: i)(1) + 1, 1))


def hang_small(frame):
    """Top of the small drop: below the lower edge of the end of the drill."""
    return tip(frame) + Vector((0.1, 0, -0.68))


WOBBLE = track((T(39), 0), (T(39, 3), 3), (T(39, 4), 0), (T(40, 2), 0), (T(40, 3), -1.5), (T(40, 4), 0))  # fmt: skip


def small_miss(last, now):
    """A small drop falls from the edge of the bowl past the hot end of the drill."""
    first, frames = at(13, 2), 30
    copy = k.obj("misa_kropla_woda").copy()
    copy.name, copy.parent = "miss_water", k.empty("miss", None, (0, 0, 0), size=0.4 * BOWL_SIZE)  # fmt: skip
    copy.animation_data_clear()
    copy.hide_render = copy.hide_viewport = False
    bpy.context.scene.collection.objects.link(copy)
    top = HANG + Vector((-3.6, -2.6, 7))
    drop = lambda i: 26 * min(max((i - first) / frames, 0), 1) ** 2
    k.act(copy.parent, last, loc=now(lambda i: tuple(top - Vector((0, 0, drop(i))))), size=now(lambda i: 0.4 * BOWL_SIZE if at(12, 4) < i < first + frames else 1e-3))  # fmt: skip


def heat(name):
    """A copy of the metal that glows from the value `edge` along the drill to its end."""
    o_ = k.obj(name)
    mat = o_.data.materials[0].copy()
    mat.name = f"hot_{name}"
    o_.data.materials[0] = mat
    tree = mat.node_tree
    n = k.Nodes.__new__(k.Nodes)  # k.Nodes(tree) would clear the paint of the metal
    n.tree = tree
    x = n("ShaderNodeSeparateXYZ", {0: n("ShaderNodeTexCoord", out=3)}, out=0)
    edge, power = n("ShaderNodeValue", out=0), n("ShaderNodeValue", out=0)
    part = n("ShaderNodeMapRange", {0: x, 1: edge, 2: n.math("ADD", edge, 0.35)})
    skin = next(q for q in tree.nodes if q.type == "BSDF_PRINCIPLED")
    hot = n.math("MULTIPLY", n.math("POWER", part, 1.5), power)
    color = n.ramp(part, [(0.0, "#5A0800"), (0.55, "#C01C00"), (1.0, "#FF5C08")])
    tree.links.new(color, skin.inputs["Emission Color"])
    tree.links.new(hot, skin.inputs["Emission Strength"])
    return tree, edge.node.name, power.node.name


def log(last, now):
    z.put(ryjec, START, SIZE, TURN)
    root = k.obj("ryjec")
    k.act(root, last, loc=now(lambda i: WAY(i)))
    z.move_part("ryjec_tulow", last, rot=now(lambda i: (0, -BODY(i), 0)))
    z.move_part("ryjec_leb", last, rot=now(lambda i: (0, -FACE(i)[0], FACE(i)[1])))
    z.move_part("ryjec_wiertlo", last, rot=now(lambda i: (ROLL(i), 0, 0)))
    for name in ("ryjec_ryj", "ryjec_ryj_koniec"):
        tree, edge, power = heat(name)
        # the end disc has its own frame: its x starts at the end of the drill
        start = now(lambda i: TIP - REACH(i) / SIZE)
        k.move(tree, f'nodes["{edge}"].outputs[0].default_value', start, None, last)
        k.move(tree, f'nodes["{power}"].outputs[0].default_value', now(lambda i: 1.3 * GLOW(i)), None, last)  # fmt: skip
    spark = k.obj("ryjec_iskra")
    spark.parent = k.obj("ryjec_leb")
    k.act(spark, last, loc=now(lambda i: tuple(PIVOT + Vector((TIP - EMBER(i) / SIZE, 0, 0.42)))), size=now(lambda i: (0.45 + 0.04 * np.sin(i / 2)) * GLOW(i) + 1e-3))  # fmt: skip

    lamp = bpy.data.lights.new("ember", "POINT")
    lamp.color, lamp.shadow_soft_size = (1, 0.32, 0.06), 0.4
    thing = bpy.data.objects.new("ember", lamp)
    bpy.context.scene.collection.objects.link(thing)
    k.act(thing, last, loc=now(lambda i: tuple(on_drill(i, 0.6, 1.5))))
    k.move(lamp, "energy", now(lambda i: GLOW(i) * (150 + 160 * REACH(i))), None, last)


def smoke(last, now):
    """Soft dark puffs that leave the hot metal one after another, rise, grow and fade."""
    rng = np.random.default_rng(8)
    n, life = 70, 48  # puffs, and the frames that one of them lives
    start = now(lambda i: i)(1)
    if start >= HIT:
        return
    phase, along, lean = rng.permutation(n) / n, rng.random(n), rng.uniform(-1, 1, (n, 2))  # fmt: skip
    cloud = k.haze("smoke", "#3A3438")
    ball = f.ball(1.0, steps=12, sides=12)

    def age(i, j):
        return (i / life + phase[j]) % 1

    def place(i, j):
        t = age(i, j)
        born = np.array(on_drill(i, along[j] * REACH(i) * 0.8, 0.7))
        turn = 5 * t + 6.28 * phase[j]
        wide = t * (0.5 + 1.2 * SWIRL(i))
        side = (1.0 * lean[j, 0] * t - 1.6 * t**2 + wide * np.cos(turn), lean[j, 1] * t + wide * np.sin(turn))  # fmt: skip
        return tuple(born + (*side, t * (4 + 4 * SMOKE(i))))

    def fade(i, j):
        t = age(i, j)
        return (1, 1, 1, 0.75 * min(1.6 * SMOKE(i), 1) * np.sin(np.pi * t**0.7) * (i < HIT))  # fmt: skip

    for j in range(n):
        puff = k.add(f"smoke_{j}", ball, cloud)
        puff.visible_shadow = False
        k.act(puff, last, loc=now(lambda i, j=j: place(i, j)), size=now(lambda i, j=j: 0.35 + 1.5 * age(i, j)))  # fmt: skip
        k.move(puff, "color", now(lambda i, j=j: tuple(map(float, fade(i, j)))), None, last)  # fmt: skip


def steam(last, now):
    """A soft cloud of many small puffs, thin at its edge; it rises and gets thin."""
    rng = np.random.default_rng(21)
    n = 420
    way = rng.normal(0, 1, (n, 3))
    way /= np.linalg.norm(way, axis=1, keepdims=True)
    out, size, phase = rng.random(n) ** 0.45, rng.uniform(0.45, 1.5, n), rng.uniform(0, 6.28, n)  # fmt: skip
    cloud = k.haze("steam", "#F4F8FC")
    ball = f.ball(1.0, steps=12, sides=12)
    start = now(lambda i: i)(1)
    if start + last - 1 < HIT:
        return
    for j in range(n):
        puff = k.add(f"steam_{j}", ball, cloud)
        puff.visible_shadow = False

        def place(i, j=j):
            r = STEAM(i)
            curl = 0.07 * r * np.array((np.sin(i / 9 + phase[j]), np.cos(i / 11 + phase[j]), np.sin(i / 13 + 2 * phase[j])))  # fmt: skip
            return tuple(np.array(WORK_TIP) + DRIFT(i) + way[j] * (1, 0.8, 0.8) * out[j] * r + curl)  # fmt: skip

        alpha = lambda i, j=j: (1, 1, 1, float(THICK(i) * min(1.4 * (1 - out[j] ** 2) + 0.15, 1)) if i >= HIT else 0.0)  # fmt: skip
        k.act(puff, last, loc=now(place), size=now(lambda i, j=j: size[j] * (0.35 + 0.13 * STEAM(i))))  # fmt: skip
        k.move(puff, "color", now(alpha), None, last)
        k.show(puff, last, first=max(HIT - start + 1, 1))


def splash(first):
    big = woda.Splash(700, HIT, (WORK_TIP.x, WORK_TIP.y), (1.0, 0.9), (-0.6, -0.3), 9)
    big.start[:, 2] += WORK_TIP.z + 0.5
    big.size *= 0.45  # drops, not shards
    woda.show_splash(big, first, zielnik.light("splash", "#C8ECFA", 0.95))


def stage(last, now, shot):
    first = now(lambda i: i)(1)
    swiat_grzbiet.figure()
    swiat_grzbiet.mood()
    bowl(last, now)
    small_miss(last, now)
    log(last, now)
    smoke(last, now)
    steam(last, now)
    splash(first)
    k.lamp("face", (-22, -80, 34), (-12, -34, 18), 22000, "#FFE4C8", 12)
    k.lamp("drop", (-30, -56, 40), tuple(HANG), 9000, "#C8E8FF", 8)
    return z.LOOK


def shake(frame):
    """The blow against the bowl."""
    t = frame - at(19, 4)
    return np.array((0, 0, 0.7 * np.exp(-t / 7) * np.sin(1.8 * t))) if t >= 0 else np.zeros(3)  # fmt: skip


def p(x, y, up):
    return (x, y, up)


D = tuple(HANG)  # where the large drop hangs
PORTRAIT = Vector((-4.2, -38.0, -1.5))  # from the middle of a drop to the camera
MIDDLE = Vector((0, 0, -0.95 * BOWL_SIZE))  # from the top of a drop to its middle
END = hang_small(at(39))
# the last picture: from in front of the end of the drill back to the goggles that look at the drop
AHEAD = face_of(at(39)).to_3x3().normalized()
GOGGLES = face_of(at(39)) @ Vector((0.4, -0.4, 0.7))
NOSE = END + Vector((0, 0, -0.5))
EYE = (
    NOSE
    + (
        AHEAD @ Vector((np.cos(np.radians(27)), -np.sin(np.radians(27)), -0.08))
    ).normalized()
    * 6.5
)
LOOK_AT = (
    EYE
    + (
        (NOSE - EYE).normalized() * 0.65 + (GOGGLES - EYE).normalized() * 0.35
    ).normalized()
    * 6.5
)


def portrait(top, size):
    """Camera that shows a drop of the scale `size` of the large one."""
    aim = top + MIDDLE * size
    return tuple(aim + PORTRAIT * size), tuple(aim), 90


LAST = (
    tuple(END + Vector((3.4, -5.6, -0.9))),
    tuple(END + Vector((-0.15, 0, -0.35))),
    75,
)  # the small drop from its free side
CAMERAS = {
    "rozgrzany_metal": [(0, p(-16, -68, 18), p(-18.3, -41, 19.4), 85)],
    "bol_nosa": [(0, p(-13, -84, 13), p(-27, -41, 17), 40), (7, p(-15, -79, 13.5), p(-27, -41, 17.5), 40)],
    "wielka_kropla": [(0, *portrait(HANG, 1))],
    "mam_pomysl": [(0, p(-7, -86, 21), p(-19, -39, 19), 45), (7, p(-6, -89, 21.5), p(-19, -39, 19.5), 45)],
    "pod_misa": [(0, p(-32, -104, 11), p(-6, -34, 22), 24), (11, p(-25, -99, 12), p(-6, -34, 22), 24)],
    "jeszcze_nie": [(0, p(1, -74, 23), p(-4, -34, 23.5), 75)],
    "cierpliwosc": [(0, p(-27, -76, 8), p(-11, -35, 19), 35), (7, p(-23, -76, 8), p(-9, -35, 22), 35)],
    "falszywy_alarm": [(0, p(-11, -78, 20), p(-5, -35, 23.5), 62)],
    "ucieka_cieplo": [(0, p(5, -81, 14), p(-10, -35, 19), 50), (7, p(3, -77, 15), p(-10, -35, 19), 50)],
    "przy_goglach": [(0, p(-2, -68, 18), p(-11.5, -35, 18.5), 85)],
    "odwaga": [(0, p(-20, -98, 13), p(-13, -34, 21), 30), (7, p(-22, -98, 13), p(-13, -34, 21), 30)],
    "trzyma_sie": [(0, p(-9, -78, 17), p(-3, -34, 25), 62)],
    "pierwszy_obrot": [(0, p(3, -84, 21), p(-7, -34, 22), 60), (11, p(2, -80, 21), p(-7, -34, 22), 60)],
    "ani_drgnij": [(0, p(-34, -78, 11), p(-10, -34, 21), 45)],
    "ostatnia_proba": [(0, p(-9, -76, 26), p(-4, -34, 23.5), 75), (7, p(-9, -76, 25), p(-4, -34, 23.5), 75)],
    "punkt_bez_powrotu": [(0, p(3, -82, 7), p(-11, -35, 20), 40), (7, p(0, -77, 9), p(-11, -35, 20), 40)],
    "zerwanie": [(0, p(-5, -76, 22), p(-3.5, -34, 24), 75)],
    "wybuch_pary": [(0, p(-24, -86, 7), p(-7, -34, 21), 24), (2, p(-24, -86, 7), p(-7, -34, 21), 24), (7, p(-28, -94, 7), p(-7, -34, 22), 24)],
    "czy_przezyl": [(0, p(-2, -86, 19), p(-15, -37, 17), 55), (7, p(-3, -81, 19), p(-15, -37, 17), 55)],
    "zimny_nos": [(0, p(-36, -88, 9), p(-18, -38, 18), 38), (11, p(-25, -88, 12), p(-18, -38, 18), 38)],
    "cos_zostalo": [(0, tuple(END + Vector((-1.2, -19, 1.0))), tuple(END), 85), (7, tuple(END + Vector((-0.8, -13, 0.7))), tuple(END), 85)],
    "moja_kropla": [(0, *LAST), (7, *LAST), (15, tuple(END + Vector((-4, -40, 0.5))), tuple(END + Vector((-6, 0, 0))), 62)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, shake, fabula.JUMPS))
