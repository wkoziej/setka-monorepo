# ABOUTME: Motion of the wasteland snail clip as pure functions of the frame number.
# ABOUTME: Every motion repeats after LOOP frames, so the scenes play as endless loops.
import itertools
import math

FPS = 24
BEAT = 15  # frames in a beat at 96 BPM
BAR = 4 * BEAT
LOOP = 4 * BAR
TAU = 2 * math.pi

# the ride: whole turns of the two wheels in a loop, on the same road
REAR, REAR_TURNS, REAR_KNOBS = 1.2, 8, 9
ROAD = TAU * REAR * REAR_TURNS
FRONT_TURNS, FRONT_KNOBS = 11, 6
FRONT = ROAD / (TAU * FRONT_TURNS)


def wave(frame, cycles, lag=0.0, phase=0.0):
    """Sine with a whole number of cycles in a loop. `lag` is in frames, `phase` in turns."""
    return math.sin(TAU * (cycles * (frame - 1 - lag) / LOOP + phase))


def road(frame):
    """Distance from the start of the loop."""
    return ROAD * (frame - 1) / LOOP


def thump(frame, lag=0.0):
    """The engine: a fast push on each beat that dies away before the next one."""
    x = (frame - 1 - lag) % BEAT
    return x / 2 if x < 2 else math.exp(-(x - 2) / 3.5)


def tremor(frame):
    return wave(frame, 48) + 0.25 * wave(frame, 80, phase=0.3)


def heave(frame, lag=0.0):
    """Height of the machine on its springs."""
    return (
        0.08 * thump(frame, lag)
        + 0.06 * wave(frame, 3, lag)
        + 0.02 * wave(frame, 7, lag, 0.2)
    )


def pitch(frame, lag=0.0):
    """Nose down, in degrees."""
    return (
        -0.7 * thump(frame, lag)
        + 1.3 * wave(frame, 3, lag + 6)
        + 0.4 * wave(frame, 5, lag, 0.4)
    )


def drag(frame, lag=0.0):
    """How far the wind holds a soft tip back. It answers the engine with a delay."""
    return (
        0.55
        + 0.25 * wave(frame, 6, lag)
        + 0.35 * thump(frame, lag + 3)
        + 0.1 * wave(frame, 17, lag)
    )


def breath(frame, lag=0.0):
    """From -1 to 1, two breaths in a loop. In is faster than out."""
    a = TAU * 2 * (frame - 1 - lag) / LOOP
    return math.sin(a - 0.4 * math.cos(a) + 0.4)


def lean(frame):
    """The rider bends forward against the engine, a little later than the machine. In metres."""
    return 0.08 * wave(frame, 3, 9) + 0.05 * thump(frame, 4) + 0.02 * wave(frame, 7, 12)


def pause(frame, start, length, catch_up=45):
    """Frame number that stands still for `length` frames and then catches up."""
    x = (frame - 1) % LOOP + 1
    turn = frame - x
    if x <= start:
        return frame
    if x <= start + length:
        return turn + start
    t = min((x - start - length) / catch_up, 1.0)
    return frame - length * (1 - t * t * (3 - 2 * t))


# --- dust ---
def puff_age(frame, i, count, life=BAR):
    """Age of puff number i, from 0 to 1. The puffs start one after another."""
    return ((frame - 1) / life + i / count) % 1.0


def puff_alpha(age):
    """Fast in, slow out."""
    return min(age / 0.12, 1.0) * (1 - age) ** 1.5


# --- single events in a shot ---
V = ROAD / LOOP  # speed of the hero in metres per frame


def ease(x, a, b):
    """0 before a, 1 after b, smooth between them."""
    x = min(max((x - a) / (b - a), 0.0), 1.0)
    return x * x * (3 - 2 * x)


def between(x, keys):
    """Smooth way through [(x, value or tuple)]; it stops at each key."""
    if x <= keys[0][0]:
        return keys[0][1]
    for (a, p), (b, q) in itertools.pairwise(keys):
        if x <= b:
            t = ease(x, a, b)
            if isinstance(p, tuple):
                return tuple(i + (j - i) * t for i, j in zip(p, q))
            return p + (q - p) * t
    return keys[-1][1]


def ring_down(frame, hits, fade=9.0, turn=0.55):
    """Sum of blows (frame, strength). Each one swings and dies away."""
    past = [(frame - at, power) for at, power in hits if frame >= at]
    return sum(p * math.exp(-t / fade) * math.sin(turn * t) for t, p in past)


def pop(frame, at, time=5.0):
    """From 0 to 1 at the frame `at`: fast, too far, then back."""
    t = frame - at
    return 0.0 if t <= 0 else 1 - math.exp(-t / time) * math.cos(t * 0.62)


def fall(drop, first, bounces=(0.35, 0.15), up=0.12, g=0.028):
    """Height for frames from `first` on: a hop, a fall from `drop` and smaller bounces."""

    def height(frame):
        t = frame - first
        if t <= 0:
            return drop
        z = drop + up * t - g * t * t / 2
        land = (up + math.sqrt(up * up + 2 * g * drop)) / g
        speed = math.sqrt(up * up + 2 * g * drop)
        if z > 0 and t <= land:
            return z
        for b in bounces:
            v, t = speed * b, t - land
            land = 2 * v / g
            if t <= land:
                return max(v * t - g * t * t / 2, 0.0)
        return 0.0

    return height


def on_screen(loc, aim, lens, x, y, size, distance):
    """Place and radius of a disc that the camera sees at (x, y) with the radius `size`.

    x, y and size are parts of the picture width; (0, 0) is the centre. The disc is
    `distance` metres in front of the camera. Two cameras with the same values see the same disc.
    """
    way = [b - a for a, b in zip(loc, aim)]
    long = math.hypot(*way)
    ahead = [v / long for v in way]
    flat = math.hypot(ahead[0], ahead[1])
    right = (ahead[1] / flat, -ahead[0] / flat, 0.0)
    up = (
        right[1] * ahead[2] - right[2] * ahead[1],
        right[2] * ahead[0] - right[0] * ahead[2],
        right[0] * ahead[1] - right[1] * ahead[0],
    )
    width = 36 / lens * distance
    place = tuple(
        o + distance * a + width * (x * r + y * u)
        for o, a, r, u in zip(loc, ahead, right, up)
    )
    return place, size * width
