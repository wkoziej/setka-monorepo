# ABOUTME: The shots of the film "O jedno koło": a race that the hero gives away to push his broken rival.
# ABOUTME: Each function builds one shot; last = its last frame. The race goes to +x, the camera looks to +y.
import numpy as np

import scena as z  # opens the way to the library
import basetla
import blaszak
import brama
import forma as f
import gitary
import kit as k
import kociol
import kolos
import kolyska
import lutnie
import misa
import nosiciel
import piechur
import ruch as r
import swiat_przepasc
import swiat_rownina
import wspolne as w
import zamiatacz

beat = z.beat
NEAR, FAR = -3.0, 4.5  # the lanes of the hero and of the rival
START, FINISH = -21.0, 15.0
NOSE, TAIL = 5.5, 4.6  # the hero, from his root to his ends
K_NOSE, K_TAIL = 2.5, 1.9  # the rival
TOUCH = NOSE + K_TAIL - 1.6  # from the hero to the rival that he pushes
BROKEN = -3.0  # here the rival stops
SKID = 78.0  # turn of the broken rival: his crank looks to the camera; 116 is straight ahead
CUP = (21.5, 10.0, 0.0)
WHEEL = 0.41
SPEED = 0.3  # metres in a frame, on the plain


def deck():
    swiat_przepasc.figure()
    swiat_przepasc.mood()
    k.lamp("face", (0, -45, 24), (0, 0, 4), 30000, "#FFE2BC", 14)


def line(x, name, poles=True):
    """A chequered line over both lanes, with two flags."""
    ivory = k.paint(f"{name}_ivory", ["#B8A888", "#E2D6B8", "#F4ECD8"], rough=0.7)
    dark = k.paint(f"{name}_dark", ["#141014", "#241C20", "#3A3034"], rough=0.7)
    tile = 0.9
    for q, mat in enumerate((ivory, dark)):
        cells = [
            f.box((tile, tile, 0.05), (x + (i - 0.5) * tile, -7.2 + j * tile, 0.12))
            for i in range(2)
            for j in range(18)
            if (i + j) % 2 == q
        ]
        k.add(f"{name}_{q}", f.gather(cells), mat)
    for i, y in enumerate((9.5,) if poles else ()):
        k.add(f"{name}_pole_{i}", f.tube([(x, y, 0, 0.14), (x, y, 11.5, 0.1)]), dark)
        for q, mat in enumerate((ivory, dark)):
            cells = [
                f.box((0.75, 0.06, 0.75), (x + 0.5 + a * 0.75, y, 8.6 + b * 0.75))
                for a in range(5)
                for b in range(4)
                if (a + b) % 2 == q
            ]
            k.add(f"{name}_flag_{i}_{q}", f.gather(cells), mat)


def cup():
    return z.put(misa, CUP, 0.42, 20)


def finish():
    line(FINISH, "finish")
    cup()


def rival(last, way, crank=None, side=FAR, turn=None):
    """The boiler on wheels at x = way(frame). crank(frame): its angle; without it the crank follows the way."""
    root = z.put(kociol, (way(1), side, 0), 1.0, 116)
    k.act(root, last, loc=lambda i: (way(i), side, 0), rot=turn)
    for i in range(4):
        z.move_part(
            f"kociol_kolo_{i}", last, rot=lambda i: (np.degrees(way(i) / WHEEL), 0, 0)
        )
    spin = crank or (lambda i: 60 * way(i))
    z.move_part("kociol_korba", last, rot=lambda i: (0, spin(i), 0))
    return root


def broken(last):
    """The rival stands where he broke down."""
    return rival(
        last, lambda i: BROKEN, crank=lambda i: 0.0, turn=lambda i: (0, 0, SKID)
    )


def bow_to(root, last, power, angle, target):
    """The figure looks half way to the target (x, y) and bows to it. power(frame): 0 = upright, 1 = deepest."""
    x, y = target[0] - root.location.x, target[1] - root.location.y
    turn = float(np.clip(np.degrees(np.arctan2(x, -y)), -60, 60))
    k.act(root, last, rot=lambda i: (angle * power(i), 0, turn))


def hero(last, way, side=NEAR):
    return w.rider(last, way, side)


def puffs(last, at, place, count=9, seed=2):
    """Smoke that leaves a broken machine from the frame `at`."""
    rng = np.random.default_rng(seed)
    grey, ball = k.haze("smoke", "#5A5458"), f.ball(1.0, steps=24, sides=24)
    for j in range(count):
        born, way = at + 9 * j, rng.uniform((-0.8, -0.6, 4), (1.4, 0.6, 6))
        o = k.add(f"smoke_{j}", ball, grey)
        o.visible_shadow = False
        age = lambda i, t=born: min(max((i - t) / 100, 0.0), 1.0)
        k.act(o, last, loc=lambda i, d=way, age=age: tuple(np.array(place(i)) + d * age(i)), size=lambda i, age=age: 0.001 + 1.9 * np.sqrt(age(i)))  # fmt: skip
        k.move(
            o,
            "color",
            lambda i, age=age: (1, 1, 1, 0.75 * (1 - age(i)) * (age(i) > 0)),
            None,
            last,
        )


CLOSE = (
    (CUP[0] - 1.0, CUP[1] - 11.0, 5.4),
    (CUP[0], CUP[1], 5.2),
)  # the first and the last picture


def between(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def puchar(last):
    deck()
    finish()
    z.put(kolyska, (FINISH + 2, 13, 13), 1.0)
    z.put(brama, (START - 4, 11, 0), 0.9, 15)
    rival(last, lambda i: START - 9 + 9 * z.go(i, 8, 13), side=FAR)
    hero(last, lambda i: START - 12 + 9 * z.go(i, 8, 14))
    t = lambda i: r.ease(i, 20, last - 25)
    z.camera(last, lambda i: between(CLOSE[0], (12, -46, 15), t(i)), lambda i: between(CLOSE[1], (0, 4, 4.5), t(i)), 34)  # fmt: skip
    return z.LOOK


def start(last):
    deck()
    line(START + 6.5, "start", poles=False)
    z.put(brama, (START - 4, 11, 0), 0.9, 15)
    z.put(kolos, (START + 13, 11, 0), 1.35, -8)
    swings = lambda i: (
        55 * z.bump(i, 2, 3, 3.3, 4)
        + 95 * z.bump(i, 5, 6, 6.3, 7)
        + 150 * z.bump(i, 8, 9.5, 11.6, 12)
    )
    z.move_part("kolos_ramie_p", last, rot=lambda i: (0, -swings(i), 0))
    z.move_part("kolos_tulow", last, rot=lambda i: (0, 0.06 * swings(i), 0))
    rush = lambda i, t, v: v * max(i - beat(t), 0) ** 1.6
    shake = lambda i, n: 0.12 * r.wave(i, 8, n) * z.bump(i, 5, 9, 12, 13)
    rival(last, lambda i: START + 3 + shake(i, 3) + rush(i, 12, 0.0165))
    hero(last, lambda i: START + shake(i, 0) + rush(i, 12.4, 0.0165))
    go = lambda i: z.go(i, 0, 9)
    z.camera(last, lambda i: (-5 + 4 * z.go(i, 11.5, 16), -34 + 6 * go(i), 9), lambda i: (-14 + 6 * z.go(i, 11.5, 16), 4, 5.2), 34)  # fmt: skip
    return z.LOOK


def plain(last, *crowd):
    """The race on the plain: the ground and the crowd run to -x. crowd: (module, x, y, size, turn)."""
    far = swiat_rownina.figure()
    swiat_rownina.mood(scroll=(-SPEED * r.LOOP, 0))
    k.act(far, last, loc=lambda i: (30 - SPEED * i, 0, 0))
    for module, x, y, size, turn in crowd:
        root = z.put(module, (x, y, 0), size, turn)
        k.act(root, last, loc=lambda i, x=x, y=y: (x - SPEED * i, y, 0))


def dust(last, way, side):
    """The road takes the dust of the wheels to the back."""
    haze, ball = k.haze(f"dust_{side}", "#C9A27C"), f.ball(1.0, steps=24, sides=24)
    rng = np.random.default_rng(int(side * 10) + 90)
    for j, born in enumerate(range(-50, last, 7)):
        o = k.add(f"dust_{side}_{j}", ball, haze)
        o.visible_shadow = False
        y, up, size = rng.uniform((-0.5, 0.6, 0.7), (0.5, 1.6, 1.5))
        age = lambda i, t=born: min(max((i - t) / 50, 0.0), 1.0)
        k.act(o, last, loc=lambda i, t=born, y=y, up=up, age=age: (way(max(t, 1)) - 3 - 0.6 * SPEED * max(i - t, 0), side + y, 0.4 + up * age(i)), size=lambda i, n=size, age=age: 0.001 + n * np.sqrt(age(i)))  # fmt: skip
        k.move(
            o,
            "color",
            lambda i, age=age: (1, 1, 1, 0.45 * (1 - age(i)) * (age(i) > 0)),
            None,
            last,
        )


def fast_rider(last, way):
    """The hero whose wheels turn with the road that runs below him."""
    root = w.rider(last, lambda i: way(i) + SPEED * i, NEAR)
    root.animation_data_clear()
    k.act(root, last, loc=lambda i: (way(i), NEAR, 0.05 * abs(r.wave(i, 6))))
    dust(last, way, NEAR)


def fast_rival(last, way):
    root = rival(last, lambda i: way(i) + SPEED * i, crank=lambda i: 24.0 * i)
    root.animation_data_clear()
    k.act(root, last, loc=lambda i: (way(i), FAR, 0.12 * abs(r.wave(i, 8))))
    z.move_part(
        "kociol_komin", last, rot=lambda i: (5 * r.wave(i, 8), 4 * r.wave(i, 8, 5), 0)
    )
    dust(last, way, FAR)


def przewaga(last):
    plain(last, (gitary, 28, 15, 1.2, 0), (piechur, 44, 14, 1.3, 20))
    fast_rival(last, lambda i: z.beats(i, (0, 2.5), (3, 3.0), (9, 6.5), (12, 7.5)))
    fast_rider(last, lambda i: z.beats(i, (0, -2), (4, -1.5), (10, -5), (12, -5.5)))
    z.camera(last, lambda i: (1 + 1.5 * z.go(i, 2, 10), -27, 4.5), lambda i: (0.5 + 1.0 * z.go(i, 2, 10), 0, 4.6), 32)  # fmt: skip
    return z.LOOK


def poscig(last):
    plain(last, (lutnie, 26, 15, 1.2, 0), (nosiciel, 62, 14, 1.2, 10))
    fast_rival(last, lambda i: z.beats(i, (0, 8), (6, 3), (12, -5), (16, -8)))
    fast_rider(last, lambda i: z.beats(i, (0, -7), (6, -1), (12, 5), (16, 6.5)))
    k.move(k.obj("gaze"), "rotation_euler", lambda i: (0, 0, np.radians(70 * z.bump(i, 5.5, 6.5, 8.5, 9.5))), None, last)  # fmt: skip
    z.camera(
        last, lambda i: (0.5, -31 + 6 * z.go(i, 0, 12), 5), lambda i: (0.5, 0, 4.6), 32
    )
    return z.LOOK


def zaciecie(last):
    deck()
    z.put(blaszak, (BROKEN + 10, 11, 0), 1.2, 10)
    way = lambda i: z.beats(
        i,
        (-3, -27.0),
        (4, -12.0),
        (7, -7.5),
        (10, BROKEN - 0.8),
        (12, BROKEN),
        (16, BROKEN),
    )
    turns = [(-1, 0), (1, 360), (3, 720), (5, 960), (6, 935), (7.5, 1060), (8.5, 1040), (10, 1100), (11, 1088), (12, 1103), (13, 1103)]  # fmt: skip
    rival(
        last,
        way,
        crank=lambda i: z.beats(i, *turns),
        turn=lambda i: (0, 0, 116 + (SKID - 116) * z.go(i, 7.5, 11.5)),
    )
    jerk = lambda i: sum(
        z.bump(i, b, b + 0.2, b + 0.3, b + 1) for b in (5, 7.5, 10, 12)
    )
    z.move_part(
        "kociol_komin", last, rot=lambda i: (0, 26 * jerk(i) + 12 * z.go(i, 12, 13), 0)
    )
    hero(last, lambda i: -17 + 0.02 * i + 0.00118 * i * i)
    puffs(last, beat(10), lambda i: (way(i), FAR, 6.4), 12)
    z.move_part("blaszak_glowa", last, rot=lambda i: (0, 0, -35 * z.go(i, 12.5, 13.5)))
    near = lambda i: z.go(i, 3, 11)
    z.camera(last, lambda i: (way(i) + 1.5, -30 + 15 * near(i), 5.5), lambda i: (way(i) + 1.0, FAR, 4.6 - 0.6 * near(i)), 34)  # fmt: skip
    return z.LOOK


STOP = FINISH - NOSE - 0.9  # one turn of the wheel before the line


def prawie(last):
    deck()
    finish()
    z.put(kolyska, (FINISH + 2, 13, 13), 1.0)
    z.put(zamiatacz, (FINISH - 14, 13, 0), 1.1, 10)
    broken(last)
    puffs(last, 1 - 90, lambda i: (BROKEN, FAR, 6.4), 34)
    way = lambda i: z.beats(i, (-2, -14.0), (4, 0.0), (9, STOP), (20, STOP))
    hero(last, way)
    z.look_back(last, lambda i: z.go(i, 10.5, 12))
    wide = lambda i: z.go(i, 11, 16)
    z.camera(last, lambda i: between((way(i) + 4, -24, 5), (6, -36, 7.5), wide(i)), lambda i: between((way(i) + 4, 0, 4.6), (6, 2, 4.8), wide(i)), 32)  # fmt: skip
    return z.LOOK


BACK = BROKEN - 15.0


def wstecz(last):
    deck()
    finish()
    z.put(kolyska, (FINISH + 2, 13, 13), 1.0)
    broken(last)
    way = lambda i: z.beats(
        i,
        (0, STOP),
        (0.5, STOP),
        (2.5, STOP - 1.2),
        (12, BROKEN - 4),
        (17, BACK),
        (20, BACK),
    )
    hero(last, way)
    z.look_back(last, lambda i: 1 - z.go(i, 15, 17))
    puffs(last, 1 - 90, lambda i: (BROKEN, FAR, 6.4), 34)
    follow = lambda i: z.beats(i, (0, 11.0), (4, 11.0), (13, 0.0), (18, -8.0))
    z.camera(last, lambda i: (follow(i), -20 - 12 * z.go(i, 5, 14), 3.6 + 2.5 * z.go(i, 5, 14)), lambda i: (follow(i), 0, 3.6 + 0.9 * z.go(i, 5, 14)), 32)  # fmt: skip
    return z.LOOK


def za_nim(last):
    deck()
    z.put(nosiciel, (BROKEN - 9, 13, 0), 1.1, 10)
    root = z.put(blaszak, (BROKEN + 6, 13, 0), 1.1, -10)
    root.name = "watcher"
    push = BROKEN - TOUCH
    path = [(0, (BACK, NEAR)), (1, (BACK, NEAR)), (9, (BACK + 5.5, FAR)), (12, (push - 0.6, FAR)), (13, (push, FAR)), (16, (push, FAR))]  # fmt: skip
    x = lambda i: z.beats(i, *[(b, p[0]) for b, p in path])
    y = lambda i: NEAR + (FAR - NEAR) * r.ease(x(i), BACK + 0.2, BACK + 6.0)
    place = lambda i: (x(i), y(i))
    slope = lambda i: np.degrees(np.arctan2(NEAR + (FAR - NEAR) * r.ease(x(i) + 0.1, BACK + 0.2, BACK + 6.0) - y(i), 0.1))  # fmt: skip
    z.driver(last, place, lambda i: 0.62 * slope(i))
    nudge = lambda i: 0.45 * z.bump(i, 13, 13.3, 13.6, 14.4)
    rival(
        last,
        lambda i: BROKEN + nudge(i),
        crank=lambda i: 0.0,
        turn=lambda i: (0, 0, SKID + (116 - SKID) * z.go(i, 12.6, 14)),
    )
    z.move_part("nosiciel_jezdziec", last, rot=lambda i: (14 * z.go(i, 6, 9), 0, 0))
    puffs(last, 1 - 90, lambda i: (BROKEN, FAR, 6.4), 30)
    down = lambda i: z.go(i, 3, 13)
    z.camera(last, lambda i: between((-9, -26, 25), (-7, -27, 7), down(i)), lambda i: between((-9, 1, 1), (-6, FAR, 4), down(i)), 34)  # fmt: skip
    return z.LOOK


def pchaj(last):
    deck()
    z.put(basetla, (BROKEN + 13, 14, 0), 1.2, -8)
    z.put(piechur, (BROKEN + 1, 13, 0), 1.2, 10)
    roll = lambda i: BROKEN + z.beats(i, (1, 0.0), (2, 0.5), (3, 0.0), (5, 0.0), (6, 1.1), (7, 0.3), (8.4, 0.3), (16, 9.0))  # fmt: skip
    rival(last, roll, crank=lambda i: 0.0)
    push = lambda i: 0.0 - 0.9 * z.bump(i, 0, 0.7, 0.9, 1.4) - 1.2 * z.bump(i, 3, 4.2, 4.6, 5.2) - 1.6 * z.bump(i, 6.6, 7.6, 7.9, 8.5)  # fmt: skip
    hero(last, lambda i: roll(i) - TOUCH + push(i), FAR)
    z.move_part("basetla_korpus", last, rot=lambda i: (12 * z.bump(i, 9, 10, 11, 12) + 12 * z.bump(i, 12.5, 13.5, 14.5, 15.5), 0, 0))  # fmt: skip
    puffs(last, beat(5), lambda i: (roll(i), FAR, 6.4), 20)
    wide = lambda i: z.go(i, 8, 14)
    # the camera stands still until he really moves, so each small push is visible
    eye = lambda i: BROKEN - 3.2 + (roll(i) - BROKEN) * z.go(i, 8.5, 12) + 1.5 * wide(i)
    z.camera(last, lambda i: (eye(i), -13 - 13 * wide(i), 2.6 + 2.4 * wide(i)), lambda i: (eye(i), FAR, 3.2 + 1.4 * wide(i)), 32)  # fmt: skip
    return z.LOOK


def meta(last):
    deck()
    finish()
    z.put(kolyska, (FINISH + 2, 14, 13), 1.0)
    z.put(zamiatacz, (FINISH - 9, 13, 0), 1.1, 15)
    way = lambda i: z.beats(
        i, (-3, FINISH - 13.0), (16, FINISH + 8.5), (18, FINISH + 9)
    )
    rival(last, way, crank=lambda i: 0.0)
    hero(last, lambda i: way(i) - TOUCH, FAR)
    z.move_part("zamiatacz_miotla", last, rot=lambda i: (0, 28 * z.bump(i, 7, 8, 9, 10) + 28 * z.bump(i, 10, 11, 12, 13), 0))  # fmt: skip
    puffs(last, 1 - 90, lambda i: (way(i), FAR, 6.4), 30)
    z.camera(last, lambda i: (FINISH, -31, 7.5), lambda i: (FINISH, 4, 4.6), 32)
    return z.LOOK


HOST = (-0.5, -5.0)  # the hero in the middle of the crowd


def uklon(last):
    deck()
    cup()
    hero(last, lambda i: HOST[0], HOST[1])
    root = z.put(kociol, (10.5, -2, 0), 1.0, 0)
    bow_to(root, last, lambda i: z.go(i, 12, 13.5), 22, HOST)
    wave = [
        (zamiatacz, -9.5, 6, 1.0, 2),
        (blaszak, 9.5, 8, 1.1, 3.5),
        (piechur, -16.5, 8, 1.1, 5),
        (nosiciel, 16.5, 10, 1.1, 6.5),
        (kolos, 0.5, 9, 1.35, 8),
        (gitary, -9, 13, 1.1, 10),
        (basetla, 10.5, 14.5, 1.1, 11),
    ]
    for module, x, y, size, at in wave:
        root = z.put(module, (x, y, 0), size)
        bow_to(root, last, lambda i, t=at: z.go(i, t, t + 1.4), 30, HOST)
    z.look_back(last, lambda i: z.bump(i, 8, 9.5, 12, 13.5))
    a = lambda i: np.radians(-22 + 22 * z.go(i, 0, 4))
    z.camera(
        last,
        lambda i: (36 * np.sin(a(i)), -5 - 36 * np.cos(a(i)), 8.5),
        lambda i: (0, 0, 5.2),
        34,
    )
    return z.LOOK


def nagroda(last):
    deck()
    finish()
    z.put(kolyska, (FINISH + 2, 13, 13), 1.0)
    x, y, _ = CUP
    hero(last, lambda i: x - 9.5, y - 4)
    root = z.put(kociol, (x + 8.4, y - 2, 0), 1.0, -40)
    z.bow(root, last, lambda i: z.bump(i, 1, 2.2, 3.4, 4.6), 18)
    t = lambda i: r.ease(i, beat(5), last)
    z.camera(last, lambda i: between((x - 2, y - 32, 7), CLOSE[0], t(i)), lambda i: between((x - 1.5, y, 4.4), CLOSE[1], t(i)), 34)  # fmt: skip
    return z.LOOK
