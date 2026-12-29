# ABOUTME: Plan of the wasteland snail film: the shots in order and their lengths in bars.
# ABOUTME: Pure Python; each shot is built by the function with the same name in ujecia.py.
from itertools import accumulate

import ruch

BARS = {
    "okno": 2,
    "swiatynia": 3,
    "jazda": 2,
    "wyscig": 4,
    "jajo": 5,
    "morze": 3,
    "korowod": 3,
    "szron": 4,
    "odjazd": 3.5,
    "powrot": 2.5,
}


def length(name):
    return round(BARS[name] * ruch.BAR)


_ENDS = list(accumulate(length(name) for name in BARS))
SPANS = {name: (end - length(name) + 1, end) for name, end in zip(BARS, _ENDS)}
END = _ENDS[-1]
