"""Story timing for the clip "Nisza", in bars. Pure Python: no bpy.

Assumption: 100 BPM, 4/4, 2 min 30 s = 62.5 bars. There is no recording yet.
"""

import math

BPM = 100
FPS = 24
BARS = 62.5
SECONDS = 4 * 60 / BPM  # of one bar
FRAMES = round(BARS * SECONDS * FPS)

VERSE_1, CHORUS_1, SILENCE, VERSE_2, CHORUS_2, FINALE = 4, 16, 26, 28, 42, 54

# (start, scene, camera)
SHOTS = [
    (0, "city", "intro"),
    (VERSE_1, "door", "door"),
    (7, "ear", "ear"),
    (10, "trumpet", "trumpet"),
    (14.6, "city", "flight"),
    (CHORUS_1, "city", "wide"),
    (19, "city", "print"),
    (22.5, "city", "wide"),
    (SILENCE, "crater", "fall"),
    (VERSE_2, "crater", "wide"),
    (31, "crater", "laws"),
    (35, "crater", "close"),
    (39, "crater", "lazy"),
    (CHORUS_2, "city", "wide"),
    (45, "crater", "notice"),
    (47, "crater", "sky"),
    (49, "city", "back"),
    (FINALE, "crater", "answer"),
    (58, "crater", "heir"),
]


def bar(frame):
    return frame / FPS / SECONDS


def shot(t):
    return next(s for s in reversed(SHOTS) if s[0] <= t)


def twos(t):
    """The city moves like a puppet film: 12 drawings for each second."""
    step = 2 / FPS / SECONDS
    return math.floor(t / step + 1e-6) * step


def ramp(t, a, b):
    """0 before a, 1 after b, soft at both ends."""
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def mix(a, b, k):
    if isinstance(a, tuple):
        return tuple(mix(p, q, k) for p, q in zip(a, b, strict=True))
    return a + (b - a) * k


def track(keys, t):
    """Soft movement between (time, value) keys. A value is a number or a tuple."""
    if t <= keys[0][0]:
        return keys[0][1]
    for i in range(len(keys) - 1):
        (a, p), (b, q) = keys[i], keys[i + 1]
        if t < b:
            return mix(p, q, ramp(t, a, b))
    return keys[-1][1]


def hop(t, a, b, p, q, high):
    """A jump from p to q. `high` is the extra height in the middle."""
    k = min(1.0, max(0.0, (t - a) / (b - a)))
    x, y, z = mix(p, q, k)
    return (x, y, z + 4 * high * k * (1 - k))


def pulse(t, each=0.25):
    """1 on the beat, then it falls to 0."""
    return math.exp(-5 * ((t / each) % 1))
