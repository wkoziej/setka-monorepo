"""Story, road geometry and timing of the 3D snail clip. Pure Python: no bpy.

The world is a snail shell: a terraced hill with a spiral road. Lap `u` is the road parameter:
an integer u is the home on the next terrace, one lap is one season.
Time is in bars. The runner always moves at SPEED, only cuts skip a part of the road.
"""

import math
from bisect import bisect_left

FPS = 24
BAR = 60  # frames in a bar at 96 BPM
BARS = 32
END = BARS * BAR  # last frame; frame END + 1 equals frame 1

TOP = 5  # the road ends at the summit
R0, PITCH, RISE = 15.0, 2.6, 2.2
LEDGE = 0.95  # half width of a terrace
SHELL_R = 17.0  # nominal radius of the world as a shell
SPEED = 0.10  # road units in a frame
GONE = 29.5  # bar: from here the runner is only a point on the giant
RUNNER = 0.5  # shell radius of the runner
GIANT = SHELL_R / RUNNER  # how many times the giant's world is larger

# name: (start bar, end bar)
SHOTS = {
    "terrace": (0, 3),
    "frog": (3, 6),
    "train": (6, 7.6),
    "window": (7.6, 9),
    "station": (9, 10),
    "child": (10, 13),
    "storm": (13, 17),
    "eye": (17, 19),
    "winter": (19, 23),
    "summit": (23, 26),
    "finale": (26, 32),
}

# The runner is at road position u in the given bar. The position flows from there at SPEED.
ANCHORS = {
    "frog": (3, 0.06),
    "train": (10, 1.0),
    "window": (10, 1.0),
    "station": (9.7, 1.0),
    "child": (10, 1.03),
    "storm": (13, 1.5),
    "eye": (18.1, 2.0),
    "winter": (22, 3.0),
    "summit": (23, 3.16),
    "finale": (26, 3.67),
}


def frame(bar):
    return 1 + round(bar * BAR)


def smooth(x, a=0.0, b=1.0):
    x = min(max((x - a) / (b - a), 0), 1)
    return x * x * (3 - 2 * x)


def lerp(a, b, t):
    return a + (b - a) * t


def track(keys, x):
    """Smooth interpolation of [(x, value or tuple)]."""
    if x <= keys[0][0]:
        return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if x <= b:
            t = smooth(x, a, b)
            if isinstance(p, tuple):
                return tuple(lerp(i, j, t) for i, j in zip(p, q))
            return lerp(p, q, t)
    return keys[-1][1]


def _down(u):
    """The lowest terrace starts and ends at the first home, so the hill has no open edge."""
    return u if u >= -0.5 else -0.5 * smooth(u, -1, -0.5)


def radius(u):
    return R0 - PITCH * _down(u)


def height(u):
    return RISE * _down(u)


def angle(u):
    return math.radians(360 * u - 90)


def at(u, out=0.0, up=0.0):
    """Point next to the road: `out` away from the axis, `up` above the ground."""
    r, a = radius(u) + out, angle(u)
    return (r * math.cos(a), r * math.sin(a), height(u) + up)


_N = 400  # samples in a lap
_US = [i / _N - 1 for i in range((TOP + 1) * _N + 1)]
_S = [0.0]
for _a, _b in zip(_US, _US[1:]):
    _S.append(_S[-1] + math.dist(at(_a), at(_b)))


def arc(u):
    x = (u + 1) * _N
    i = min(int(x), len(_S) - 2)
    return lerp(_S[i], _S[i + 1], x - i)


def lap(s):
    i = min(max(bisect_left(_S, s), 1), len(_S) - 1)
    return lerp(_US[i - 1], _US[i], (s - _S[i - 1]) / (_S[i] - _S[i - 1]))


def shot_at(f):
    for name, (a, b) in SHOTS.items():
        if frame(a) <= f < frame(b):
            return name
    raise ValueError(f"frame {f} is outside the clip")


def runner_u(f, shot=None):
    """Road position of the runner. In the terrace shot the runner is the giant."""
    bar, u = ANCHORS[shot or shot_at(f)]
    return lap(arc(u) + SPEED * (f - frame(bar)))


# --- the giant's world, in its own units (the same as in the small world) ---
def giant_x(f):
    """Position of the giant on its road. Home is at x = 0."""
    if f > END // 2:
        f -= END
    return -2.6 + SPEED * (f - 1)


# --- the train: position of the engine on the road line, in road units from home 1 ---
def train_s(f, arriving=None):
    """Overtakes the runner at full speed. After the cut it brakes and stops at home 1."""
    v, stop, brake, end = 0.155, frame(9.5), 40, 0.6
    if not (f >= frame(9) if arriving is None else arriving):
        # the cut to the window skips a part of the road
        return (-2.5 if f < frame(7.6) else -5.5) + v * (f - frame(8.4))
    if f >= stop:
        return end
    if f >= stop - brake:
        return end - v * (stop - f) ** 2 / (2 * brake)
    return end - v * brake / 2 - v * (stop - brake - f)
