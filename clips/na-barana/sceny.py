# ABOUTME: The film "Na barana": a small rider wants a giant who walks by to see his greeting; the giant comes back and answers.
# ABOUTME: One timeline for all shots. u is across the road (to the right), v along it; road() turns them into places of the world.
import olbrzym as o  # opens the way to the library
import numpy as np

import ciag
import fabula
import kit as k
import nosiciel
import piechur
import scena as z
import swiat_szosa

T, track = ciag.tick, ciag.track
TURN = 97.125  # direction of the road here, in degrees
WALKER, LANE = 46 / 7.02, -10.0  # size of the giant who walks, and his u
BEARER, POST = 34 / 8.24, (12.0, 0.0)  # size of the giant with the rider, and his u, v


def road(u, v, height=0.0):
    a = np.radians(TURN)
    return (2.375 + u * np.sin(a) + v * np.cos(a), -14 - u * np.cos(a) + v * np.sin(a), height)  # fmt: skip


# --- the walker: way along the road in metres; he goes by, stops, and hurries back ---
START, STOP, BACK = -62.0, 36.0, -4.0
BODY = ciag.steady((T(1), START), (T(22), 34.6), (T(22, 3), STOP), (T(26, 3), STOP), (T(31), BACK))  # fmt: skip


def places():
    """The steps of both feet: (lift, landing, v)."""
    at = lambda bar: BODY(1 + 60 * (bar - 1))
    left = [(T(b), T(b) + 3.8, at(b + 0.95) + 4.6) for b in range(1, 22, 2)]
    right = [(T(b), T(b) + 3.8, at(b + 0.95) + 4.6) for b in range(2, 21, 2)]
    right.append((T(22), T(22, 3.6), STOP))
    for b in (26.5, 27.5, 28.5, 29.5, 30.5):
        right.append((T(b), T(b) + 1.9, max(at(b + 0.5) - 4.2, BACK)))
        left.append((T(b + 0.5), T(b + 0.5) + 1.9, max(at(b + 1) - 4.2, BACK + 3)))
    return left, right


LEFT, RIGHT = places()
FEET = {"l": ciag.steps(START - 4.6, *LEFT, high=3.4), "p": ciag.steps(START, *RIGHT, high=3.4)}  # fmt: skip
CROUCH = track((T(1), 1.0), (T(22), 1.0), (T(22, 3), 2.6), (T(23, 3), 1.0), (T(31), 1.0), (T(33, 3), 0.8), (T(35, 3), 3.7))  # fmt: skip
LEAN = track((T(1), 0), (T(20, 3), 0), (T(21, 1), -8), (T(22), -4), (T(22, 3), 20), (T(23, 3), 2), (T(26, 2), 0), (T(27), -14), (T(30, 3), -14), (T(31, 2), 6), (T(33, 3), 0), (T(35, 3), 24))  # fmt: skip
TWIST = track((T(20, 2), 0), (T(21), -14), (T(22), -14), (T(24), -10), (T(24, 4), -46), (T(26, 2), -50), (T(28), -30), (T(31, 2), -42))  # fmt: skip
CAP = track((T(20, 2), 0), (T(21), -30), (T(21, 3), -30), (T(24), -30), (T(25), -62), (T(31, 2), -34))  # fmt: skip
SMALL = track((T(37), 4), (T(37, 3), 58), (T(38), 26), (T(38, 2), 58), (T(38, 4), 26), (T(39, 2), 58), (T(39, 4), 26), (T(40, 2), 50))  # his short arm  # fmt: skip

# --- the rider and the giant that carries him ---
LOW = track((T(1), 0.7), (T(11, 3), 0.7), (T(12, 1), 0.9), (T(13, 3), 1.85), (T(15, 4), 1.85), (T(16, 1), 1.85), (T(17), 0.05), (T(41), 0.05), (T(42), 0.7))  # fmt: skip
BEND = track((T(1), 0), (T(2), 10), (T(4), 16), (T(7), 16), (T(8, 3), 4), (T(9, 1), 4), (T(9, 3), 34), (T(10, 4), 34), (T(11, 2), 4), (T(11, 4), 22), (T(13), 8), (T(15, 4), 6), (T(16, 3), 18), (T(18, 2), 26), (T(19, 4), 28), (T(20, 2), 10), (T(22), 24), (T(29, 2), 26), (T(30), -4), (T(31), 8), (T(33), 18), (T(39, 1), 18), (T(39, 3), 32), (T(40, 2), 20), (T(41), 20), (T(42), 8), (T(42, 3), 26), (T(44), 26), (T(44, 3), 8))  # fmt: skip
WATCH = track((T(1), 172), (T(8), 160), (T(9, 3), 130), (T(11), 150), (T(13), 120), (T(15), 84), (T(16, 3), 50), (T(18), 24), (T(21), 12), (T(26), 12), (T(28, 2), 14), (T(29, 1), 44), (T(31), 86), (T(41), 86), (T(42), 130), (T(43), 100), (T(44, 4), 35))  # fmt: skip
ARM_L = track((T(4, 2), 0), (T(4, 3), 110), (T(4, 4), 80), (T(5, 1), 115), (T(5, 2), 80), (T(5, 3), 115), (T(5, 4), 80), (T(6, 1), 112), (T(8), 112), (T(8, 3), 0), (T(15, 4), 10), (T(16, 4), 60), (T(17, 2), 122), (T(18), 60), (T(18, 1.6), 122), (T(18, 2.2), 60), (T(18, 2.8), 122), (T(18, 3.4), 60), (T(18, 4), 122), (T(19), 60), (T(19, 1.6), 122), (T(19, 2.2), 60), (T(19, 2.8), 122), (T(20, 2), 118), (T(21), 50), (T(22), 0), (T(29, 3), 0), (T(30, 1), 70), (T(31), 122), (T(32), 116), (T(32, 2), 122), (T(33), 20), (T(33, 3), 0), (T(42, 1), 0), (T(42, 3), 115), (T(42, 4), 75), (T(43, 1), 115), (T(43, 2), 75), (T(43, 3), 115), (T(44, 2), 115), (T(44, 4), 0))  # fmt: skip
ARM_R = track((T(15, 4), 10), (T(16, 4), 60), (T(17, 2), 122), (T(18), 110), (T(18, 1.6), 60), (T(18, 2.2), 122), (T(18, 2.8), 60), (T(18, 3.4), 122), (T(18, 4), 60), (T(19), 122), (T(19, 1.6), 60), (T(19, 2.2), 122), (T(19, 2.8), 100), (T(20, 2), 118), (T(21), 50), (T(22), 0), (T(29, 3), 0), (T(30, 1), 70), (T(31), 122), (T(32), 116), (T(32, 2), 122), (T(33), 20), (T(33, 3), 0))  # fmt: skip
WAVE = track(
    (T(39, 3), 0), (T(40, 1), 80), (T(41), 80), (T(42), 0)
)  # the last small answer of the rider


# --- the greeting before the story (bars 42 to 44): the snail drives by, hops and nods to the rider ---
GUEST = ciag.steady((T(42), -34), (T(43, 1), -4), (T(44), 6), (T(45), 52))
HOP = track((T(43, 1), 0), (T(43, 1.5), 1.6), (T(43, 2), 0), (T(43, 3), 0), (T(43, 3.5), 1.6), (T(43, 4), 0))  # fmt: skip
NOD = track((T(42), 8), (T(42, 4), 34), (T(43, 1.5), 34), (T(43, 2), 4), (T(43, 2.7), 34), (T(43, 3.5), 34), (T(43, 4), 4), (T(44, 1), 34), (T(44, 4), 8))  # fmt: skip


def guest(last, now):
    way = lambda i: road(-3, GUEST(i), HOP(i) + 0.2)
    hero = z.driver(last, now(lambda i: way(i)[:2]), lambda i: TURN)
    hero.animation_data_clear()
    k.act(hero, last, loc=now(way), rot=lambda i: (0, 0, TURN))
    z.move_part("gaze", last, rot=now(lambda i: (0, -NOD(i), -1.6 * NOD(i))))


def tremble(frame):
    """The effort of the deep crouch."""
    return track((T(35), 0), (T(36), 1))(frame) * 0.5 * np.sin(frame / 2.6)


def walker(last, now):
    feet = {q: now(fn) for q, fn in FEET.items()}
    o.giant(piechur, last, road(LANE, 0), TURN, WALKER, now(BODY), feet, now(CROUCH))
    fringe = k.obj("piechur_fredzle")
    fringe.hide_render = fringe.hide_viewport = True
    stride = lambda i: 3 * np.sin(np.pi * (i - 1) / 60) * (i < 60 * 21)
    z.move_part("piechur_tulow", last, rot=now(lambda i: (LEAN(i) + tremble(i), 0.6 * stride(i), TWIST(i) + stride(i))))  # fmt: skip
    z.move_part("piechur_czapa", last, rot=now(lambda i: (0.6 * LEAN(i - 10), 0, CAP(i))))  # fmt: skip
    z.move_part("piechur_ramie_l", last, rot=now(lambda i: (-0.6 * SMALL(i) + 4 * stride(i), SMALL(i), 0)))  # fmt: skip
    z.move_part("piechur_ramie_p", last, rot=now(lambda i: (-4 * stride(i), 0, 0)))


def stage(last, now, shot):
    swiat_szosa.figure()
    swiat_szosa.mood(light=1.25)
    if shot == "dzien_dobry":
        guest(last, now)
    else:
        walker(last, now)
    o.giant(nosiciel, last, road(*POST), TURN + 90, BEARER, down=now(LOW))
    z.move_part("nosiciel_jezdziec", last, rot=now(lambda i: (0, -BEND(i), WATCH(i))))
    z.move_part("nosiciel_reka_l", last, rot=now(lambda i: (0, ARM_L(i) + WAVE(i), 0)))
    z.move_part("nosiciel_reka_p", last, rot=now(lambda i: (0, ARM_R(i), 0)))
    z.move_part("nosiciel_kabel", last, rot=now(lambda i: (5 * np.sin(i / 17), -0.5 * BEND(i - 8), 0)))  # fmt: skip
    k.lamp("rider", road(-24, -22, 46), road(12, 0, 28), 42000, "#FFE6C4", 9)
    k.lamp("walker", road(-46, 20, 50), road(-10, 10, 24), 60000, "#CFE4EC", 12)
    return z.LOOK


def cam(beat, place, aim, lens):
    return beat, road(*place), road(*aim), lens


CAMERAS = {
    "dzien_dobry": [cam(0, (-20, 30, 4), (7, 0, 14), 25), cam(11, (-20, 34, 4), (7, 2, 14), 25)],
    "dwa_olbrzymy": [cam(0, (-50, -66, 14), (4, -18, 21), 20), cam(11, (-46, -58, 14), (4, -16, 21), 20)],
    "pierwsze_czesc": [cam(0, (-2, -17, 28), (12, 0, 24.5), 52)],
    "krotkie_ramie": [cam(0, (-40, -52, 32), (-10, -32, 31), 32), cam(3.8, (-40, -48, 32), (-10, -27, 31), 32)],
    "pomysl": [cam(0, (-1, -9, 29), (12, 0, 23.5), 48)],
    "nogi_nosiciela": [cam(0, (4, -7, 38), (9, -1, 14), 28), cam(3.8, (4, -7, 38), (8.6, -1, 10), 28)],
    "jeszcze_raz": [cam(0, (4, -11, 28), (12, 0, 25), 32)],
    "wielki_przysiad": [cam(0, (-46, -34, 5), (0, -2, 21), 24), cam(7.8, (-42, -30, 5), (0, 0, 20), 24)],
    "noga_jak_sciana": [cam(0, (-27, 2, 4), (10, 1, 19), 25)],
    "do_samej_gory": [cam(0, (-16, -24, 4), (11, 0, 21), 26), cam(7.8, (-16, -24, 4), (11, 0, 25), 26)],
    "zobacz_mnie": [cam(0, (-1, -15, 25), (11, 1, 26), 42), cam(7.8, (1, -13, 25.5), (11, 1, 26.5), 42)],
    "odchodzi": [cam(0, (21, -22, 38), (-6, 26, 25), 28)],
    "hamowanie": [cam(0, (-30, 48, 2), (-9, 34, 5), 30), cam(3, (-30, 48, 2), (-9, 38, 7), 30), cam(7.8, (-32, 50, 2), (-9, 37, 16), 26)],
    "czy_to_do_mnie": [cam(0, (-2, 56, 44), (0, 4, 27), 35), cam(5, (-2, 56, 44), (0, 4, 27), 35), cam(11, (0, 54, 42), (3, 4, 26), 42)],
    "pusta_szosa": [cam(0, (-32, -22, 13), (3, 2, 17), 25)],
    "wrocil": [cam(0, (-50, -44, 13), (0, -2, 23), 26), cam(7.8, (-53, -47, 13), (0, -2, 23), 26)],
    "udalo_sie": [cam(0, (-2, -15, 26), (12, 0, 25.5), 46), cam(7.8, (0, -13, 26), (12, 0, 25.5), 46)],
    "teraz_ja": [cam(0, (-6, 50, 9), (1, -2, 20), 25)],
    "male_czesc": [cam(0, (-3, 36, 37), (2, -2, 25), 40), cam(6, (-3, 36, 37), (2, -2, 25), 40), cam(15, (-2, 31, 35), (2, -2, 25), 42)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
