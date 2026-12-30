# ABOUTME: The shots of the film "Na zdrowie!": the hero brings a plant to a huge skull of stone, and the skull must sneeze.
# ABOUTME: Night at the wall; the hero moves along x, the skull looks to the camera and a little to the left.
import numpy as np

import scena as z  # opens the way to the library
import banka
import czaszka
import forma as f
import glowica
import kadz
import kit as k
import muszla
import ruch as r
import sadzonka
import swiat_sciana
import wspolne as w

beat = z.beat
SKULL, BIG, TURN = (3.5, 10.0, 0.0), 1.35, -20.0
POT = 1.25  # size of the plant
PUSH = 5.3  # from the hero to the pot that he pushes
START, GIFT, NEAR = (
    -22.0,
    -8.0,
    -3.2,
)  # x of the plant: at the pot, before the skull, below the nose
HERO_GIFT, HERO_NEAR = GIFT - PUSH, NEAR - PUSH
LEAF = (
    np.array((0.02, -0.3, 5.18)) * POT
)  # the picture of the beginning and of the end, from the plant


def close(x):
    """The first and the last picture: the leaf of the plant at x, before its own glass disc."""
    aim = LEAF + (x - 0.09, 0, 0)
    return tuple(aim + (-0.04, -0.95, 0.08)), tuple(aim)


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def night(last, wind=lambda i: 0.0):
    """The wall in the moonlight. wind(frame): 1 = to the nose of the skull, -1 and less = away from it."""
    swiat_sciana.figure()
    swiat_sciana.mood(light=0.2)
    k.lamp("moon", (34, -14, 40), (0, 6, 5), 52000, "#8FB6E8", 9)

    k.lamp("rim", (-52, 12, 26), (-6, 2, 5), 30000, "#5E8CC8", 8)
    k.lamp("face", (-10, -34, 10), (0, 6, 7), 5200, "#FFE0B8", 8)
    z.put(kadz, (-32, 9, 0), 1.0, 8)
    lantern = z.put(banka, (-17, 7, 7.0), 1.35)
    k.act(k.obj("banka_wahadlo"), last, rot=lambda i: (2 * r.wave(i, 1), -13 * wind(i - 5), 0))  # fmt: skip
    k.lamp("lantern", (-17, 5.5, 9.5), (-17, 0, 0), 1500, "#FFCB80", 2)
    z.put(glowica, (19, 6, 0), 1.35, -15)
    k.act(k.obj("glowica_wahadlo"), last, rot=lambda i: (0, 2 * r.wave(i, 1) - 9 * wind(i - 8), 0))  # fmt: skip
    return lantern


def sink(lean):
    """When the skull leans back, it goes down: the stones at its foot stay on the ground."""
    return 7.2 * np.sin(np.radians(min(lean, 0)))


def nostril(lean):
    """Where the nose of the skull ends at this lean."""
    a, b = np.radians(lean), np.radians(TURN)
    x, y, h = -0.45, -4.7, 3.9
    y, h = y * np.cos(a) - h * np.sin(a), y * np.sin(a) + h * np.cos(a)
    way = np.array((x * np.cos(b) - y * np.sin(b), x * np.sin(b) + y * np.cos(b), h))
    return np.array(SKULL) + (0, 0, sink(lean)) + BIG * way


def skull(last, lean, eyes=lambda i: 0.0, wind=lambda i: 0.0, second=None, warm=lambda i: 0.0, tilt=lambda i: 0.0):  # fmt: skip
    """lean(frame): degrees; + to the plant, - back. eyes(frame): 1 = down to the plant.

    second(frame): the same for the other eye, if it moves alone. warm(frame): 1 = friendly light.
    tilt(frame): degrees; the head goes to its side."""
    root = z.put(czaszka, SKULL, BIG, TURN)
    mask = k.lamp("mask", (-15, -16, 13), (2, 5, 8), 9000, "#FFD8A8", 5)
    z.only(mask, [o for o in root.children_recursive if o.type == "MESH"])
    k.move(mask.data, "energy", lambda i: 9000 + 6000 * warm(i), None, last)
    k.act(
        root,
        last,
        loc=lambda i: (*SKULL[:2], sink(lean(i))),
        rot=lambda i: (lean(i), tilt(i), TURN),
    )
    for side, look in (("l", eyes), ("p", second or eyes)):
        z.move_part(f"czaszka_oko_{side}", last, rot=lambda i, look=look: (26 * look(i), 0, -24 * look(i)), loc=lambda i, look=look: (-0.2 * look(i), -0.08 * look(i), -0.22 * look(i)))  # fmt: skip
    z.move_part("czaszka_galezie", last, rot=lambda i: (0.7 * r.wave(i, 1) - 5 * wind(i - 4), 0, 0))  # fmt: skip
    return root


BLOWN = (-35, -45, -125, -40, -95, -125)  # degrees of the leaves in the full storm


def leaf(n, wind):
    """All leaves lie along the wind that blows away from the nose, whatever side they grow on."""
    return 34 * wind if wind > 0 else BLOWN[n] * min(-wind / 1.8, 1.0)


def plant(
    last, x, wind=lambda i: 0.0, droop=None, horns=lambda i: 0.0, sway=lambda i: 1.0
):
    """The plant at x(frame). wind: as in night(). droop(n, frame): 1 = the leaf n hangs down.

    sway(frame): 0 = the leaves are still, as in the first and the last picture."""
    root = z.put(sadzonka, (x(1), 0, 0), POT)
    k.act(root, last, loc=lambda i: (x(i), 0, 0))
    low = droop or (lambda n, i: 0.0)
    for n in range(6):
        side = -1 if n in (0, 3) else 1
        z.move_part(f"sadzonka_lisc_{n}", last, rot=lambda i, n=n, side=side: (0, 2.5 * sway(i) * r.wave(i, 1, 9 * n) + leaf(n, wind(i - 3 * (5 - n))) + 62 * side * low(n, i), 0))  # fmt: skip
    glow = k.lamp("moss", (0, 0, 0), (0, 0, 1), 420, "#C8E878", 0.8)
    glow.parent = root
    glow.location, glow.rotation_euler = (0.2, -2.3, 5.6), (np.radians(65), 0, 0)
    # a small shell lives in the pot; it comes up only when the storm is over
    shell = z.put(muszla, (0, 0, 0), 0.95, -30)
    shell.parent = root
    k.act(
        shell,
        last,
        size=lambda i: 0.95 * max(horns(i), 0.001),
        loc=lambda i: (-0.05, -1.3, 0.9 + 1.1 * horns(i)),
    )
    for side, late in (("l", 45), ("r", 80)):
        k.act(k.obj(f"muszla_rog_{side}"), last, size=lambda i, q=late: max(1.5 * horns(i - q), 0.001))  # fmt: skip
    return root


def hero(last, x, rear=lambda i: 0.0, gaze=None):
    """x(frame): his place. rear(frame): degrees; his front goes up."""
    root = w.rider(last, x, 0)
    root.animation_data_clear()
    # he turns round his back wheel
    axle = np.array((-3.0, 0.0, 1.2))

    def place(i):
        a = np.radians(-rear(i))
        turned = np.array((axle[0] * np.cos(a) + axle[2] * np.sin(a), 0, axle[2] * np.cos(a) - axle[0] * np.sin(a)))  # fmt: skip
        return tuple(np.array((x(i), 0, 0)) + axle - turned)

    k.act(root, last, loc=place, rot=lambda i: (0, -rear(i), 0))
    if gaze:
        k.act(k.obj("gaze"), last, rot=gaze)
    return root


def listek(last):
    night(last)
    z.move_part("kadz_oko", last, rot=lambda i: (0, 0, 24 * z.bump(i, 9, 10, 30, 31)))
    go = lambda i: z.beats(i, (0, 0.0), (15.2, 0.0), (22, 5.0))
    plant(last, lambda i: START + go(i), sway=lambda i: z.go(i, 1, 6))
    way = lambda i: START - PUSH + go(i) - 22 * (1 - z.go(i, 4, 14.6))
    hero(last, way)
    t = lambda i: z.go(i, 2, 13)
    a, b = close(START)
    z.camera(last, lambda i: mix(a, (START - 1, -29, 6.5), t(i)), lambda i: mix(b, (START - 2.5, 2, 5.4), t(i)), 38)  # fmt: skip
    return z.LOOK


def ogrod(last):
    night(last)
    go = lambda i: z.beats(i, (-1, START + 3), (20, GIFT), (26, GIFT))
    plant(last, go)
    hero(last, lambda i: go(i) - PUSH, gaze=lambda i: (0, -22 * z.go(i, 15, 18), 0))
    skull(last, lambda i: 0.0)
    t = lambda i: z.go(i, 0, 21)
    z.camera(last, lambda i: mix((-19, -36, 6), (-4.5, -42, 7.5), t(i)), lambda i: mix((-18, 2, 6.5), (-3.5, 4, 8.6), t(i)), 34)  # fmt: skip
    return z.LOOK


def patrzy(last):
    night(last)
    plant(last, lambda i: GIFT)
    hero(last, lambda i: HERO_GIFT, gaze=lambda i: (0, -24, 0))
    skull(last, lambda i: 14 * z.bump(i, 7, 10, 15.5, 16.5) - 3 * z.go(i, 15.5, 16.5), lambda i: z.go(i, 1, 2.2), second=lambda i: z.go(i, 4, 5.2))  # fmt: skip
    z.camera(last, lambda i: (-4.0, -30 + 4 * z.go(i, 10, 17), 7.5), lambda i: (-2.5, 4, 8.0), 38)  # fmt: skip
    return z.LOOK


def wdech(last):
    # a... aa... aaa... and nothing
    breath = lambda i: 0.75 * z.bump(i, 1, 3.5, 4.5, 6) + 1.0 * z.bump(i, 8, 11, 12, 13.5) + 1.3 * z.bump(i, 15, 20, 23, 25.5)  # fmt: skip
    night(last, breath)
    plant(last, lambda i: GIFT, breath)
    # the head shakes at the end of each breath
    tickle = lambda i: z.bump(i, 3, 3.6, 4.2, 4.8) + z.bump(i, 10.4, 11, 11.7, 12.3) + z.bump(i, 19, 20, 22.6, 23.6)  # fmt: skip
    back = lambda i: 0.4 * z.go(i, 9, 10) + 2.2 * z.go(i, 18, 21)
    hero(last, lambda i: HERO_GIFT - back(i), gaze=lambda i: (0, -24, 0))
    skull(last, lambda i: -3 - 13 * breath(i) + 1.5 * r.wave(i, 24) * tickle(i), lambda i: 1 - z.go(i, 18, 20) + z.go(i, 25, 26), breath)  # fmt: skip
    z.camera(last, lambda i: (-5, -43, 7.5), lambda i: (-4, 4, 8.8), 35)
    return z.LOOK


def blizej(last):
    night(last)
    go = lambda i: z.beats(i, (0, 0.0), (9, 0.0), (13, 1.6), (14, 1.6), (20, NEAR - GIFT), (30, NEAR - GIFT))  # fmt: skip
    plant(last, lambda i: GIFT + go(i))
    way = lambda i: HERO_GIFT - 2.6 * (1 - z.go(i, 5, 8.6)) + go(i)
    hero(last, way, gaze=lambda i: (0, -24 + 30 * z.bump(i, 2, 3, 4, 5), 40 * z.bump(i, 2, 3, 4, 5)))  # fmt: skip
    skull(last, lambda i: 11 * z.bump(i, 14, 19, 21, 23.5) - 3, lambda i: 1.0)
    z.camera(last, lambda i: (-7, -31, 4.6), lambda i: (-5.5, 3, 6.9), 36)
    return z.LOOK


BLOW = 6.0  # the beat of the sneeze


def seeds(last, at, lean):
    """Moss and dust that the sneeze throws to the left, out of the nose of the skull."""
    rng = np.random.default_rng(6)
    green = k.paint("seeds", ["#6C7C38", "#A8BC5C", "#DCE8A0"], rough=0.8)
    haze, ball = k.haze("breath", "#C8D4DC"), f.ball(1.0, steps=16, sides=16)
    for n in range(70):
        way = np.array((-rng.uniform(14, 34), rng.uniform(-9, 3), rng.uniform(-6, 6)))
        o = k.add(f"seed_{n}", ball, green)
        size, late = rng.uniform(0.06, 0.2), rng.uniform(0, 8)
        nose = nostril(lean(at + late))
        age = lambda i, q=late: max(i - at - q, 0) / 24
        k.act(o, last, loc=lambda i, d=way, a=age, nose=nose: tuple(np.maximum(nose + d * (1 - np.exp(-2.2 * a(i))) - (0, 0, 2.2 * a(i) ** 2), (-99, -99, 0.05))), size=lambda i, s=size, a=age: s if a(i) > 0 else 0.0001)  # fmt: skip
    for n in range(16):
        way = np.array((-rng.uniform(10, 26), rng.uniform(-7, 1), rng.uniform(-5, 4)))
        o = k.add(f"breath_{n}", ball, haze)
        o.visible_shadow = False
        nose = nostril(lean(at + n * 0.5))
        age = lambda i, q=n * 0.5: float(np.clip((i - at - q) / 48, 0, 1))
        k.act(o, last, loc=lambda i, d=way, a=age, nose=nose: tuple(nose + d * (1 - (1 - a(i)) ** 3)), size=lambda i, a=age: 0.001 + 2.6 * np.sqrt(a(i)))  # fmt: skip
        k.move(o, "color", lambda i, a=age: (1, 1, 1, 0.5 * (1 - a(i)) * (a(i) > 0)), None, last)  # fmt: skip


def a_psi(last):
    storm = lambda i: r.ease(i, beat(BLOW), beat(BLOW) + 5)
    calm = lambda i: z.go(i, BLOW + 2.5, BLOW + 7)
    wind = lambda i: 1.1 * z.go(i, 0.5, 4.5) * (1 - storm(i)) - 2.4 * storm(i) * (1 - calm(i))  # fmt: skip
    night(last, wind)
    plant(last, lambda i: NEAR, wind, lambda n, i: calm(i))
    lean = lambda i: -3 - 13 * z.go(i, 0.5, 4.5) * (1 - storm(i)) + 25 * storm(i) * (1 - calm(i)) + 0.7 * r.wave(i, 12) * z.bump(i, 3.5, 4.5, 5.5, 6) + 8 * z.go(i, 17, 23)  # fmt: skip
    skull(last, lean, lambda i: 1 - z.bump(i, 1, 3, BLOW, BLOW + 1), wind)
    fly = lambda i: z.beats(i, (BLOW + 0.2, 0.0), (BLOW + 9, 1.0))
    x = lambda i: HERO_NEAR - 15.5 * (1 - (1 - np.clip((i - beat(BLOW + 0.15)) / 130, 0, 1)) ** 2.6)  # fmt: skip
    rear = lambda i: 24 * z.bump(i, BLOW + 0.1, BLOW + 1, BLOW + 4.5, BLOW + 5.4) + 5 * r.ring_down(i, [(beat(BLOW + 5.4), 1)], 9)  # fmt: skip
    # he is dizzy; then he looks at the skull and at the plant
    dizzy = lambda i: 35 * r.ring_down(i, [(beat(BLOW + 6), 1)], 16, 0.6)
    hero(last, x, rear, lambda i: (0, -24 + 24 * fly(i) - 28 * z.go(i, 17, 19) + 14 * z.go(i, 23, 25), dizzy(i)))  # fmt: skip
    seeds(last, beat(BLOW) + 2, lean)
    shake = lambda i: 0.25 * r.ring_down(i, [(beat(BLOW), 1)], 10, 1.9)
    z.camera(last, lambda i: (-8, -46, 7.0 + shake(i)), lambda i: (-7.5, 4, 7.6 + shake(i)), 38)  # fmt: skip
    return z.LOOK


UP = (9, 11, 13, 14.5, 16, 17.5)  # the leaves stand up one after another
HERO_AFTER = HERO_NEAR - 8.0


def ocalala(last):
    night(last)
    droop = lambda n, i: 1 - r.pop(i, beat(UP[n]), 7) if i > beat(UP[n]) else 1.0
    plant(last, lambda i: NEAR, droop=droop, horns=lambda i: z.go(i, 17, 18.5))
    skull(
        last,
        lambda i: 5 + 9 * z.go(i, 1, 12) - 3 * z.go(i, 22, 25),
        lambda i: 1.0,
        warm=lambda i: z.go(i, 1, 14),
        tilt=lambda i: 5 * z.bump(i, 3, 10, 22, 26),
    )
    hero(last, lambda i: HERO_AFTER - 8 * (1 - z.go(i, 8, 18)), gaze=lambda i: (0, -14, 0))  # fmt: skip
    z.camera(last, lambda i: (-6 + 1.2 * z.go(i, 1, 20), -34 + 9 * z.go(i, 3, 20), 5.6), lambda i: (-5.5 + 1.8 * z.go(i, 1, 20), 3, 6.6), 38)  # fmt: skip
    return z.LOOK


def ostroznie(last):
    sniff = lambda i: 0.35 * z.bump(i, 2, 4, 5, 6.5)
    night(last, sniff)
    plant(last, lambda i: NEAR, lambda i: sniff(i) * (1 - z.go(i, 6, 7)), horns=lambda i: 1 - z.go(i, 3, 4), sway=lambda i: 1 - z.go(i, 12, 18))  # fmt: skip
    skull(last, lambda i: 11 - 8 * z.bump(i, 2, 4, 5, 6.5) + 1.5 * z.go(i, 6.5, 8), lambda i: 1.0, warm=lambda i: 1.0)  # fmt: skip
    hero(last, lambda i: HERO_AFTER - 7.5 * z.go(i, 3.6, 6.5), gaze=lambda i: (0, -14, 0))  # fmt: skip
    t = lambda i: z.go(i, 8, 19.5)
    a, b = close(NEAR)
    z.camera(last, lambda i: mix((-8.5, -37, 6.2), a, t(i)), lambda i: mix((-7.5, 3, 7.0), b, t(i)), 38)  # fmt: skip
    return z.LOOK
