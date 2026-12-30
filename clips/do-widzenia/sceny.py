# ABOUTME: The film "Do widzenia": the hero waves to the eye of the gate and it blinks; he loses the eye of the skull in a niche of rock,
# ABOUTME: and backs out to wave to it too. One timeline: tracks of the hero, of his head and arm, of the pupils and lids.
import olbrzym as o  # opens the way to the library
import bmesh
import bpy
import numpy as np
from mathutils import Vector

import brama
import ciag
import czaszka
import fabula
import forma as f
import kamienie
import kit as k
import scena as z
import swiat_sciezka

T, track, steady = ciag.tick, ciag.track, ciag.steady
# the skull is 140 m high; it is turned by 30 degrees and leans 15, so its face looks down at the path
SKULL, SKULL_SIZE, SKULL_TURN, SKULL_LEAN = (-80, 122, 8), 140 / 13, 30, 15
# the passage of the gate lies along the path
GATE, GATE_SIZE, GATE_TURN = (6.6, -21, 0), 6.5, 16
NICHE = (74.0, 79.0, 101.0)  # y: the dark begins, is full, ends

# --- the hero: y along the path ---
WAY = steady(
    (T(1), -66), (T(3), -43), (T(4, 3), -27), (T(5, 4), -12), (T(7), 3), (T(8), 10), (T(9), 26), (T(10), 39), (T(11), 54), (T(11, 3), 59),
    (T(13, 3), 68), (T(14), 72), (T(15, 2), 83), (T(15, 4), 87), (T(26, 4), 87), (T(27, 3), 76), (T(28, 3), 65), (T(29), 60), (T(29, 2), 59),
    (T(38), 59), (T(38, 3), 60), (T(39), 64), (T(40, 2), 74), (T(41, 2), 87),
)  # fmt: skip
# head of the hero: to the left and up, in degrees
HEAD = track(
    (T(6), (0, 0)), (T(6, 3), (-148, 36)), (T(7), (-148, 40)), (T(7, 4.6), (-148, 40)),
    (T(8), (-120, 30)), (T(8, 2), (0, 4)), (T(9), (10, 8)), (T(9, 2), (35, 18)), (T(10), (75, 40)), (T(10, 3), (78, 32)), (T(11, 3), (90, 40)),
    (T(12, 3), (94, 40)), (T(13, 3), (108, 40)), (T(14), (45, 14)), (T(15, 4), (0, 0)), (T(24, 3), (0, 0)), (T(25), (-60, 34)), (T(25, 4), (-60, 34)), (T(26, 2), (-148, -6)), (T(28), (-148, -6)),
    (T(28, 3), (-120, 12)), (T(29, 3), (95, 40)), (T(30), (100, 37)), (T(37, 2), (100, 40)), (T(37, 4), (0, 0)),
)  # fmt: skip
# the right arm goes up with a red kerchief: for the gate, in vain for the skull, alone in the dark, and for the skull again
RAISE = track(
    (T(6, 1.5), 0), (T(6, 3), 1), (T(7, 3), 1), (T(7, 4.8), 0), (T(11), 0), (T(11, 3), 1), (T(13, 3), 1), (T(14, 2), 0),
    (T(24, 2), 0), (T(24, 4), 0.72), (T(26, 1), 0.72), (T(26, 4), 0), (T(33, 1), 0), (T(33, 3), 1), (T(35, 3), 1), (T(36, 2), 0),
)  # fmt: skip
WAVE = track(  # how strong the arm waves
    (T(6, 2.5), 0), (T(6, 3.5), 1), (T(7, 2), 1), (T(7, 3), 0), (T(11, 2.5), 0), (T(11, 4), 1), (T(12, 4), 1), (T(13, 1), 0),
    (T(33, 2.5), 0), (T(33, 3.5), 1), (T(35), 1), (T(35, 1.5), 0),
)  # fmt: skip
ASIDE = track(
    (T(23), 0), (T(23, 2), 90), (T(27), 90), (T(28), 0)
)  # in the dark the cloth hangs beside him
# lids: 0 open, 1 closed
GATE_LID = track((T(7, 1.5), 0), (T(7, 2.2), 1), (T(7, 2.8), 1), (T(7, 3.6), 0))
SKULL_LID = track(
    (T(35), 0), (T(35, 1), 1), (T(35, 2), 1), (T(35, 3), 0), (T(36, 1.5), 0), (T(36, 2.5), 1), (T(36, 3.2), 1), (T(36, 4.4), 0),
    (T(41, 1), 0), (T(42, 1), 1),
)  # fmt: skip
# the pupils of the skull: to the right of its face and down, in degrees; -12 is the gate, +28 is the niche
GAZE = track(
    (T(8), (-12, 6)), (T(8, 3), (8, 8)), (T(9, 2), (15, 9)), (T(10, 3), (20, 9)), (T(11, 3), (24, 9)), (T(13, 3), (27, 9)), (T(15), (28, 9)),
    (T(16), (28, 9)), (T(16, 2), (28, 9)), (T(18), (28, 9)), (T(18, 2), (23, 11)), (T(18, 4), (23, 11)), (T(19, 3), (28, 9)), (T(22), (28, 9)),
    (T(22, 3), (18, 8)), (T(23, 3), (-12, 7)), (T(31), (-12, 7)), (T(32, 2), (25, 8)), (T(32, 3), (23, 9)), (T(33), (24, 8)), (T(38), (24, 8)), (T(41), (28, 9)),
)  # fmt: skip


def road(y):
    return float(swiat_sciezka.road(y)[0]), float(swiat_sciezka.road(y)[1])


def place(frame):
    y = WAY(frame)
    x, base = road(y)
    return x, y, base + 0.15


def heading(frame):
    y = WAY(frame)
    return float(np.degrees(np.arctan2(8, road(y + 4)[0] - road(y - 4)[0])))


def rock(name, size, place, paint, seed, turn=0.0):
    """A stone with half sizes `size` round `place`."""
    o = k.add(name, kamienie.stone(np.array(size, float), seed), paint, None, rot=(0, 0, turn))  # fmt: skip
    o.location = place
    return o


def clear_trees():
    """No tree stands in the gate, in the skull or between a camera and an actor."""
    boxes = (((-125, 30), (20, 175)), ((-36, 50), (-45, 2)), ((-48, -12), (-25, 42)))

    def taken(p):
        inside = any(a < p.x < b and c < p.y < d for (a, b), (c, d) in boxes)
        return inside or (-110 < p.y < 110 and p.x > road(p.y)[0] + 8)

    for name in ("swiat_sciezka_pnie", "swiat_sciezka_galezie"):
        ob = k.obj(name)
        mesh = bmesh.new()
        mesh.from_mesh(ob.data)
        seen, doomed = set(), []
        for start in mesh.verts:
            if start in seen:
                continue
            island, todo = [start], [start]
            seen.add(start)
            while todo:
                for edge in todo.pop().link_edges:
                    for v in edge.verts:
                        if v not in seen:
                            seen.add(v)
                            island.append(v)
                            todo.append(v)
            if any(taken(ob.matrix_world @ v.co) for v in island):
                doomed += island
        bmesh.ops.delete(mesh, geom=doomed, context="VERTS")
        mesh.to_mesh(ob.data)
        mesh.free()


def rocks():
    """The niche beside the jaw, the spur that hides the eye and the feet of the gate."""
    stone = k.paint("film_rock", ["#2A1A16", "#5A3A2C", "#94705A"], scale=0.25, wrinkles=1.0, rough=0.95)  # fmt: skip
    for i, (y, high) in enumerate(((84, 13), (91, 15), (98, 14))):
        rock(f"film_wall_{i}", (4.5, 5.5, high), (road(y)[0] + 13, y, road(y)[1] + 8), stone, 11 + i)  # fmt: skip
    for i, (y, high) in enumerate(((85, 14), (93, 16), (99, 14))):
        rock(f"film_side_{i}", (4.5, 6, high), (road(y)[0] - 13, y, road(y)[1] + 6), stone, 71 + i)  # fmt: skip
    for i, (y, x) in enumerate(((84, 2), (92, -1), (99, -3))):
        rock(f"film_roof_{i}", (14, 6.5, 5), (road(y)[0] + x, y, road(y)[1] + 16), stone, 21 + i)  # fmt: skip
    rock("film_back", (14, 4, 14), (road(105)[0], 106, road(105)[1] + 6), stone, 31)
    rock("film_spur", (5, 4, 21), (-5, 56, 17), stone, 41, 20)
    for i, (x, y, size) in enumerate(((34, -13, (11, 13, 20)), (-19, -28, (11, 12, 14)))):  # fmt: skip
        rock(f"film_foot_{i}", size, (x, y, -size[2] + 1), stone, 61 + i)


def land():
    """Moss far below the ridge, so the world goes on to the edges of a wide picture and fades in the mist."""
    k.air("#A898B0", 50, 190, 0.92)
    moss = k.paint("film_land", ["#2A120A", "#6A3014", "#A85A24"], scale=0.04, wrinkles=1.0, rough=0.95)  # fmt: skip
    k.add("film_land", f.box((450, 450, 0.5), (0, 80, -9)), moss)
    k.air()


def darkness(hero):
    """Everything in the niche goes black: the line of the shadow runs over the hero from his head to his tail.

    A thin cold rim stays on the hero and his eyes stay half lit, so his shape can be read in the dark.
    """
    parts = [o for o in hero.children_recursive if o.type == "MESH"]
    skin = {slot.material for o in parts for slot in o.material_slots}
    eyes = {slot.material for o in parts if o.name.startswith(("eye", "r_eye")) for slot in o.material_slots}  # fmt: skip
    for mat in bpy.data.materials:
        tree = mat.node_tree
        out = next((n for n in tree.nodes if n.type == "OUTPUT_MATERIAL"), None) if tree else None  # fmt: skip
        if not out or not out.inputs["Surface"].is_linked:
            continue
        add = tree.nodes.new

        def math(op, a, b):
            node = add("ShaderNodeMath")
            node.operation = op
            for socket, value in zip(node.inputs, (a, b)):
                if isinstance(value, (int, float)):
                    socket.default_value = value
                else:
                    tree.links.new(value, socket)
            return node.outputs[0]

        def ramp(value, a, b):
            node = add("ShaderNodeMapRange")
            node.clamp = True
            tree.links.new(value, node.inputs["Value"])
            node.inputs["From Min"].default_value, node.inputs["From Max"].default_value = a, b  # fmt: skip
            return node.outputs["Result"]

        where = add("ShaderNodeSeparateXYZ")
        tree.links.new(
            add("ShaderNodeNewGeometry").outputs["Position"], where.inputs[0]
        )
        x, y, h = where.outputs
        fac = ramp(y, NICHE[0], NICHE[1])
        for value, a, b in ((y, NICHE[2] + 2, NICHE[2]), (x, -10, -6), (x, 16, 13), (h, 27, 23)):  # fmt: skip
            fac = math("MULTIPLY", fac, ramp(value, a, b))
        black = add("ShaderNodeEmission")
        black.inputs["Color"].default_value = (0.004, 0.002, 0.003, 1)
        if mat in skin:
            facing = add("ShaderNodeLayerWeight")
            facing.inputs["Blend"].default_value = 0.5
            black.inputs["Color"].default_value = (0.3, 0.34, 0.5, 1)
            rim = math("POWER", facing.outputs["Facing"], 3.0)
            tree.links.new(math("ADD", math("MULTIPLY", rim, 0.09), 0.02), black.inputs["Strength"])  # fmt: skip
        mix = add("ShaderNodeMixShader")
        tree.links.new(
            math("MULTIPLY", fac, 0.6 if mat in eyes else 0.985), mix.inputs[0]
        )
        tree.links.new(out.inputs["Surface"].links[0].from_socket, mix.inputs[1])
        tree.links.new(black.outputs[0], mix.inputs[2])
        tree.links.new(mix.outputs[0], out.inputs["Surface"])


def sheet(points):
    """A thin surface through rows of points."""
    n, m = points.shape[:2]
    i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel()
    faces = np.stack([i, i + 1, i + m + 1, i + m], -1).tolist()
    return f.Shape(points.reshape(-1, 3), faces, np.zeros(n * m), np.zeros(n * m))


def lid(name, parent, size, paint, last, close, high=0.0):
    """A lid in front of an eye with half sizes `size`. It comes down from the upper edge: close(frame) from 0 to 1."""
    a, b = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 25))  # across, up
    wide = np.sqrt(np.clip(1 - b**2, 0, 1))
    points = np.stack([size[0] * a * wide, -size[1] * wide * np.sqrt(1 - a**2), size[2] * (b - 1)], -1)  # fmt: skip
    o = k.add(name, sheet(points), paint, parent, (0, 0, size[2] + high))
    k.move(
        o,
        "scale",
        lambda i: (1, 0.3 + 0.7 * close(i), 0.04 + 0.96 * close(i)),
        None,
        last,
    )


def twin(part, parent):
    """A copy of a part with its children."""
    copy = part.copy()
    bpy.context.collection.objects.link(copy)
    copy.parent = parent
    for child in part.children:
        twin(child, copy).matrix_parent_inverse = child.matrix_parent_inverse.copy()
    return copy


def gate(last, now):
    """The gate with a second eye on its back; both eyes follow the hero."""
    root = z.put(brama, GATE, GATE_SIZE, GATE_TURN)
    front = k.obj("brama_oko")
    back = twin(front, root)
    back.location, back.rotation_euler = (-0.2, 2.75, 2.4), (0, 0, np.pi)
    back.scale = (0.72,) * 3
    front.location.y -= 0.25
    bpy.context.view_layer.update()
    pale = k.paint("film_iris", ["#8A7444", "#CDB47C", "#EEDDAE"], scale=3, wrinkles=0.5, rough=0.5)  # fmt: skip
    black = k.paint("film_pupil", ["#050404", "#0A0807", "#100C0A"], rough=0.3)
    wake = now(steady((T(3), 0), (T(3, 3), 1)))
    skin = k.paint("film_gate_lid", ["#4A2A10", "#9A6A2C", "#D8A850"], scale=2, wrinkles=1.0, rough=0.6)  # fmt: skip
    for n, (eye, turned) in enumerate(((front, 0.0), (back, 180.0))):
        lid(f"film_gate_lid_{n}", eye, (0.66, 0.62, 0.66), skin, last, now(GATE_LID))
        iris = k.empty(f"film_gate_iris_{n}", eye)
        k.add(f"film_gate_white_{n}", f.ball((0.34, 0.12, 0.34), (0, -0.2, 0)), pale, iris)  # fmt: skip
        k.add(f"film_gate_black_{n}", f.ball((0.19, 0.08, 0.19), (0, -0.3, 0)), black, iris)  # fmt: skip
        here = eye.matrix_world.translation.copy()
        inverse = root.matrix_world.to_3x3().inverted()

        def look(i, here=here, inverse=inverse, turned=turned):
            x, y, h = now(place)(i)
            d = inverse @ (Vector((x, y, h + 6)) - here)
            if turned:
                d = Vector((-d.x, -d.y, d.z))
            yaw = np.degrees(np.arctan2(d.x, max(-d.y, 0.01)))
            down = np.degrees(np.arctan2(-d.z, np.hypot(d.x, d.y)))
            return float(np.clip(yaw, -38, 38)), float(np.clip(down, -30, 34))

        def rot(i, look=look, turned=turned, wake=wake):
            yaw, down = look(i)
            return (down * wake(i), 0, turned + yaw * wake(i))

        def shift(i, look=look, wake=wake):
            yaw, down = look(i)
            return (0.22 * yaw / 38 * wake(i), 0, -0.2 * down / 34 * wake(i))

        k.act(eye, last, rot=rot)
        k.act(iris, last, loc=shift)


def kerchief(last, now):
    """The right arm turns in its shoulder and waves a red kerchief. The cloth is out only while the arm is up."""
    bpy.context.view_layer.update()
    machine = k.obj("machine")
    swing = k.empty("film_swing", machine, SHOULDER)
    lift = k.empty("film_lift", swing)
    for name in ("arm_0", "finger", "finger.001", "finger.002", "finger.003"):
        part = k.obj(name)
        part.parent = lift
        part.location = Vector(part.location) - Vector(SHOULDER)
    wag = now(lambda i: WAVE(i) * np.sin(2 * np.pi * (i - 1) / 15))
    k.act(lift, last, rot=now(lambda i: (0, -118 * RAISE(i), 0)))
    k.act(swing, last, rot=lambda i: (0, 26 * wag(i), 0))
    k.move(lift, "scale", now(lambda i: (1 + 0.45 * RAISE(i),) * 3), None, last)
    hand = k.empty("film_hand", lift, tuple(np.subtract((1.4, -0.45, 4.05), SHOULDER)))
    k.act(hand, last, rot=now(lambda i: (0, 118 * RAISE(i), ASIDE(i))))
    u, v = np.meshgrid(np.linspace(0, 1, 30), np.linspace(-1, 1, 16))
    points = np.stack([-2.6 * u, 0.28 * u * np.sin(7 * u + v), 1.0 * v * np.sqrt(u + 0.02) - 0.5 * u], -1)  # fmt: skip
    red = k.paint("film_kerchief", ["#A01810", "#E02A1C", "#FF5A40"], scale=0.8, rough=0.8)  # fmt: skip
    cloth = k.add("film_cloth", sheet(points), red, hand)
    k.act(cloth, last, rot=now(lambda i: (0, 34 * WAVE(i) * np.sin(2 * np.pi * (i - 5) / 15), 12 * np.sin(i / 5))))  # fmt: skip
    k.move(
        cloth,
        "scale",
        now(
            lambda i: (
                float(np.clip(1.5 * RAISE(i), 0.001, 1)) * (1 + 0.7 * ASIDE(i) / 90),
            )
            * 3
        ),
        None,
        last,
    )


SHOULDER = (-0.35, -1.0, 4.95)  # in the machine of the hero


def stage(last, now, shot):
    swiat_sciezka.figure()
    swiat_sciezka.mood()
    # blue glass would look like a clue of the story
    glass = k.obj("swiat_sciezka_szkielka")
    glass.hide_render = glass.hide_viewport = True
    bpy.context.view_layer.update()
    clear_trees()
    gate(last, now)
    skull = z.put(czaszka, SKULL, SKULL_SIZE, SKULL_TURN)
    skull.rotation_euler.x = np.radians(SKULL_LEAN)
    skin = k.paint("film_skull_lid", ["#3A3028", "#7A6A56", "#B8A488"], scale=1.5, wrinkles=1.0, rough=0.95)  # fmt: skip
    for side in "lp":
        # out of the deep frame, so the eye shows from the path
        k.obj(f"czaszka_oko_{side}").location.y -= 0.65
        k.obj(f"czaszka_zrenica_{side}").scale = (1.2, 1, 1.2)
        z.move_part(f"czaszka_zrenica_{side}", last, rot=now(lambda i: (GAZE(i)[1], 0, GAZE(i)[0])))  # fmt: skip
        lid(f"film_skull_lid_{side}", k.obj(f"czaszka_oko_{side}"), (0.96, 0.78, 0.5), skin, last, now(SKULL_LID))  # fmt: skip
    rocks()
    hero = z.driver(last, now(lambda i: place(i)[:2]), now(heading))
    hero.animation_data_clear()
    slope = lambda i: -np.degrees(np.arctan((road(WAY(i) + 4)[1] - road(WAY(i) - 4)[1]) / 8))  # fmt: skip
    k.act(hero, last, loc=now(place), rot=now(lambda i: (0, slope(i), heading(i))))  # fmt: skip
    z.move_part("gaze", last, rot=now(lambda i: (0, -HEAD(i)[1], HEAD(i)[0])))  # fmt: skip
    k.lamp("path", (40, 20, 40), (2, 40, 4), 16000, "#FFE0C0", 12)
    k.lamp("eye", (-12, 36, 92), EYE, 60000, "#FFF0DC", 6)
    land()
    darkness(hero)
    kerchief(last, now)  # after the darkness: its red stays visible in the niche
    return z.LOOK


EYE = (-36.5, 80, 66)  # the right eye of the skull, the one that the path can see
FRONT = (9, 0, 46)  # a camera in front of this eye
CAMERAS = {
    "odjazd": [(0, (49, 10, 26), (-24, 68, 29), 24), (7, (49, 10, 26), (-20, 70, 29), 24)],
    "pierwsze_pozegnanie": [(0, (26, 20, 6), (1, -2, 11), 26), (7, (26, 24, 6), (1, 2, 11), 26)],
    "znajomy_las": [(0, (24, -93, 9), (5, -30, 11), 32), (7, (23, -88, 9), (5, -30, 11), 32)],
    "oko_bramy": [(0, (24, -64, 34), (10, -36.5, 32), 70)],
    "cala_droga": [(0, (86, -84, 34), (-14, 34, 28), 24), (7, (80, -76, 34), (-14, 34, 28), 24)],
    "ktos_jeszcze_patrzy": [(0, (38, 20, 16), (-30, 52, 22), 20), (2, (38, 20, 16), (-30, 52, 22), 20), (6, (38, 20, 16), (-30, 54, 28), 20)],
    "rozpoznanie": [(0, (11, 22, 9), (-1, 41, 8), 45), (3, (12, 27, 10), (0, 46, 9), 45)],
    "ostatni_jasny_kamien": [(0, (28, 37, 10), (-20, 73, 28), 20), (7, (27, 42, 10), (-20, 75, 29), 20)],
    "odciete_oko": [(0, (30, 30, 14), EYE, 70), (2.5, (7, 52, 14), EYE, 70)],
    "polkniety": [(0, (34, 52, 16), (7, 77, 13), 45)],
    "urwany_ruch": [(0, FRONT, EYE, 100)],
    "czekanie": [(0, (65, -14, 46), (-28, 76, 46), 40), (11, (62, -11, 46), (-28, 76, 46), 40)],
    "nikogo": [(0, (30, 36, 18), (8, 68, 10), 48)],
    "odpuszcza": [(0, FRONT, EYE, 85)],
    "decyzja_w_cieniu": [(0, (-1, 97, 16), (7, 72, 13.5), 24)],
    "wraca": [(0, (32, 48, 13), (7, 73, 11), 50), (7, (35, 45, 13), (7, 70, 11), 50)],
    "za_pozno": [(0, (27, 43, 10), (-20, 75, 29), 20), (3, (27, 43, 10), (-20, 75, 29), 20), (5, (33, 47, 10), EYE, 60), (7, (33, 47, 10), EYE, 60)],
    "znalazla_go": [(0, FRONT, EYE, 100), (11, (8, 2, 47), EYE, 100)],
    "do_widzenia": [(0, (22, 43, 6), (-12, 68, 28), 19), (11, (22, 43, 6), (-12, 68, 28), 19)],
    "odpowiedz": [(0, FRONT, EYE, 85)],
    "ostatnie_spojrzenie": [(0, (49, 10, 26), (-20, 70, 29), 24), (12, (63, -4, 32), (-19, 68, 31), 24)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
