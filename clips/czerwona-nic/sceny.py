# ABOUTME: The film "Czerwona nić": a thread from the spool of a rider catches the hand of a still giant; the rider comes back to give it to that hand, and the giant goes along.
# ABOUTME: One timeline for all shots. The thread is a curve whose points are computed in each frame from the spool and the hand.
import olbrzym as o  # opens the way to the library
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

import ciag
import fabula
import forma as f
import kit as k
import kolos
import nosiciel
import rozklad
import scena as z
import swiat_aleja

T, track, steady = ciag.tick, ciag.track, ciag.steady
BEARER, GIANT = 4.126, 6.276  # sizes of the two giants
STAND = (-33.0, -28.0, 0.0)  # place of the still giant
START = -33.0  # y of the bearer at the start
WHOLE = 48 * rozklad.BAR


def at(bar, beat=1):
    """Frame of the film."""
    return 1 + 15 * T(bar, beat)


# --- the bearer: y of his root, the height of his box and his steps ---
Y = steady((T(1), -33), (T(4), -36), (T(7), -38), (T(10), -41), (T(13), -46), (T(16), -52), (T(18), -55), (T(22), -55), (T(23), -56), (T(30, 3), -56), (T(31, 3), -57), (T(33), -49), (T(35, 3), -36), (T(39), -36), (T(41), -46), (T(42), -50), (T(43), -54), (T(44), -59), (T(47), -73.5))  # fmt: skip
LOW = track((T(1), 1.2), (T(16), 1.2), (T(17), 1.35), (T(23, 3), 1.2), (T(24, 3), 0.2), (T(30, 3), 0.2), (T(31), 1.2), (T(35, 3), 1.2), (T(36, 3), 0.5), (T(38, 4), 1.2))  # fmt: skip


def way(n):
    """How far the bearer is in front of his first place, at the beat n of the film."""
    return START - Y(1 + 15 * n)


def march(moves, first, last, cycle, swing, phase, way=way):
    """Steps of one leg from the beat `first` to `last`; each one lands where the body is in the middle of the stance."""
    n = first + phase
    while n + swing < last:
        moves.append((n, n + swing, way(n + swing + (cycle - swing) / 2)))
        n += cycle
    moves.append((last + phase / 4, last + phase / 4 + swing, way(last)))


def foot(leg):
    order = (0, 2, 1).index(leg)
    moves = []
    march(moves, T(1), T(18), 4, 1.6, order * 4 / 3)
    march(moves, T(22), T(23), 2.4, 0.8, order * 0.8)
    march(moves, T(31, 3), T(35, 3), 2.4, 0.8, order * 0.8)
    march(moves, T(38, 4), T(47), 2.4, 0.8, (2 - order) * 0.8)
    return ciag.steps(0.0, *moves, high=1.05)


FEET = {leg: foot(leg) for leg in range(3)}

# --- the still giant goes after the thread at the end: his way to the front, and how much lower he is ---
AFTER = steady((T(1), 0), (T(42, 1), 0), (T(43), 2.5), (T(44), 7), (T(47), 21))
SOFT = track((T(41, 2), 0), (T(42, 2), 1.1), (T(47), 1.1))


def giant_foot(order):
    moves = []
    march(moves, T(42, 1), T(47), 4, 1.7, 2 * order, lambda n: AFTER(1 + 15 * n))
    return ciag.steps(0.0, *moves, high=1.6)


GIANT_FEET = {leg: giant_foot(n) for n, leg in enumerate(kolos.LEGS)}

# --- the rider: turn (0 = to the west, -90 = to the back), lean to the front, arms (raise, swing) ---
FACE = track((T(1), 0), (T(8), 20), (T(8, 3), 0), (T(17), 10), (T(23), 0), (T(25, 3), -45), (T(35, 3), -40), (T(36, 3), -5), (T(39), 0), (T(42, 2), 0), (T(43), -48), (T(45), -48), (T(45, 3), 0))  # fmt: skip
LEAN = track((T(1), 0), (T(7, 3), 0), (T(8), 18), (T(8, 3), -22), (T(9, 3), -16), (T(10), 28), (T(10, 4), 8), (T(14), 8), (T(14, 2), 32), (T(14, 4), 20), (T(16, 4), 18), (T(17), 38), (T(22), 38), (T(22, 2), 12), (T(23, 3), 0), (T(24), -10), (T(25), 0), (T(25, 3), 25), (T(30, 3), 30), (T(35, 3), 30), (T(36, 3), 35), (T(38, 2), 15), (T(40, 3), 0))  # fmt: skip
REST, BRAKE, HIGH, DOWN, SPOOL = (0, 0), (72, 34), (105, 12), (-30, 0), (68, 38)
ARM_L = track((T(1), REST), (T(9, 4), REST), (T(10), BRAKE), (T(10, 3), BRAKE), (T(10, 4), (108, 8)), (T(12), REST), (T(14), REST), (T(14, 2), BRAKE), (T(14, 3), BRAKE), (T(14, 4), (118, 0)), (T(16), REST), (T(17), (30, 10)), (T(22, 2), (30, 10)), (T(23, 3), REST), (T(24), REST), (T(24, 2), (100, 6)), (T(25), (100, 6)), (T(25, 2), DOWN), (T(29, 4), DOWN), (T(30, 1), SPOOL), (T(37), SPOOL), (T(37, 2), (84, 52)), (T(37, 3), (64, 24)), (T(38, 2), SPOOL), (T(39, 4), SPOOL), (T(40, 1), (96, 36)), (T(40, 2), (96, 36)), (T(40, 4), REST), (T(43, 1), REST), (T(43, 3), HIGH), (T(44, 3), HIGH), (T(45, 1), REST))  # fmt: skip
ARM_P = track((T(1), REST), (T(8, 2), REST), (T(8, 3), (-25, 0)), (T(10), REST), (T(14), REST), (T(14, 2), (62, 46)), (T(14, 3), (62, 46)), (T(14, 4), (112, 10)), (T(16), REST), (T(17), (30, -10)), (T(22, 2), (30, -10)), (T(23, 3), REST), (T(24), REST), (T(24, 2), (100, -6)), (T(25), (100, -6)), (T(25, 2), DOWN), (T(30, 2), DOWN), (T(30, 3), (36, -8)), (T(35, 2), (36, -8)), (T(35, 3), DOWN), (T(36, 2), DOWN), (T(36, 3), (25, 12)), (T(38, 2), (25, 12)), (T(38, 4), REST), (T(43, 1), REST), (T(43, 3), (100, -6)), (T(44, 3), (100, -6)), (T(45, 1), REST))  # fmt: skip


def lean(frame):
    tremble = track((T(18, 4), 0), (T(19), 2), (T(20), 2), (T(20, 2), 0))(frame)
    return LEAN(frame) + tremble * np.sin(frame / 1.7)


def rider(frame):
    """World matrix of the rider, the same chain of parts as in the model."""
    body = Matrix.Translation((0, Y(frame), -LOW(frame))) @ Matrix.Scale(BEARER, 4)
    box = Matrix.Translation((0, 0, 2.35)) @ Matrix.Rotation(np.radians(-24), 4, "Z")
    turn = Euler(np.radians((0, -lean(frame), 24 + FACE(frame))), "XYZ").to_matrix()
    return body @ box @ Matrix.Translation((0.35, 0.05, 2.36)) @ turn.to_4x4()


# --- the spool: it hangs at the left shoulder, its face looks to the front of the rider ---
HUB = Vector((-0.45, -0.75, 1.3))  # in the rider
RADIUS, CORE = (
    0.44,
    0.42,
)  # of the whole winding in the rider, and of the core in RADIUS
WIND = track((T(1), 1.0), (T(8), 0.85), (T(13), 0.66), (T(16), 0.5), (T(16, 3), 0.47), (T(22), 0.47), (T(23), 0.96), (T(38, 2), 0.86), (T(42, 3), 0.66))  # fmt: skip
TURNS = steady((0, 0), (T(6, 2), 0), (T(6, 3), 0.25), (T(7, 3), 0.8), (T(10), 0.9), (T(10, 2), 0), (T(10, 3), 0), (T(10, 4), 1.2), (T(13, 3), 1.8), (T(14, 2), 0.2), (T(14, 3), 0.2), (T(14, 4), 2.2), (T(16), 1.6), (T(16, 3), 0), (T(22), 0), (T(22, 2), -2.4), (T(22, 4), -2), (T(23), 0), (T(36, 4), 0), (T(37), 0.35), (T(38), 0.3), (T(38, 2), 0), (T(39, 2), 0), (T(39, 3), 0.45), (T(42), 0.35), (T(42, 3), 0))  # fmt: skip
SPUN = np.cumsum([TURNS(i) for i in range(1, WHOLE + 1)]) * 360 / 24


def centre(frame):
    return rider(frame) @ HUB


def spool(name, parent, last, now):
    steel = k.paint("szpula_tarcza", ["#2A1C12", "#4A3420", "#6A5034"], rough=0.6)
    red = glow("szpula_nawoj", "#D00C08", 0.75)
    cream = glow("szpula_rdzen", "#FFF4D0", 0.7)
    white = glow("szpula_znak", "#FFFFFF", 1.2)

    def disc(wide, r):
        return f.lathe([(-wide, 0), (-wide, 0.96 * r), (-0.8 * wide, r), (0.8 * wide, r), (wide, 0.96 * r), (wide, 0)], 40, 48)  # fmt: skip

    hub = k.empty(name, parent, tuple(HUB))
    wheel = k.empty(f"{name}_os", hub)
    k.add(f"{name}_tarcza", disc(0.04, 1.08 * RADIUS), steel, wheel, (0.14, 0, 0))
    winding = k.add(f"{name}_czerwien", disc(0.13, RADIUS), red, wheel)
    k.add(f"{name}_rdzen", disc(0.16, CORE * RADIUS), cream, wheel, (-0.02, 0, 0))
    mark = f.box((0.025, 0.07, RADIUS), (-0.2, 0, 0.55 * RADIUS))
    k.add(f"{name}_znak", mark, white, wheel)
    k.act(wheel, last, rot=now(lambda i: (SPUN[int(i) - 1], 0, 0)))
    scale = now(lambda i: (1, WIND(i), WIND(i)))
    k.move(winding, "scale", scale, None, last)


def glow(name, color, strength):
    n = k.shader(name)
    n("ShaderNodeOutputMaterial", {0: n("ShaderNodeEmission", {0: k.rgba(color), 1: strength})})  # fmt: skip
    return n.material


# --- the hand of the still giant: the point of the palm where the thread lies, and the tilt of the fingers ---
A, B, C = Vector((-10, -39, 23)), Vector((-10, -39, 26)), Vector((-8, -39, 23))
PALM = Vector((0, -0.2, -0.55)) * 0.95  # in the hand
TIP = Vector((0, -0.2, -1.1)) * 0.95
HOOK = track((T(1), A), (T(15), A), (T(15, 2), A + Vector((1, 0, 0))), (T(15, 3), A), (T(19, 3), A), (T(20, 3), B), (T(28), B), (T(29, 2), Vector((-10, -39, 24))), (T(33, 3), Vector((-10, -39, 24))), (T(34, 3), B), (T(36), C), (T(40), C), (T(41, 3), Vector((-9, -39, 25))))  # fmt: skip
TILT = track((T(1), -12), (T(19, 4), -12), (T(20, 1), 0), (T(21, 2), 35), (T(21, 4), 45), (T(22, 3), 0), (T(28), 0), (T(29, 2), 15), (T(34), 15), (T(36), 0), (T(38, 2), -12))  # fmt: skip
FINGERS = Vector((1, -0.15, 0)).normalized()
# shoulder, elbow and wrist of the arm that works, and the rest of the forearm, as in the model
SHOULDER, ELBOW, WRIST = Vector((1.75, 0.1, 1.05)), Vector((0.75, -0.1, -1.4)), Vector((0, 0, -2.1))  # fmt: skip
BENT = Euler(np.radians((0, -6, 0)), "XYZ").to_quaternion()


def palm(frame):
    """World rotation of the hand: the palm looks up, the fingers point to the road."""
    tilt = np.radians(TILT(frame))
    along = FINGERS * np.cos(tilt) - Vector((0, 0, np.sin(tilt)))
    up = (Vector((0, 0, 1)) - along * along.z).normalized()
    y, z_ = -up, -along
    return Matrix((y.cross(z_), y, z_)).transposed()


def hook(frame):
    """The point of the palm where the thread lies, in the world."""
    return Vector(HOOK(frame)) - Vector((0, AFTER(frame), 0))


def wrist(frame):
    return hook(frame) - palm(frame) @ PALM * GIANT


def arm(torso, frame):
    """Turns of arm, forearm and hand that bring the palm to its place."""
    goal = torso.inverted() @ wrist(frame) - SHOULDER
    fore = BENT @ WRIST
    a, b, long = ELBOW.length, fore.length, goal.length
    if long > a + b:
        raise ValueError(f"frame {frame}: the arm of the kolos is {long - a - b:.2f} too short")  # fmt: skip
    wanted = np.arccos((long**2 - a**2 - b**2) / (2 * a * b))
    bend = Matrix.Rotation(wanted - ELBOW.angle(fore), 3, ELBOW.cross(fore).normalized()).to_quaternion()  # fmt: skip
    turn = (ELBOW + bend @ fore).rotation_difference(goal)
    elbow = bend @ BENT
    above = torso.to_quaternion() @ turn @ elbow
    hand = above.inverted() @ palm(frame).to_quaternion()
    return turn, elbow, hand


def kolos_arm(last, now):
    bpy.context.view_layer.update()
    torso = k.obj("kolos_tulow").matrix_world.copy()  # at rest
    rows, before = [], [None] * 3
    for i in range(1, last + 1):
        turns = now(
            lambda q: arm(Matrix.Translation((0, -AFTER(q), -SOFT(q))) @ torso, q)
        )(i)
        before = [q.to_euler("XYZ", p) if p else q.to_euler("XYZ") for q, p in zip(turns, before)]  # fmt: skip
        rows.append([np.degrees(q) for q in before])
    for n, part in enumerate(("kolos_ramie_p", "kolos_przedramie_p", "kolos_dlon_p")):
        k.act(k.obj(part), last, rot=lambda i, n=n: tuple(rows[i - 1][n]))


# --- the thread: from the spool to the hand or to its free end ---
# free: 0 = the end lies on the hand, 1 = it hangs free near the spool
FREE = track((T(1), 1), (T(4), 1), (T(4, 2), 1.08), (T(4, 3), 0.7), (T(4, 4), 0), (T(21, 3), 0), (T(22), 0.12), (T(22, 2), 0.5), (T(23), 1), (T(36, 4), 1), (T(38, 2), 0))  # fmt: skip
DANGLE = track((T(1), (-3, -1, -5)), (T(22), (-3, -1, -5)), (T(23), (-2, -1, -3.5)))
SAG = track((T(1), 0.3), (T(6), 1.6), (T(6, 3), 0.5), (T(10), 0.5), (T(10, 3), 0.05), (T(12), 0.8), (T(15), 0.3), (T(15, 2), 1.8), (T(15, 3), 0.1), (T(16, 3), 0), (T(21, 3), 0), (T(22), 3.5), (T(22, 3), 1.5), (T(23), 0.3), (T(37), 0.3), (T(38, 2), 0.6), (T(39, 3), 0.8), (T(41, 2), 0.8), (T(42), 0.1), (T(42, 2), 0.1), (T(43), 1.2), (T(47), 1.6))  # fmt: skip
SLIDE = track((T(1), 0), (T(20, 4), 0), (T(21, 2), 0.7), (T(21, 4), 1.1), (T(23), 1.1), (T(23, 2), 0))  # fmt: skip
SPAN, TAIL = (
    30,
    12,
)  # points from the spool to the end, and of the part that hangs over the palm
# diameter of the thread in metres: thin in the close shots, thick in the wide ones
THICK = {
    "luzny_koniec": 0.22, "pierwszy_obrot": 0.2, "bialy_rdzen": 0.2, "ostatni_zwoj": 0.2,
    "pozwolenie": 0.2, "podanie": 0.22,
    "aleja": 0.5, "czerwona_nic": 0.65, "razem": 0.65,
}  # fmt: skip
WIDE = 0.38


def thread_points(frame):
    """Points of the thread in the world."""
    m = rider(frame)
    start = m @ (HUB - Vector((0, 0, 0.98 * RADIUS * WIND(frame))))
    hand = hook(frame) + palm(frame) @ (TIP - PALM) * GIANT * SLIDE(frame)
    free = FREE(frame)
    swing = Vector((0, 0.4 * np.sin(frame / 9), 0))
    loose = centre(frame) + Vector(DANGLE(frame)) + swing
    end = hand.lerp(loose, free)
    hang = max(1 - 2 * free, 0.0)  # the part behind the palm falls down
    out = []
    for s in np.linspace(0, 1, SPAN):
        drop = 4 * s * (1 - s) * SAG(frame) + 0.4 * np.sin(np.pi * s) * min(free, 1)
        out.append(start.lerp(end, s) - Vector((0, 0, drop)))
    side, low = end + Vector((0.3, 2.4, 0.2)) * hang, end + Vector((0.5, 2.8, -4.5)) * hang  # fmt: skip
    for s in np.linspace(0, 1, TAIL + 1)[1:]:
        out.append(end * (1 - s) ** 2 + side * 2 * s * (1 - s) + low * s**2)
    return out


def thread(last, now, wide):
    red = glow("nic", "#FF0A05", 1.0)
    data = bpy.data.curves.new("nic", "CURVE")
    data.dimensions, data.bevel_depth, data.bevel_resolution, data.use_fill_caps = "3D", wide / 2, 3, True  # fmt: skip
    line = data.splines.new("POLY")
    line.points.add(SPAN + TAIL - 1)
    data.materials.append(red)
    bpy.context.scene.collection.objects.link(bpy.data.objects.new("nic", data))
    rows = np.array([now(thread_points)(i) for i in range(1, last + 1)])
    for n, point in enumerate(line.points):
        point.co = (*rows[0, n], 1)
        for axis in range(3):
            k.channel(data, f"splines[0].points[{n}].co", axis, rows[:, n, axis], None)
    # a knot shows where the thread ends
    knot = k.add("nic_koniec", f.ball((wide, wide, wide)), red)
    k.act(knot, last, loc=lambda i: tuple(rows[i - 1, -1]))


def stage(last, now, shot):
    swiat_aleja.figure()
    swiat_aleja.mood(light=1.2)
    feet = {leg: now(fn) for leg, fn in FEET.items()}
    body = now(lambda i: START - Y(i))
    o.giant(nosiciel, last, (0, START, 0), -90, BEARER, body, feet, now(LOW))
    z.move_part("nosiciel_jezdziec", last, rot=now(lambda i: (0, -lean(i), FACE(i))))
    z.move_part("nosiciel_reka_l", last, rot=now(lambda i: (0, *ARM_L(i))))
    z.move_part("nosiciel_reka_p", last, rot=now(lambda i: (0, *ARM_P(i))))
    steps = {leg: now(fn) for leg, fn in GIANT_FEET.items()}
    o.giant(kolos, last, STAND, -90, GIANT, now(AFTER), steps, now(SOFT))
    kolos_arm(last, now)
    spool("szpula", k.obj("nosiciel_jezdziec"), last, now)
    thread(last, now, THICK.get(shot, WIDE))
    k.lamp("rider", (-30, -70, 42), (0, -46, 22), 26000, "#FFE6C4", 8)
    k.lamp("hand", (-28, -66, 34), (-14, -36, 24), 22000, "#CFE4EC", 8)
    return z.LOOK


# --- cameras: keys in the time of the film ---
def cam(bar, beat, place, aim, lens):
    return T(bar, beat), place, tuple(aim), lens


def on_spool(bar, beat, off, lens, aim=(0, 0, 0)):
    """A camera that keeps its place to the spool."""
    c = centre(at(bar, beat))
    return cam(bar, beat, tuple(c + Vector(off)), c + Vector(aim), lens)


def chest(bar, beat):
    return rider(at(bar, beat)) @ Vector((-0.2, -0.3, 1.0))


FILM = {
    "aleja": [cam(1, 1, (-60, -122, 14), (-16, -32, 25), 27), cam(3, 4, (-55, -112, 14), (-16, -34, 25), 27)],
    "luzny_koniec": [cam(4, 1, (-20, -61, 29), (-6, -39.5, 21.5), 56)],
    "zaczep": [cam(5, 1, (-24, -64, 30), (-7, -40, 23), 48), cam(6, 4, (-24, -64, 30), (-4, -42, 23.5), 48)],
    "pierwszy_obrot": [on_spool(7, 1, (-15, -10, 2), 65), on_spool(7, 4, (-15, -10, 2), 65)],
    "skad_ciagnie": [cam(8, 1, (-20, -68, 31), chest(8, 1), 70), cam(9, 4, (-27, -74, 33), (-4, -42, 23), 45)],
    "coraz_dalej": [cam(11, 1, (-48, -82, 12), (-9, -42, 21), 33), cam(12, 4, (-44, -79, 12), (-9, -44, 21), 33)],
    "bialy_rdzen": [on_spool(14, 1, (-14, -8, 2), 85), on_spool(14, 4, (-14, -8, 2), 85)],
    "proba_sprezyny": [cam(15, 1, (-23, -60, 27), (-9, -40, 22.5), 58)],
    "ostatni_zwoj": [on_spool(16, 1, (-14, -9, 2), 85), on_spool(16, 4, (-14, -9, 2), 85), on_spool(17, 2, (-18, -12, 3), 55, (0, 1, 0))],
    "napiecie": [cam(18, 1, (-38, -86, 34), (-5, -48, 24), 45), cam(19, 4, (-34, -81, 33), (-5, -48, 24), 48)],
    "otwarta_dlon": [cam(20, 1, (-22, -58, 31), (-9, -39, 23.5), 75), cam(21, 4, (-22, -58, 31), (-8.5, -40, 24), 75)],
    "uwolnienie": [cam(22, 1, (-36, -82, 34), (-6, -46, 23), 46), cam(22, 4, (-36, -82, 34), (-3, -54, 23), 50)],
    "odzyskana_nic": [cam(23, 1, (-30, -71, 24), chest(23, 1) + Vector((-1, 0, 1)), 55), cam(24, 4, (-30, -71, 24), chest(24, 4) + Vector((-1, 0, 1.5)), 55)],
    "pusta_dlon": [cam(25, 1, (-6, -82, 29), (-1, -56, 24.5), 62), cam(26, 1, (-6, -85, 30), (-4, -50, 25), 52), cam(27, 4, (-6, -85, 30), (-4, -50, 25), 52)],
    "spojrzenie_kolosa": [cam(28, 1, (-20, -62, 28), (-11.5, -39, 24), 75)],
    "zawroc": [cam(30, 1, (-22, -78, 27), chest(30, 1), 65), cam(31, 4, (-38, -92, 18), (-2, -55, 16), 37)],
    "powrot": [cam(32, 1, (-56, -86, 23), (-9, -48, 19), 34), cam(35, 4, (-52, -73, 23), (-13, -37, 20), 34)],
    "podanie": [cam(36, 1, (-8, -72, 33), (-6, -41, 24.5), 52), cam(38, 4, (-8, -68, 32), (-6.5, -40, 24), 55)],
    "pozwolenie": [on_spool(39, 1, (-15, -10, 2), 80), on_spool(40, 4, (-15, -10, 2), 80)],
    "czerwona_nic": [cam(41, 1, (-52, -112, 22), (-13, -42, 22), 34), cam(42, 4, (-52, -114, 22), (-13, -46, 22), 34)],
    "razem": [cam(43, 1, (-24, -132, 9), (-15, -46, 24), 30), cam(46, 4, (-22, -158, 9), (-15, -60, 25), 30)],
}  # fmt: skip
FIRST = {
    shot: (frame - 1) // 15
    for shot, frame in rozklad.story(fabula.SHOTS, fabula.JUMPS).items()
}
CAMERAS = {shot: [(n - FIRST[shot], *rest) for n, *rest in keys] for shot, keys in FILM.items()}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
