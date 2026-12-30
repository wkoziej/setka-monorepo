# ABOUTME: The shots of the film "Jeszcze kawałek": a small child and the heavy hero look for balance on a see-saw.
# ABOUTME: The board turns round y above the ball at x = 0, the camera looks to +y. Each function builds one shot.
import numpy as np

import scena as z  # opens the way to the library
import dziecko
import forma as f
import kit as k
import muszla
import ruch as r
import sadzonka
import swiat_gaj

beat = z.beat
BALL = 1.7  # radius of the support
LONG, DEEP, THICK = 36.0, 5.4, 0.6  # the board
AXIS = 2 * BALL + THICK / 2  # height of the axis of the board
DOWN = float(np.degrees(np.arcsin((AXIS - THICK / 2) / (LONG / 2))))  # the board touches the ground  # fmt: skip
FAR = -11.0  # x of the hero on the board at the beginning
EVEN = -3.0  # x of the hero when the board is level
SEAT = 14.6  # x of the child
KID = 0.85
STEP = 1.2  # so far the child goes from its place
PLANT = np.array((21.0, 9.0, 0.0))
CLOSE = (tuple(PLANT + (2.3, -6.6, 6.9)), tuple(PLANT + (2.4, 0, 6.6)))  # the first and the last picture  # fmt: skip


def mix(a, b, t):
    return tuple(np.array(a) * (1 - t) + np.array(b) * t)


def dawn():
    """A very early summer morning with a pink mist."""
    swiat_gaj.figure()
    swiat_gaj.mood(light=0.7)
    # no lamp hangs behind a head
    for n, up in ((0, 13), (1, 4), (2, 5), (3, 4), (4, 5), (5, 5)):
        k.obj(f"swiat_gaj_lampa_{n}").location.z += up
    k.sky(
        [(0, "#F0C0A8"), (0.1, "#DCA0A4"), (0.3, "#A888A8"), (0.7, "#5C5C84")],
        fill="#B49CB4",
        fill_strength=0.55,
    )
    k.ground(["#3C5C50", "#6C9880", "#A4C8AC"], "#F0C0A8", near=45, end=170, dunes=0.2, bump=0.06)  # fmt: skip
    k.lamp("sun", (-44, 10, 24), (0, 0, 4), 60000, "#FFD0A0", 5)
    k.lamp("front", (10, -46, 26), (0, 0, 4), 36000, "#FFE4D0", 12)
    z.put(sadzonka, tuple(PLANT), 1.5, 0)


def seesaw(last, angle):
    """angle(frame): degrees; more than 0 = the end of the child is low. Returns the board that carries the riders."""
    wood = k.paint("board", ["#6A3C1C", "#B87838", "#E8B870"], scale=0.6, wrinkles=0.8, rough=0.6, ribs=0.3, rib_rate=4)  # fmt: skip
    light = k.paint("board_marks", ["#D8C8A0", "#F4E8C8", "#FFF8E4"], scale=1.0, wrinkles=0.3, rough=0.7)  # fmt: skip
    stone = k.paint("support", ["#4A4458", "#80788C", "#B8B0BC"], scale=0.7, wrinkles=1.0, rough=0.8)  # fmt: skip
    k.add("support_ball", f.ball(BALL, (0, 0, BALL), 48, 64), stone)
    board = k.empty("board", loc=(0, 0, AXIS))
    k.add("board_wood", f.box((LONG, DEEP, THICK), (0, 0, 0)), wood, board)
    marks = [f.box((0.35, DEEP + 0.04, THICK + 0.04), (x, 0, 0)) for x in (-LONG / 2 + 0.6, 0, LONG / 2 - 0.6)]  # fmt: skip
    marks += [f.box((0.25, DEEP + 0.06, THICK + 0.06), (SEAT + q, 0, 0)) for q in (-0.5, 0.5)]  # fmt: skip
    k.add("board_marks", f.gather(marks), light, board)
    k.act(board, last, rot=lambda i: (0, angle(i), 0))
    return board


def riders(last, board, x, kid, look=lambda i: (0, 0, 0), tilt=lambda i: 0.0, nod=lambda i: 0.0, turn=lambda i: 0.0):  # fmt: skip
    """x(frame), kid(frame): places on the board. nod(frame): degrees; the child bows to the hero."""
    seat = k.empty("seat", board)
    k.act(seat, last, loc=lambda i: (x(i), 0, THICK / 2), rot=lambda i: (0, tilt(i), 0))
    root = z.driver(last, lambda i: (x(i), 0))
    root.animation_data_clear()
    root.parent, root.location, root.rotation_euler = seat, (0, 0, 0), (0, 0, 0)
    k.act(k.obj("gaze"), last, rot=look)
    small = k.empty("small", board)
    child = dziecko.figure()
    child.parent, child.scale = small, (KID,) * 3
    k.shrink(child, KID)
    hop = lambda i: 0.18 * abs(np.sin(np.pi * kid(i) / 0.6))
    k.act(small, last, loc=lambda i: (kid(i), 0, THICK / 2 + hop(i)), rot=lambda i: (0, -nod(i), turn(i)))  # fmt: skip


def watcher(last, turn):
    """The shell in front of the support looks at the riders. turn(frame): 1 = to the child, -1 = to the hero."""
    root = z.put(muszla, (3.4, -7.5, 0), 1.7, 0)
    k.act(root, last, rot=lambda i: (0, 0, -90 + 65 * turn(i)))


def zylka(last):
    dawn()
    board = seesaw(last, lambda i: -DOWN)
    look = lambda i: (0, 6 - 30 * z.go(i, 12, 14), 0)
    riders(last, board, lambda i: FAR, lambda i: SEAT, look, nod=lambda i: 16 * z.bump(i, 15, 16, 17, 18.5))  # fmt: skip
    watcher(last, lambda i: 0.0)
    t = lambda i: z.go(i, 1.5, 12)
    z.camera(last, lambda i: mix(CLOSE[0], (0.5, -46, 7.5), t(i)), lambda i: mix(CLOSE[1], (0.5, 0, 5.4), t(i)), 32)  # fmt: skip
    return z.LOOK


def na_dole(last):
    """Both try to rock; nothing moves."""
    dawn()
    shake = lambda i: 0.5 * z.bump(i, 5.4, 5.6, 5.7, 6.2) + 0.5 * z.bump(i, 17.4, 17.6, 17.7, 18.2)  # fmt: skip
    board = seesaw(last, lambda i: -DOWN + shake(i))
    tilt = lambda i: -11 * z.bump(i, 3, 4.5, 4.8, 5.5) - 14 * z.bump(i, 15, 16.5, 16.8, 17.5)  # fmt: skip
    kid = lambda i: SEAT + 1.0 * z.go(i, 8, 10) - 1.0 * z.go(i, 20, 23)
    nod = lambda i: 28 * z.bump(i, 11, 11.6, 11.9, 12.5) + 28 * z.bump(i, 12.5, 13.1, 13.4, 14.2)  # fmt: skip
    riders(last, board, lambda i: FAR, kid, lambda i: (0, -24, 0), tilt, nod)
    watcher(last, lambda i: -z.go(i, 2, 3.5) + 2 * z.go(i, 7.5, 9) - 2 * z.go(i, 14, 15.5))  # fmt: skip
    z.camera(last, lambda i: (0.5, -42, 5.5), lambda i: (0.5, 0, 5.2), 33)
    return z.LOOK


def podpora(last):
    dawn()
    board = seesaw(last, lambda i: -DOWN)
    x = lambda i: FAR + 1.3 * z.go(i, 13, 16)
    look = lambda i: (0, z.beats(i, (0, -24.0), (1.5, 38.0), (4, 38.0), (5.5, -6.0), (7, -6.0), (8, 26.0), (10, 26.0), (11, -14.0), (12, -14.0), (13, 6.0), (17, 6.0), (19, -24.0)), 0)  # fmt: skip
    riders(last, board, x, lambda i: SEAT, look, lambda i: 4 * z.bump(i, 12.5, 13.5, 14.5, 16) - 4 * z.bump(i, 15.5, 16.3, 16.5, 17.5), lambda i: 14 * z.bump(i, 19.5, 20.3, 21, 22))  # fmt: skip
    watcher(last, lambda i: -z.go(i, 5, 7))
    t = lambda i: z.go(i, 16, 21)
    z.camera(last, lambda i: (-7 + 7 * t(i), -31 - 10 * t(i), 5.5), lambda i: (-5 + 5 * t(i), 0, 4.2 + 0.8 * t(i)), 33)  # fmt: skip
    return z.LOOK


NEAR = (FAR + 1.3, -7.6, -5.6, -4.4)  # places where the hero stops


def blizej(last):
    dawn()
    board = seesaw(last, lambda i: -DOWN)
    a, b, c, d = NEAR
    x = lambda i: z.beats(i, (0, a), (5, b), (9.5, b), (13, c), (16.5, c), (24, d))
    look = lambda i: (0, 8 - 32 * z.bump(i, 5, 6, 8, 9) - 32 * z.bump(i, 13, 14, 15.5, 16.5), 0)  # fmt: skip
    riders(last, board, x, lambda i: SEAT, look, lambda i: 4 * z.bump(i, 4, 5, 5.3, 6.5) + 4 * z.bump(i, 12, 13, 13.3, 14.5), lambda i: 18 * z.bump(i, 14, 14.8, 15.4, 16.4))  # fmt: skip
    watcher(last, lambda i: -1 + 2 * z.bump(i, 5.5, 7, 8.5, 10) + 2 * z.bump(i, 13.5, 14.5, 16, 17.5))  # fmt: skip
    z.camera(last, lambda i: (0.5, -42, 6.0), lambda i: (0.5, 0, 5.0), 33)
    return z.LOOK


def odrobina(last):
    """The end of the board leaves the ground for the first time, and falls, and then comes up."""
    dawn()
    lift = lambda i: 2.4 * z.bump(i, 7.5, 9.5, 10.5, 12) + 0.6 * z.bump(i, 12, 12.4, 12.6, 13.2) + DOWN * z.go(i, 16, 26)  # fmt: skip
    board = seesaw(last, lambda i: -DOWN + lift(i))
    x = lambda i: z.beats(i, (0, NEAR[3]), (7, -3.5), (9.5, -3.5), (10.5, -3.9), (13.5, -3.9), (17, EVEN), (28, EVEN))  # fmt: skip
    look = lambda i: (0, 8 + 14 * z.bump(i, 8.5, 9.5, 10.5, 12) - 12 * z.go(i, 20, 26), 0)  # fmt: skip
    riders(last, board, x, lambda i: SEAT, look, lambda i: -5 * z.bump(i, 9.6, 10.2, 10.6, 11.6), lambda i: 10 * z.bump(i, 8, 9, 10, 11.5))  # fmt: skip
    watcher(last, lambda i: -1 + z.go(i, 20, 24))
    z.camera(last, lambda i: (0.5, -40, 4.8), lambda i: (0.5, 0, 4.8), 33)
    return z.LOOK


def rowno(last):
    dawn()
    board = seesaw(last, lambda i: 4.5 * z.bump(i, 9.5, 12.5, 15.8, 19.5))
    kid = lambda i: SEAT + STEP * z.bump(i, 8, 9.5, 14, 15.5)
    look = lambda i: (0, -4 + 14 * z.bump(i, 10.5, 12, 13, 15) - 8 * z.bump(i, 15, 16.5, 19, 24), 0)  # fmt: skip
    riders(last, board, lambda i: EVEN, kid, look, nod=lambda i: 12 * z.bump(i, 3, 4, 5, 6))  # fmt: skip
    watcher(last, lambda i: z.go(i, 7, 9) - 2 * z.go(i, 10.5, 12.5))
    # near the child when it finds out what one step can do
    t = lambda i: z.bump(i, 2.5, 6.5, 10, 14)
    z.camera(last, lambda i: mix((0.5, -39, 5.2), (8.0, -26, 6.2), t(i)), lambda i: mix((0.5, 0, 5.0), (8.0, 0, 5.2), t(i)), 33)  # fmt: skip
    return z.LOOK


def play(i, *steps):
    """steps: (beat, side) of the child. Returns the angle of the board, a little later than the child."""
    return z.beats(i, *[(b + 1.8, DOWN * 0.93 * side) for b, side in steps])


STEPS = [(-3, 0.0), (1.5, 0.0), (3, 1.0), (8, 1.0), (9.5, -1.0), (14, -1.0), (15.5, 1.0), (19, 1.0), (20.5, -1.0), (23.5, -1.0), (25, 1.0), (27.5, 1.0), (29, -1.0), (33, -1.0)]  # fmt: skip


def malutki(last):
    """The small one moves by one step, and the big one flies up and down."""
    dawn()
    board = seesaw(last, lambda i: play(i, *STEPS))
    kid = lambda i: SEAT + STEP * z.beats(i, *STEPS)
    look = lambda i: (0, -4 + 1.1 * play(i, *STEPS) + 12 * z.bump(i, 5, 6, 7, 9), 0)
    riders(last, board, lambda i: EVEN, kid, look)
    watcher(last, lambda i: z.beats(i, (0, 0.0), (1.5, 1.0), (3.5, 1.0), (4.8, -1.0), (7, -1.0), (8.5, 1.0), (14.5, 1.0), (17, -1.0), (18.5, -1.0), (20, 1.0), (24, 1.0), (26.5, -1.0), (32, -1.0)))  # fmt: skip
    z.camera(last, lambda i: (0.5, -43, 5.6), lambda i: (0.5, 0, 5.2), 33)
    return z.LOOK


def jeszcze(last):
    dawn()
    steps = [(-3, -1.0), (7.5, -1.0), (9, 1.0), (20, 1.0)]
    board = seesaw(last, lambda i: play(i, *steps))
    kid = lambda i: SEAT + STEP * z.beats(i, *steps)
    look = lambda i: (
        0,
        -20 + 42 * (z.bump(i, 1.5, 2.2, 2.6, 3.3) + z.bump(i, 3.2, 3.9, 4.3, 5)),
        0,
    )
    riders(last, board, lambda i: EVEN, kid, look, lambda i: 2 * (z.bump(i, 1.5, 2.2, 2.6, 3.3) + z.bump(i, 3.2, 3.9, 4.3, 5)), lambda i: 28 * z.bump(i, 5, 5.6, 6.3, 7))  # fmt: skip
    watcher(last, lambda i: -1 + 2 * z.go(i, 4.5, 6) - 2 * z.go(i, 9.5, 11))
    t = lambda i: r.ease(i, beat(11.5), beat(19))
    z.camera(last, lambda i: mix((0.5, -43, 5.6), CLOSE[0], t(i)), lambda i: mix((0.5, 0, 5.2), CLOSE[1], t(i)), 32)  # fmt: skip
    return z.LOOK
