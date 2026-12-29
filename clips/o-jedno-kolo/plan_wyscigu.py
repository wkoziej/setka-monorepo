# ABOUTME: Plan of the clip "O jedno kolo": shots with their lengths in bars.
# ABOUTME: Works without Blender.
BAR = 60  # frames at 96 beats per minute and 24 frames per second
SHOTS = {
    "puchar": 5,
    "start": 6,
    "przewaga": 6,
    "poscig": 7,
    "zaciecie": 6,
    "prawie": 6,
    "wstecz": 7,
    "za_nim": 6,
    "pchaj": 6,
    "meta": 6,
    "uklon": 6,
    "nagroda": 5,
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
