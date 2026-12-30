# ABOUTME: The shots of the film "Zdarta płyta": a drum and a tanker are one huge record player, and its needle sticks.
# ABOUTME: The drum stands in the middle, the tanker on a stage at the right, the orchestra on a balcony, a ramp at the left.
import numpy as np

import scena as z  # opens the way to the library
import basetla
import bebniak
import cysterna
import forma as f
import gitary
import kit as k
import lutnie
import rozklad
import ruch as r
import swiat_namiot
import wspolne as w
import zyrandol

beat, BEAT = z.beat, rozklad.BEAT
SMALL = 0.55  # size of the hero; the record player is a giant
DRUM = 1.2
PLATE = 5.9 * DRUM  # height of the record
STAGE, STAGE_X = 1.65, 8.2  # height of the stage and its left end
TANK, ARM = 1.3, 1.7  # size of the tanker; its arm is longer than the arm of the model
STUCK, FREE = (
    11.3,
    9.7,
)  # x of the tanker: the needle in the scratch, the needle in the middle
BALCONY = 5.0
RAMP = -23.0  # x where the ramp begins
PLAYERS = ((lutnie, (-13.0, 12.5), 1.5), (basetla, (-2.0, 13.0), 1.35), (gitary, (9.0, 12.5), 1.55))  # fmt: skip
SHADE = (-19.5, 2.0, 10.5)  # the paper lamp
DISC = np.array(SHADE) + 1.3 * np.array((0.25, -1.5, 4.35))
CLOSE = (tuple(DISC + (0.1, -3.4, 0.1)), tuple(DISC))  # the first and the last picture
FRONT = ((1.0, -39.0, 13.0), (0.6, 4.0, 7.6))


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def theatre():
    swiat_namiot.figure()
    swiat_namiot.mood(light=0.24)
    k.lamp("gold", (-18, -32, 26), (0, 6, 6), 21000, "#FFB868", 7)
    k.lamp("teal", (36, -12, 24), (4, 8, 6), 26000, "#48B0C8", 9)
    players = k.lamp("players", (-4, -8, 30), (-2, 13, 9), 15000, "#FFD090", 5)
    k.lamp("record", (2, -4, 24), (0, 0, 7), 15000, "#FFE2B0", 3).data.spread = 0.8
    wood = k.paint("boards", ["#3A1A18", "#6C2C28", "#94493A"], scale=0.6, wrinkles=0.6, rough=0.7)  # fmt: skip
    trim = k.paint("trim", ["#8A5C20", "#D09A3C", "#F0CC78"], scale=0.8, rough=0.45)
    stage = [f.box((2.35, 11.0, STAGE), (STAGE_X + 1.2 + 2.4 * n, 0.5, STAGE / 2)) for n in range(11)]  # fmt: skip
    balcony = [f.box((2.35, 9.0, BALCONY), (-20 + 2.4 * n, 14.0, BALCONY / 2)) for n in range(16)]  # fmt: skip
    k.add("boards", f.gather(stage + balcony), wood)
    edge = [f.box((26.4, 0.25, 0.25), (STAGE_X + 13.2, -5.0, STAGE)), f.box((38.6, 0.25, 0.3), (-2, 9.5, BALCONY))]  # fmt: skip
    k.add("trim", f.gather(edge), trim)
    # the ramp: planks between the ground and the record
    end = -2.78 * DRUM
    planks = []
    for x in np.arange(RAMP + 0.3, end, 0.72):
        planks.append(f.box((0.62, 3.2, 0.2), (x, 0, level(x) - 0.12)))
    legs = [f.box((0.3, 0.3, level(x)), (x, y, level(x) / 2 - 0.2)) for x in (-19.0, -14.5, -10.0) for y in (-1.3, 1.3)]  # fmt: skip
    k.add("ramp", f.gather(planks), trim)
    k.add("ramp_legs", f.gather(legs), wood)
    z.put(zyrandol, SHADE, 1.3)
    return players


def level(x):
    """Height of the way of the hero: ground, ramp, record."""
    end = -2.78 * DRUM
    return float(np.interp(x, (RAMP, end), (0.0, PLATE)))


def record():
    """Grooves on the drum, and the scratch that comes under the needle when it sticks."""
    top, high = k.obj("bebniak_tafla"), PLATE / DRUM - bebniak.TOP + 0.015
    groove = k.paint("groove", ["#0A0C0C", "#161A1A", "#242A2A"], rough=0.35)
    turn = np.linspace(0, 2 * np.pi, 80)
    rings = [f.tube([(q * np.cos(a), q * np.sin(a), high, 0.05) for a in turn]) for q in np.arange(0.7, 2.6, 0.3)]  # fmt: skip
    k.add("grooves", f.gather(rings), groove, top)
    red = k.paint("scratch", ["#7C1408", "#C42C14", "#F05A2C"], rough=0.5)
    a = np.radians(-84)
    line = [(q * np.cos(a) + 0.08 * (-1) ** n, q * np.sin(a), high + 0.03, 0.08) for n, q in enumerate(np.linspace(0.9, 2.6, 7))]  # fmt: skip
    k.add("scratch", f.tube(line), red, top)


def machine(last, spin, x=lambda i: STUCK, lift=lambda i: 0.0):
    """The record player. spin(frame): degrees of the record; x(frame): place of the tanker; lift(frame): degrees of its arm."""
    root = z.put(bebniak, (0, 0, 0), DRUM, -16)
    for o in root.children_recursive:
        o.hide_render = o.hide_render or "nici" in o.name or "nici" in (o.parent.name if o.parent else "")  # fmt: skip
    record()
    k.act(k.obj("bebniak_tafla"), last, rot=lambda i: (0, 0, spin(i)))
    root = z.put(cysterna, (x(1), 0, STAGE), TANK, 0)
    k.act(root, last, loc=lambda i: (x(i), 0, STAGE))
    arm = k.obj("cysterna_ramie")
    turn = np.degrees(arm.rotation_euler)
    k.act(arm, last, rot=lambda i: (turn[0], turn[1] + lift(i), turn[2]), size=lambda i: ARM)  # fmt: skip
    for n, radius in enumerate((1.36, 1.26, 1.36, 1.26)):
        z.move_part(f"cysterna_kolo_{n}", last, rot=lambda i, q=radius: (0, np.degrees((x(i) - x(1)) / (q * TANK)), 0))  # fmt: skip


def snap(b):
    """0, and 1 from the jump of the needle at the beat 6.9 of the phrase."""
    return float(np.clip((b - 6.9) / 0.3, 0, 1))


def phrase(i, start=0.0):
    """Beats since the begin of the phrase that sticks; it lasts two bars."""
    return ((i - 1) / BEAT - start) % 8


def deep(b, n):
    """How deep the player n bows at the beat b of the phrase: one after another, never to the end."""
    return 0.62 * r.ease(b, 0.3 + 1.6 * n, 2.6 + 1.6 * n)


def stuck(i, n, start=0.0):
    b = phrase(i, start)
    return deep(b, n) * (1 - snap(b))


def whole(i, n, start=0.0):
    """The full bow and the way back, in two bars."""
    b = phrase(i, start)
    return r.ease(b, 0.3 + n, 3.0 + n) * (1 - r.ease(b, 4.2 + n, 5.9 + n))


def turning(i, start=0.0):
    """The record goes a third of a turn and jumps back."""
    b = phrase(i, start)
    return 100 * min(b, 6.9) / 6.9 * (1 - snap(b))


def jump(i, start=0.0):
    """The arm: the needle leaves the record when it jumps."""
    b = phrase(i, start)
    return 16 * float(np.clip((b - 6.55) / 0.3, 0, 1)) * (1 - float(np.clip((b - 7.15) / 0.45, 0, 1)))  # fmt: skip


def orchestra(last, power, extra=lambda i, n: 0.0):
    """power(frame, n): how deep the player n bows. extra: 0 to 1, the figure after the bow."""
    for n, (module, (x, y), size) in enumerate(PLAYERS):
        root = z.put(module, (x, y, BALCONY), size)
        root.rotation_mode = "ZYX"
        k.act(root, last, rot=lambda i, n=n: (30 * power(i, n), 0, 0))
    for n in range(3):
        z.move_part(f"lutnie_{n}", last, rot=lambda i, n=n: (0, (n - 1) * (26 * power(i, 0) + 20 * extra(i, 0)), 0))  # fmt: skip
        z.move_part(f"gitary_{n}", last, rot=lambda i, n=n: (0, (n - 1) * (16 * power(i, 2) + 24 * extra(i, 2)), 0))  # fmt: skip
    z.move_part("basetla_gitara", last, loc=lambda i: (0, -0.6 * extra(i, 1), 1.6 * extra(i, 1)))  # fmt: skip


def hero(last, place, heading=lambda i: 0.0, pitch=lambda i: 0.0, gaze=None):
    """place(frame) = (x, y, z), heading in degrees, pitch: his front goes up."""
    trip = [0.0]
    for i in range(2, last + 1):
        a, b, turn = np.array(place(i - 1)), np.array(place(i)), np.radians(heading(i))
        trip.append(trip[-1] + float((b - a)[:2] @ (np.cos(turn), np.sin(turn))) / SMALL)  # fmt: skip
    root = w.rider(last, lambda i: trip[min(max(int(i), 1), last) - 1], 0)
    root.animation_data_clear()
    root.scale = (SMALL,) * 3
    k.shrink(root, SMALL)
    k.act(root, last, loc=place, rot=lambda i: (0, -pitch(i), heading(i)))
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)
    return root


NEEDLE = ((0.5, -13.0, 12.5), (1.2, 0.0, 7.6))


def tarcza(last):
    theatre()
    spin = lambda i: 0.0 if i < beat(9) else 0.028 * (i - beat(9)) ** 1.6
    machine(last, spin, lift=lambda i: 24 * (1 - z.go(i, 10, 14)) + 1.5 * r.ring_down(i, [(beat(14), 1)], 8))  # fmt: skip
    orchestra(last, lambda i, n: 0.45 * z.bump(i, 15 + 0.7 * n, 16.5 + 0.7 * n, 30, 31))
    # first the needle that comes down on the record, then the whole theatre
    t, u = lambda i: z.go(i, 1.5, 9), lambda i: z.go(i, 14.5, 19)
    way = lambda n: lambda i: mix(mix(CLOSE[n], NEEDLE[n], t(i)), FRONT[n], u(i))
    z.camera(last, way(0), way(1), 35)
    return z.LOOK


SEAT = (-9.5, -10.0)


def koncert(last):
    theatre()
    # the needle hesitates for a moment, and the hero stops
    machine(last, lambda i: 1.7 * i, lift=lambda i: 5 * z.bump(i, 21, 21.4, 21.6, 22))
    orchestra(last, whole)
    x = lambda i: z.beats(i, (3, -34.0), (13, SEAT[0]), (30, SEAT[0]))
    hero(last, lambda i: (x(i), SEAT[1], 0), pitch=lambda i: 5 * abs(r.wave(i, 6)) * z.go(i, 14, 16) * (1 - z.go(i, 20.8, 21.4)), gaze=lambda i: (0, -18 * z.go(i, 12, 14), 55 * z.go(i, 12, 14) + 6 * r.wave(i, 2)))  # fmt: skip
    t = lambda i: z.go(i, 1, 14)
    z.camera(last, lambda i: mix((0, -44, 12), (-0.5, -39, 11), t(i)), lambda i: mix((0, 4, 7.4), (-0.5, 4, 5.6), t(i)), 34)  # fmt: skip
    return z.LOOK


STICK = ((0.4, -31.0, 17.0), (0.2, 3.0, 7.4))


def zaciecie(last):
    theatre()
    machine(last, turning, lift=jump)
    orchestra(last, stuck)
    z.camera(last, lambda i: STICK[0], lambda i: STICK[1], 34)
    return z.LOOK


def jeszcze_raz(last):
    theatre()
    machine(last, turning, lift=jump)
    orchestra(last, stuck)
    x = lambda i: z.beats(i, (10.5, SEAT[0]), (23, 24.0), (25, 30.0))
    jolt = lambda i: r.ring_down(i, [(beat(6.9), 1), (beat(14.9), 0.6)], 9)
    look = lambda i: 55 - 35 * z.bump(i, 3, 4, 6, 6.8) + 45 * jolt(i) - 45 * z.go(i, 7.8, 8.8)  # fmt: skip
    hero(last, lambda i: (x(i), SEAT[1], 0), pitch=lambda i: 12 * jolt(i), gaze=lambda i: (0, -18, look(i)))  # fmt: skip
    t = lambda i: z.go(i, 9, 20)
    z.camera(last, lambda i: mix((-4, -31, 5.5), (5, -34, 6.5), t(i)), lambda i: mix((-3, 2, 5.4), (5, 2, 6.0), t(i)), 34)  # fmt: skip
    return z.LOOK


TOUCH = 4.22 * TANK + 5.2 * SMALL - 0.9  # from the tanker to the hero who pushes it


def odrobinke(last):
    theatre()
    shift = lambda i: 0.22 * z.bump(i, 7, 7.6, 7.8, 8.4) + 0.4 * z.bump(i, 12, 12.7, 13, 13.8) + (STUCK - FREE) * z.go(i, 17, 22.8)  # fmt: skip
    x = lambda i: STUCK - shift(i)
    # the needle is past the scratch: the record turns on, and the bow ends in peace
    past = beat(22.4)
    free = lambda i: i > past
    calm = lambda i, n: stuck(past, n) * (1 - z.go(i, 23.5 + 0.5 * n, 25.5 + 0.5 * n))
    machine(last, lambda i: turning(i) if not free(i) else turning(past) + 1.7 * (i - past), x, lambda i: jump(i) if not free(i) else 0.0)  # fmt: skip
    orchestra(last, lambda i, n: stuck(i, n) if not free(i) else calm(i, n))
    away = lambda i: 9 * (1 - z.go(i, 0, 6.8)) + 1.8 * z.bump(i, 8.6, 9.6, 10.4, 11.9) + 2.6 * z.bump(i, 14, 15, 15.6, 16.9) + 0.8 * z.go(i, 24, 25.5)  # fmt: skip
    strain = lambda i: 11 * z.bump(i, 7, 7.4, 7.8, 8.4) + 15 * z.bump(i, 12, 12.5, 13, 13.8) + 11 * z.bump(i, 17, 18, 21.5, 22.8)  # fmt: skip
    hero(last, lambda i: (x(i) + TOUCH + away(i), 0, STAGE), lambda i: 180.0, strain, lambda i: (0, -14 * z.go(i, 24, 25.5), 0))  # fmt: skip
    z.camera(last, lambda i: (8.8, -32, 16.0), lambda i: (8.0, 2, 5.6), 35)
    return z.LOOK


def dalej(last):
    theatre()
    # the record starts as slowly as before, so all wait for the jump that does not come
    late = lambda i: max(i - beat(8), 0)
    gain = lambda i: late(i) ** 2 / 60 if late(i) < 30 else late(i) - 15
    machine(
        last, lambda i: 100 * (i - 1) / (6.9 * BEAT) + 0.73 * gain(i), lambda i: FREE
    )
    # the same first beats; this time the bow goes on
    bow = lambda i, n: deep(min((i - 1) / BEAT, 6.6), n) + 0.85 * z.go(i, 6.8 + 0.4 * n, 8.6 + 0.4 * n)  # fmt: skip
    rise = lambda i, n: 1 - z.go(i, 12 + n, 13.6 + n)
    figure = lambda i, n: z.go(i, 13 + 2 * n, 14.6 + 2 * n)
    orchestra(last, lambda i, n: bow(i, n) * rise(i, n) + 0.3 * figure(i, n) * whole(i, n), figure)  # fmt: skip
    x = lambda i: z.beats(i, (8, 27.0), (21, -20.0), (24, -27.0))
    hero(last, lambda i: (x(i), 7.3, 0), lambda i: 180.0, gaze=lambda i: (0, -14, 55 * z.bump(i, 10, 12, 17, 20)))  # fmt: skip
    z.camera(last, lambda i: STICK[0], lambda i: STICK[1], 34)
    return z.LOOK


def aboard(x):
    """Pitch of the hero on his way: flat, ramp, flat."""
    end = -2.78 * DRUM
    steep = np.degrees(np.arctan2(PLATE, end - RAMP))
    return steep * float(np.interp(x, (RAMP - 1, RAMP + 2, end - 1.6, end + 0.8), (0, 1, 1, 0)))  # fmt: skip


def riding(x):
    """Height of the hero: on the edge of the record he does not sink into it."""
    end = -2.78 * DRUM
    over = float(np.interp(x, (end - 2.6, end - 0.6, end + 1.2), (0, 0.75, 0)))
    return level(x) + over


def seat(turn):
    """Place of the hero on the record: his helmet stays over the middle when he turns."""
    a = np.radians(turn)
    return -HELMET * np.cos(a), -HELMET * np.sin(a), PLATE


HELMET = 0.17  # from the middle of the hero to the middle of his helmet


def na_plycie(last):
    theatre()
    LAND = beat(18)
    spin = lambda i: 1.7 * (i - LAND) * z.go(i, 18, 19.5) if i > LAND else 1.7 * (i - LAND) * (1 - z.go(i, 14, 17))  # fmt: skip
    machine(last, spin, lambda i: FREE, lambda i: 40 * z.go(i, 8, 14))
    orchestra(last, lambda i, n: 0.7 * whole(i, n) * (1 - z.go(i, 16, 17)), lambda i, n: 1 - z.go(i, 15, 17))  # fmt: skip
    x = lambda i: z.beats(i, (0, -29.0), (4, RAMP - 1.0), (5.5, RAMP - 1.0), (16.5, -HELMET), (28, -HELMET))  # fmt: skip
    turn = lambda i: spin(i) if i > LAND else 0.0
    look = lambda i: 45 * z.bump(i, 4, 4.8, 5.4, 6.5) + 85 * z.bump(i, 20.5, 21.2, 22, 22.8) - 85 * z.bump(i, 23, 23.8, 25, 26)  # fmt: skip
    hero(last, lambda i: seat(turn(i)) if i > LAND else (x(i), 0, riding(x(i))), turn, lambda i: aboard(x(i)), lambda i: (0, -25 * z.bump(i, 25.5, 26.3, 27.2, 28), look(i)))  # fmt: skip
    t = lambda i: z.go(i, 5, 18)
    z.camera(last, lambda i: mix((-11, -33, 9), (-1, -30, 14), t(i)), lambda i: mix((-11, 2, 5.2), (-0.5, 3, 8.0), t(i)), 35)  # fmt: skip
    return z.LOOK


def solowka(last):
    players = theatre()
    k.move(players.data, "energy", lambda i: 15000 * (1 - 0.6 * z.bump(i, 3, 7, 14, 21)), None, last)  # fmt: skip
    # the needle aims, then it comes down on the helmet; the helmet plays
    aim = lambda i: FREE + 1.3 * z.go(i, 1, 3.6)
    down = lambda i: 40 - 17.0 * z.go(i, 4, 7) + 0.3 * r.wave(i, 6) * z.go(i, 7, 8)
    machine(last, lambda i: 3.0 * i, aim, down)
    glad = lambda i, n: 0.8 * whole(i, n, 8.0) * z.go(i, 7, 9)
    orchestra(last, glad, lambda i, n: z.go(i, 8 + n, 10 + n))
    look = lambda i: 70 * z.bump(i, 1, 1.6, 2.4, 3) - 70 * z.bump(i, 3, 3.6, 4.4, 5)
    hero(last, lambda i: tuple(np.array(seat(3.0 * i)) - (0, 0, 0.1 * r.ring_down(i, [(beat(7), 1)], 6))), lambda i: 3.0 * i, gaze=lambda i: (0, -16 * z.bump(i, 5, 6, 8, 9), look(i)))  # fmt: skip
    t = lambda i: z.go(i, 13.5, 23.2)
    z.camera(last, lambda i: mix((-1, -18, 12.5), CLOSE[0], t(i)), lambda i: mix((0.4, 2, 9.4), CLOSE[1], t(i)), 35)  # fmt: skip
    return z.LOOK
