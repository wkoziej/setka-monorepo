# ABOUTME: Plan of the clip "Kto zgasil noc?": shots with their lengths in bars.
# ABOUTME: Works without Blender.
BAR = 60  # frames at 96 beats per minute and 24 frames per second
SHOTS = {
    "iskra": 5,
    "rozruch": 6,
    "wiosna": 7,
    "oko": 5,
    "swieto": 7,
    "poludnie": 6,
    "bezsennosc": 7,
    "proba": 8,
    "zacmienie": 5,
    "olbrzym": 6,
    "koldra": 4,
    "dyzur": 6,
}


def length(shot):
    return SHOTS[shot] * BAR


def spans():
    """First and last film frame of each shot."""
    out, first = {}, 1
    for shot in SHOTS:
        out[shot] = (first, first + length(shot) - 1)
        first += length(shot)
    return out
