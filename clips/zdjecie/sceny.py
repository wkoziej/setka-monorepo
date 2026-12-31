# ABOUTME: The film "Pamiątkowe zdjęcie": the snail cannot get a giant into one photo, so it sends him far away and puts him on its hand.
# ABOUTME: One timeline for all shots; metres of the world, the road runs to +y and the giant looks to the camera at -y.
import olbrzym as o  # opens the way to the library
import numpy as np
from mathutils import Vector

import blaszak
import chusta
import ciag
import fabula
import forma as f
import kit as k
import rozklad
import scena as z
import swiat_traba

T, track, steady = ciag.tick, ciag.track, ciag.steady
SIZE = 6.2  # the giant is 43 m high
FRONT = 28  # turns his body straight to the front
HOME, FAR = (0.0, 9.0, 0.1), (17.5, 95.0, 0.1)
LENS = 7.4  # height of the lens of the photo camera
WIDE = 28  # its focal length

# --- the giant: way to his front, feet, bow ---
BODY = steady((T(6, 3), 0), (T(7), -2.5), (T(7, 3), -5), (T(14, 4), -5), (T(15), 22), (T(15, 2), 24.5), (T(15, 4), 27), (T(40), 27))  # fmt: skip
LEFT = ciag.steps(0, (T(6, 3), T(7), -5), (T(14, 4), T(14, 4.5), 22), (T(15), T(15, 2), 27), high=2.4)  # fmt: skip
RIGHT = ciag.steps(0, (T(7), T(7, 3), -5), (T(14, 4), T(14, 4.5), 22), (T(15, 2), T(15, 4), 27), high=2.4)  # fmt: skip
# the walk away: ten metres in one bar
GO = steady((T(21), 0), (T(21, 3), 2.5), (T(25), 37.5))
GO_LEFT = ciag.steps(0, (T(21), T(21, 3), 5), (T(22), T(22, 3), 15), (T(23), T(23, 3), 25), (T(24), T(24, 3), 35), high=2.6)  # fmt: skip
GO_RIGHT = ciag.steps(0, (T(21, 3), T(22), 10), (T(22, 3), T(23), 20), (T(23, 3), T(24), 30), (T(24, 3), T(25), 40), high=2.6)  # fmt: skip
BOW = track((T(1), 0), (T(15, 3), 4), (T(16, 2), 52), (T(18, 4), 58), (T(19, 2), 58), (T(20, 2), 0))  # fmt: skip
LOW = track((T(1), 1.0), (T(6), 1.0), (T(15, 3), 1.0), (T(16, 2), 2.6), (T(19, 2), 2.6), (T(20, 2), 1.0))  # fmt: skip
# head: turn, down
HEAD = track((T(1), (0, 6)), (T(4), (0, 6)), (T(4, 3), (24, 0)), (T(5, 2), (-20, 0)), (T(6), (0, 14)), (T(13), (0, 10)), (T(16, 2), (0, -12)), (T(17), (0, -14)), (T(17, 3), (22, -14)), (T(18, 2), (-22, -14)), (T(19), (0, -10)), (T(20), (0, 10)), (T(29), (0, 0)))  # fmt: skip
# how high the arm of the pose is, from 0 to 1
POSE = track((T(1), 1), (T(6, 2), 1), (T(6, 4), 0.2), (T(7, 3), 0.2), (T(8), 1), (T(14, 4), 1), (T(15), 0), (T(29), 0), (T(30), 1), (T(47), 1))  # fmt: skip


# --- the photo camera on its three legs, and the snail: x, y, heading ---
STAND = track((T(9, 2), (-1.5, -34)), (T(11, 4), (-1.5, -52)))
RATTLE = track((T(9), 0), (T(9, 3), 1), (T(11, 2), 1), (T(11, 4), 0))
SNAIL = track(
    (T(1), (-8.5, -36)), (T(8, 2), (-8.5, -36)), (T(9), (-1.5, -41)), (T(9, 2), (-1.5, -41)), (T(11, 4), (-1.5, -59)), (T(12, 2), (-1.5, -59)), (T(13, 2), (-8.5, -53)),
    (T(17), (-8.5, -53)), (T(17, 2), (-8.8, -56)), (T(36, 2), (-8.8, -56)), (T(37, 2), (-7.5, -46)), (T(38, 2), (-1.1, -36.5)),
)  # fmt: skip
COURSE = track((T(1), 72), (T(8, 2), 72), (T(8, 4), -40), (T(9), -90), (T(12), -90), (T(13), 100), (T(13, 2), 78), (T(35, 3), 78), (T(36, 2), 78), (T(37, 2), 62), (T(38, 2), 0))  # fmt: skip
# head: up, turn to its left
LOOK = track((T(1), (26, 0)), (T(5), (26, 0)), (T(6), (30, 0)), (T(8), (30, 0)), (T(9), (0, 0)), (T(13), (24, 0)), (T(16), (34, 0)), (T(17), (42, 0)), (T(19), (34, 0)), (T(21), (10, 0)), (T(30), (4, 0)), (T(32), (4, 0)), (T(33), (-34, 0)), (T(33, 3), (-34, 0)), (T(34), (6, -40)), (T(34, 3), (6, -40)), (T(35), (22, 0)), (T(37), (0, 0)), (T(38, 2), (0, 0)), (T(39), (4, 0)))  # fmt: skip
RAISE = track((T(6), 0), (T(6, 2), 1), (T(7, 3), 1), (T(8), 0), (T(19), 0), (T(19, 2), 0.8), (T(20, 4), 0.8), (T(21), 0), (T(34), 0), (T(34, 2), 0.42), (T(35), 0.42), (T(35, 3), 0), (T(38, 2), 0), (T(38, 4), 0.62), (T(47), 0.62))  # fmt: skip
CLOTH = track((T(6), 0), (T(6, 2), 1), (T(7, 3), 1), (T(8), 0), (T(19), 0), (T(19, 2), 1), (T(20, 4), 1), (T(21), 0))  # fmt: skip
WAVE = track((T(6, 1.5), 0), (T(6, 2.5), 1), (T(7, 2), 1), (T(7, 3), 0), (T(19, 2), 0), (T(19, 3), 0.7), (T(20, 3), 0.7), (T(20, 4), 0))  # fmt: skip
HOP = track((T(35), 0), (T(35, 1.6), 1.5), (T(35, 2.2), 0))
# the red lamp blinks each beat, then the flash
BLINK = lambda i: float(
    (T(36) <= (i - 1) / 15 < T(41, 2.5)) and ((i - 1) / 15) % 1 < 0.5
)
FLASH = track((T(41, 2.8), 0), (T(41, 3), 1), (T(41, 3.6), 0.5), (T(41, 4.6), 0))


def glow(name, color, last=None, power=None):
    """A thing that shines by itself: the lamp, the flash, the paper of the photo."""
    n = k.shader(name)
    light = n("ShaderNodeEmission", {0: k.rgba(color), 1: 1.0})
    n.material.node_tree.links.new(light, n.material.node_tree.nodes.new("ShaderNodeOutputMaterial").inputs[0])  # fmt: skip
    if power:
        k.move(n.material.node_tree, f'nodes["{light.node.name}"].inputs[1].default_value', power, None, last)  # fmt: skip
    return n.material


def photo_camera(last, now):
    root = k.empty("film_stand")
    k.act(root, last, loc=now(lambda i: (*STAND(i), 0.1)), rot=now(lambda i: (RATTLE(i) * (6 + 2 * np.sin(i / 2.1)), 2.5 * RATTLE(i) * np.sin(i / 3.3), 0)))  # fmt: skip
    teal = k.paint("film_teal", ["#0C5C60", "#1C9C9C", "#5CD0C4"], scale=0.7, wrinkles=0.4, rough=0.5)  # fmt: skip
    dark = k.paint("film_dark", ["#0A0A0C", "#1C1C20", "#34343A"], scale=0.8, wrinkles=0.3, rough=0.4)  # fmt: skip
    wood = k.paint("film_wood", ["#5C3416", "#A06430", "#D0985C"], scale=0.8, wrinkles=0.8, rough=0.8)  # fmt: skip
    body = [f.box((3.2, 1.8, 2.2), (0, -0.6, LENS)), f.box((1.2, 1.2, 0.6), (0, -0.6, LENS + 1.35))]  # fmt: skip
    k.add("film_body", f.gather(body), teal, root)
    tube = [f.tube([(0, 0.2, LENS, 0.85), (0, 1.5, LENS, 0.85)], 10, 28), f.tube([(0, 1.3, LENS, 1.0), (0, 1.7, LENS, 1.0)], 10, 28)]  # fmt: skip
    k.add("film_lens", f.gather(tube), dark, root)
    legs = [f.tube([(0.5 * x, -0.6 + 0.4 * y, LENS - 1, 0.17), (2.1 * x, -0.6 + 2.2 * y, 0, 0.12)], 10, 12) for x, y in ((-1, 0.6), (1, 0.6), (0, -1))]  # fmt: skip
    k.add("film_legs", f.gather(legs), wood, root)
    lamp = glow("film_lamp", "#FF2010", last, now(lambda i: 0.12 + 3 * BLINK(i)))
    k.add("film_lamp", f.ball(0.32, (1.15, 0.45, LENS + 0.75), 10, 14), lamp, root)
    bulb = glow("film_flash", "#FFFFFF", last, now(lambda i: 0.5 + 30 * FLASH(i)))
    k.add("film_flash", f.box((0.9, 0.3, 0.45), (0, 0.1, LENS + 1.4)), bulb, root)
    burst = k.add("film_burst", f.ball(1.0, (0, 0, 0), 16, 24), glow("film_light", "#FFFFFF"), root, (0, 0.3, LENS + 1.4))  # fmt: skip
    k.act(burst, last, size=now(lambda i: 0.001 + 14 * FLASH(i) ** 2))


def giant(last, now, shot):
    first = now(lambda i: i)(1)
    if first >= rozklad.beat(T(28)):
        base, heading, body, feet = FAR, -98, (lambda i: 0.0), {}
    elif first >= rozklad.beat(T(21)):
        base, heading, body, feet = (0.0, -22.0, 0.1), 90, now(GO), {"l": now(GO_LEFT), "p": now(GO_RIGHT)}  # fmt: skip
    else:
        base, heading, body, feet = HOME, -90, now(BODY), {"l": now(LEFT), "p": now(RIGHT)}  # fmt: skip
    o.giant(blaszak, last, base, heading, SIZE, body, feet, now(LOW))
    z.move_part("blaszak_tulow", last, rot=now(lambda i: (BOW(i), 0, FRONT)))
    z.move_part("blaszak_glowa", last, rot=now(lambda i: (HEAD(i)[1], 0, HEAD(i)[0])))
    z.move_part("blaszak_ramie_l", last, rot=now(lambda i: (0, 135 * POSE(i), 0)))
    z.move_part("blaszak_ramie_p", last, rot=now(lambda i: (-BOW(i) * 0.7, -35 * POSE(i), 0)))  # fmt: skip


def snail(last, now):
    hero = z.driver(last, now(SNAIL), now(COURSE))
    hero.animation_data_clear()
    k.act(hero, last, loc=now(lambda i: (*SNAIL(i), 0.1 + HOP(i))), rot=now(lambda i: (0, 0, COURSE(i))))  # fmt: skip
    z.move_part("gaze", last, rot=now(lambda i: (0, -LOOK(i)[0], LOOK(i)[1])))
    chusta.kerchief(last, now, RAISE, WAVE, size=CLOTH)


def finder(shot):
    """What the photo camera sees: black edges and white corners, or the white paper of the finished photo."""
    _, place, aim, lens = CAMERAS[shot][0]
    turn = (Vector(aim) - Vector(place)).to_track_quat("-Z", "Y").to_euler()
    root = k.empty("film_finder", None, place, tuple(np.degrees(turn)))
    w = 18 / lens
    h = w * 9 / 16
    photo = shot == "zdjecie"
    side = 0.09 * h if photo else 0.05 * h
    low = 0.3 * h if photo else side
    bars = [
        f.box((2 * w, 2 * side, 0.001), (0, h, -1)), f.box((2 * w, 2 * low, 0.001), (0, -h, -1)),
        f.box((2 * side, 2 * h, 0.001), (-w, 0, -1)), f.box((2 * side, 2 * h, 0.001), (w, 0, -1)),
    ]  # fmt: skip
    k.add("film_edge", f.gather(bars), glow("film_paper", "#F2EEE2" if photo else "#050505"), root)  # fmt: skip
    if not photo:
        a, b, long, thin = 0.8 * w, 0.76 * h, 0.16 * h, 0.018 * h
        marks = [form for x in (-1, 1) for y in (-1, 1) for form in (f.box((long, thin, 0.001), (x * (a - long / 2), y * b, -0.99)), f.box((thin, long, 0.001), (x * a, y * (b - long / 2), -0.99)))]  # fmt: skip
        k.add("film_marks", f.gather(marks), glow("film_white", "#FFFFFF"), root)


FINDER = ("same_nogi", "do_pasa", "bez_glowy", "wielka_twarz", "cala_postac", "zdjecie")


def stage(last, now, shot):
    swiat_traba.figure()
    swiat_traba.mood()
    z.move_part("swiat_traba_lej", last, rot=now(lambda i: (0, 0, i / 7)))
    giant(last, now, shot)
    snail(last, now)
    photo_camera(last, now)
    if shot in FINDER:
        finder(shot)
        for part in (
            "body",
            "lens",
            "legs",
            "lamp",
            "flash",
            "burst",
        ):  # it cannot see itself
            thing = k.obj(f"film_{part}")
            thing.hide_render = thing.hide_viewport = True
    if now(lambda i: i)(1) >= rozklad.beat(
        T(28)
    ):  # this lamp of the world hangs just above him now
        k.obj("far").hide_render = True
        k.lamp("distant", (-20, 40, 44), (17, 95, 24), 90000, "#FFE8C8", 14)
    k.lamp("hero", (-30, -70, 30), (-4, -44, 4), 26000, "#FFE8C8", 9)
    k.lamp("giant", (-40, -50, 50), (0, 6, 24), 60000, "#FFE0B8", 14)
    return z.LOOK


# the lens before and after the way back
OLD, STILL = (-1.5, -32.2, LENS + 0.1), (-1.5, -50.2, LENS + 0.1)
CAMERAS = {
    "model_pozuje": [(0, (-46, -56, 9), (-2, -8, 16), 24), (12, (-43, -53, 9), (-2, -8, 16), 24)],
    "same_nogi": [(0, OLD, (0, 9, 7), 35)],
    "cofnij_sie": [(0, (-22, -48, 5), (-1, -8, 13), 22)],
    "do_pasa": [(0, OLD, (0, 14, 9), 35)],
    "ciagnie_aparat": [(0, (13, -54, 6), (-1.5, -38, 5), 28), (12, (13, -66, 6), (-1.5, -54, 5), 28)],
    "bez_glowy": [(0, STILL, (0, 14, 10), 35)],
    "co_tam_masz": [(0, (-44, -68, 8), (-3, -38, 17), 24)],
    "wielka_twarz": [(0, STILL, (0, -34.5, 26), 38)],
    "idz_tam": [(0, (-20, -70, 8), (-2, -36, 15), 22)],
    "odchodzi": [(0, (-14, -72, 9), (0, -10, 14), 24)],
    "daleko": [(0, (-15, -72, 8), (0, -30, 7), 30)],
    "cala_postac": [(0, STILL, (17.5, 95, 14), WIDE)],
    "za_maly": [(0, (-3.6, -44, 6.6), (-8.6, -55, 5), 40)],
    "pomysl": [(0, (-1.5, -45, 5.5), (-8.2, -55, 5.6), 36)],
    "czerwona_lampka": [(0, (2.6, -44.5, 8), (-1.5, -52, 6.8), 45)],
    "przed_obiektyw": [(0, (16, -56, 7), (-3, -46, 5), 28)],
    "dziwny_gest": [(0, (9, -50, 5.4), (-0.8, -36.5, 5.4), 34)],
    "blysk": [(0, (5, -39, 6), (-1.5, -52, 6.5), 40)],
    "zdjecie": [(0, STILL, (4.0, -5, 5.6), WIDE)],
}  # fmt: skip

globals().update(o.shots(fabula.SHOTS, stage, CAMERAS, jumps=fabula.JUMPS))
