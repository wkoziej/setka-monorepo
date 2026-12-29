# ABOUTME: Plans of the three clips: their shots in order and the lengths of the shots in bars.
# ABOUTME: Pure Python. In "okulary" the shots melt: the next world already moves in the glass.
import sys
from itertools import accumulate
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "slimak-pustkowie"))
import ruch as r

FILMS = {
    "okulary": {"twarz": 7, "deszcz": 6, "koral": 6, "helm": 6, "maszyna": 7},
    "nadajnik": {
        "rampa": 4,
        "uchwyt": 3,
        "kabel": 4,
        "twierdza": 6,
        "piramida": 7,
        "odbiornik": 5,
        "cisza": 3,
    },
    "jezdziec": {
        "wzgorze": 4,
        "wedrowka": 5,
        "wyscig": 5,
        "oddech": 4,
        "cien": 5,
        "ratunek": 5,
        "razem": 4,
    },
}
MELT = 60  # frames in which a world of "okulary" already moves in the glass of the world before


def shots(film):
    return list(FILMS[film])


def length(film, shot):
    """Frames of the shot in the finished film."""
    return round(FILMS[film][shot] * r.BAR)


def rendered(film, shot):
    """Frames that Blender renders: a world of "okulary" starts earlier, in the glass."""
    return length(film, shot) + (MELT if film == "okulary" else 0)


def spans(film):
    """First and last film frame of each shot."""
    ends = list(accumulate(length(film, s) for s in FILMS[film]))
    return {
        s: (end - length(film, s) + 1, end)
        for s, end in zip(FILMS[film], ends, strict=True)
    }


def end(film):
    return sum(length(film, s) for s in FILMS[film])


def after(film, shot):
    """The next shot; after the last one comes the first."""
    names = shots(film)
    return names[(names.index(shot) + 1) % len(names)]


def layers(shot, frame, depth=4):
    """What the glass shows: [(shot, its own frame)] from the outside to the inside."""
    out = [(shot, frame)]
    for _ in range(depth - 1):
        shot, frame = after("okulary", shot), max(frame - length("okulary", shot), 1)
        out.append((shot, frame))
    return out


def zoom(frames, start, wide, speed=0.014, slow=0.0008, brake=90, ramp=90):
    """Way of the camera into a glass: how often the glass width fits in the picture width, for each frame.

    It comes in with `speed` (growth per frame), nearly stops when the picture is `wide` glasses wide,
    and leaves through the glass with the same speed. The last value is 1: the glass is the picture.
    """
    import numpy as np

    go = np.log(wide)
    run = round((go - speed * ramp / 2) / speed)
    rate = np.full(frames, float(slow))
    x = np.arange(brake) / brake
    rate[start : start + brake] = slow + (speed - slow) * (1 + np.cos(np.pi * x)) / 2
    x = np.arange(ramp) / ramp
    first = frames - run - ramp
    if first < start + brake:
        raise ValueError(f"The shot is too short: {first} < {start + brake}")
    rate[first : first + ramp] = slow + (speed - slow) * (1 - np.cos(np.pi * x)) / 2
    rate[first + ramp :] = speed
    rate[:start] = speed
    left = np.cumsum(rate[::-1])[::-1]
    return np.exp(left - left[-1])
