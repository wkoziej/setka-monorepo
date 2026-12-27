"""The story: four tracks (tenant, room, house, camera) in bars, and the function that draws bar t."""

import math
from itertools import pairwise

import dom
from czas import blend, ease, ramp, track
from dom import FLOOR
from papier import Paper
from postac import (
    BEG,
    LIE,
    NORMAL,
    REACH,
    SEAT,
    STOOP,
    THREAT,
    loose_thread,
    tenant,
    thread,
    walking,
)

F = FLOOR
NAIL = (0.44, 2.72)  # the sweater gets caught here

# Each hit of the hammer: bar, place on the wall. The light leaves at the moment of the hit.
HITS = [
    (20.75, 0.6, 2.8),
    (21.35, -0.55, 2.72),
    (22.0, 0.15, 2.98),
    (22.6, 1.0, 2.62),
    (23.1, -0.9, 2.82),
    (23.55, 0.35, 2.6),
]
LIGHT = [  # w = size
    (0, {"at": (-0.05, 2.75), "w": 0.0}),
    (18.6, {"w": 1.0}, 0.3),
    (19.75, {"at": (0.6, 2.8)}, 0.1),
    *[(a[0] + 0.1, {"at": (b[1], b[2])}, 0.09) for a, b in pairwise(HITS)],
]


def hammering():
    """Keys of the tenant for all hits."""
    keys, last = [], 0.0
    before = 20.35
    for bar, x, y in HITS:
        face = 1 if x > last else -1
        height = (y - F) / 0.46
        ready = bar - 0.1
        keys += [
            (
                ready,
                {
                    "face": face,
                    "x": x - face * 0.42,
                    "prop_rot": 25.0,
                    "hf": (0.8, min(2.5, height + 0.45)),
                    "nod": (y - 2.7) * 60 + 4,
                },
                min(0.32, ready - before),
            ),
            (bar, {"prop_rot": -70.0, "hf": (0.62, height), "brow": 1.0}, 0.05),
        ]
        last, before = x, bar
    return keys


TENANT = [
    (0, {"x": -1.45, "y": F, "face": 1, **NORMAL}),
    (2.7, {"x": -0.85}, 0.6),
    (
        2.95,
        {
            **BEG,
            "nod": 30.0,
            "hb": (0.8, 1.5),
            "hf": (0.74, 1.44),
            "rag": "B",
            "look": (0.2, 1.0),
        },
        0.2,
    ),
    # The plant.
    (3.62, NORMAL, 0.12),
    (4.0, {"x": 0.35}, 0.38),
    (4.12, STOOP, 0.12),
    (
        4.35,
        {
            "hem": (-0.1, 0.76),
            "neck": (0.3, 1.62),
            "head": (0.4, 0.36),
            "hb": (0.68, 0.85),
            "hf": (0.8, 0.8),
        },
        0.2,
    ),
    (4.5, {**NORMAL, "face": -1}, 0.12),
    (4.7, {"x": 0.08}, 0.18),
    (4.8, {**STOOP, "hb": (0.62, 0.6), "hf": (0.7, 0.66)}, 0.1),
    (5.15, {"x": -0.47}, 0.33),
    # The frame.
    (5.3, {**NORMAL, "face": 1}, 0.12),
    (5.5, {"x": 0.3}, 0.2),
    (5.6, {**STOOP, "rag": "B"}, 0.1),
    (5.85, {**REACH, "x": -0.12}, 0.25),
    (6.0, {"nod": 12.0, "hf": (0.7, 2.3)}, 0.1),
    (6.1, {"nod": 22.0, "hf": (0.6, 2.42), "mouth": 0.8}, 0.1),
    # The sweater is caught on the frame. The thread pulls him back.
    (6.32, {**NORMAL, "face": -1, "x": -0.45, "mouth": 0.6}, 0.2),
    (
        6.42,
        {
            "neck": (-0.22, 1.7),
            "hf": (0.3, 1.5),
            "hb": (0.4, 1.4),
            "brow": -1.2,
            "open": 0.5,
            "unravel": 0.1,
        },
        0.05,
    ),
    (6.62, {**NORMAL, "face": -1, "x": -1.0, "open": 0.0, "unravel": 0.17}, 0.15),
    # He wipes the wall and the wallpaper appears.
    (6.7, {"face": 1, "rag": "F", "hf": (0.7, 1.7), "mouth": 1.0, "brow": -0.4}, 0.06),
    (7.25, {"x": 0.95}, 0.5),
    # He shuts the blinds.
    (7.4, {"hf": (0.85, 2.2), "rag": "B", "nod": 14.0}, 0.12),
    (7.6, {"hf": (0.8, 1.2)}, 0.12),
    # The crack has left its frame.
    (
        7.85,
        {
            **NORMAL,
            "face": -1,
            "look": (0.3, 1.0),
            "brow": -1.2,
            "open": 0.8,
            "nod": 16.0,
        },
        0.1,
    ),
    (8.15, {"open": 0.0, "brow": 0.6}, 0.1),
    (8.38, {**NORMAL, "x": -0.76, "brow": 0.8, "mouth": -0.6, "prop": "trowel"}, 0.22),
    (
        9.06,
        {
            **NORMAL,
            "face": 1,
            "x": 0.0,
            "prop": None,
            "mouth": 1.2,
            "brow": -0.5,
            "nod": 14.0,
            "hf": (0.3, 1.0),
            "hb": (0.1, 1.0),
        },
        0.12,
    ),
    # He wants to go out. The door handle is gone.
    (9.42, {"face": -1, "x": -0.72, "mouth": 0.4, "nod": 0.0}, 0.14),
    (9.5, {"hf": (0.88, 1.05), "look": (1.0, -0.8)}, 0.06),
    (9.6, {"hf": (0.88, 0.95), "brow": -0.8, "mouth": -0.6}, 0.03),
    (9.68, {"hf": (0.5, 1.7), "look": (1.0, 0.0)}, 0.05),
    (9.72, {"hf": (0.92, 1.6)}, 0.03),
    (9.78, {"hf": (0.5, 1.7)}, 0.04),
    (9.82, {"hf": (0.92, 1.6)}, 0.03),
    (
        9.88,
        {"face": 1, "look": (0.0, 0.0), "brow": -1.4, "mouth": -1.4, "hf": (0.35, 0.9)},
        0.03,
    ),
    # Verse 2. He drives the house with levers.
    (
        10.3,
        {
            **NORMAL,
            "face": 1,
            "x": -0.35,
            "brow": 0.3,
            "hf": (0.75, 1.3),
            "hb": (0.7, 1.2),
            "rag": "B",
            "unravel": 0.18,
        },
        0.25,
    ),
    (12.55, {"brow": 1.0, "mouth": -1.0}, 0.1),
    (
        13.35,
        {
            "hem": (-0.2, 0.74),
            "neck": (-0.25, 1.72),
            "hf": (0.4, 1.5),
            "hb": (0.35, 1.4),
        },
        0.15,
    ),
    # The lever breaks.
    (
        13.5,
        {
            "x": -0.7,
            "prop": "lever",
            "hf": (0.5, 1.6),
            "brow": -1.0,
            "open": 0.7,
            "look": (0.5, 0.6),
        },
        0.08,
    ),
    (13.8, {**THREAT, "x": -0.6, "open": 0.0}, 0.12),
    # He threatens to jump. He speaks to the knee.
    (
        14.1,
        {
            **THREAT,
            "x": 1.25,
            "fist": 1,
            "prop": None,
            "nod": -18.0,
            "look": (1.0, -1.0),
            "unravel": 0.2,
        },
        0.28,
    ),
    # The house sits down and throws him into the air.
    (
        15.78,
        {
            "y": F + 0.2,
            "brow": -1.2,
            "open": 0.9,
            "hb": (-0.6, 2.2),
            "hf": (0.7, 2.1),
            "fist": 0,
            "nod": 10.0,
            "rag": None,
            "walk": 0,
        },
        0.06,
    ),
    (
        15.87,
        {
            "y": F,
            "hem": (-0.1, 0.3),
            "neck": (-0.2, 1.28),
            "fb": (0.55, 0.07),
            "ff": (0.62, 0.07),
            "hb": (-0.5, 0.4),
            "hf": (0.45, 0.6),
            "open": 0.4,
        },
        0.08,
    ),
    (
        16.5,
        {
            "open": 0.0,
            "mouth": -0.8,
            "brow": -0.4,
            "look": (0.6, 0.9),
            "nod": 14.0,
            "rag": "F",
            "hf": (0.55, 0.8),
        },
        0.2,
    ),
    (
        17.3,
        {"look": (1.0, -0.9), "nod": -14.0, "neck": (-0.05, 1.28), "brow": -1.0},
        0.2,
    ),
    # Verse 3. The light comes back.
    (
        18.0,
        {
            **NORMAL,
            "face": 1,
            "x": 0.5,
            "walk": 1,
            "rag": "B",
            "unravel": 0.35,
            "brow": -0.3,
            "look": (0.6, -0.6),
            "nod": -8.0,
        },
        0.0,
    ),
    (18.6, {"face": -1, "look": (1.0, 0.3), "nod": 8.0, "brow": -1.0}, 0.06),
    (19.05, {"x": 0.02, "mouth": 0.8}, 0.35),
    (
        19.3,
        {
            "nod": 22.0,
            "mouth": 1.4,
            "lids": (1.0, 1.0),
            "hb": (0.1, 1.0),
            "hf": (0.3, 1.05),
            "unravel": 0.38,
        },
        0.15,
    ),
    (20.0, {"lids": (1.0, 0.0), "look": (0.0, 0.0), "mouth": -0.3}, 0.03),
    (20.1, {**NORMAL, "face": 1, "lids": (0.0, 0.0), "brow": -1.0, "open": 0.3}, 0.04),
    (
        20.35,
        {
            "open": 0.0,
            "brow": 0.6,
            "prop": "hammer",
            "prop_rot": 20.0,
            "hf": (0.4, 1.6),
        },
        0.1,
    ),
    *hammering(),
    # He looks for the light. It is on his back.
    (
        24.0,
        {
            **NORMAL,
            "x": 0.0,
            "face": -1,
            "brow": -0.6,
            "hf": (0.3, 0.8),
            "unravel": 0.5,
        },
        0.2,
    ),
    (24.3, {"face": 1, "nod": 18.0, "look": (1.0, 1.0)}, 0.05),
    (24.55, {"face": -1, "neck": (0.4, 1.55), "nod": -30.0, "look": (0.0, -1.0)}, 0.05),
    (
        24.8,
        {
            "face": 1,
            "neck": (0.12, 1.76),
            "nod": 6.0,
            "look": (0.6, 0.4),
            "brow": -1.3,
            "mouth": -1.4,
        },
        0.05,
    ),
    # His strength is gone.
    (
        25.2,
        {
            "prop": None,
            "hem": (-0.1, 0.62),
            "neck": (0.3, 1.45),
            "hf": (0.4, 0.5),
            "hb": (0.2, 0.5),
            "nod": -20.0,
        },
        0.25,
    ),
    (
        25.5,
        {
            "hem": (-0.2, 0.34),
            "rag": None,
            "neck": (0.25, 1.1),
            "hf": (0.55, 0.12),
            "hb": (0.3, 0.12),
            "nod": -34.0,
            "lids": (1.0, 1.0),
            "walk": 0,
        },
        0.2,
    ),
    (
        25.75,
        {
            **LIE,
            "rot": 90.0,
            "x": 0.6,
            "y": F + 0.17,
            "brow": -0.6,
            "hb": (-0.05, 1.0),
            "hf": (0.5, 1.6),
            "unravel": 0.55,
        },
        0.18,
    ),
    # Verse 4. He goes on strike.
    (
        26.45,
        {
            **NORMAL,
            "face": 1,
            "rot": 0.0,
            "x": 0.2,
            "y": F,
            "walk": 1,
            "lids": (0.0, 0.0),
            "brow": 1.0,
            "unravel": 0.62,
            "rag": "B",
        },
        0.15,
    ),
    (
        26.7,
        {
            "rag": None,
            "prop": "strike",
            "prop_rot": 0.0,
            "hf": (0.5, 1.5),
            "mouth": -1.2,
        },
        0.08,
    ),
    (27.2, {"face": -1, "x": -0.75}, 0.42),
    (27.75, {"face": 1, "x": 0.45}, 0.5),
    # He dies like in the theatre.
    (
        28.0,
        {
            "prop": None,
            "rag": "F",
            "hf": (0.45, 2.35),
            "hb": (-0.5, 1.3),
            "neck": (-0.2, 1.74),
            "nod": 30.0,
            "brow": -1.4,
            "open": 0.7,
            "look": (0.0, 1.0),
        },
        0.08,
    ),
    (28.35, {"x": 0.1}, 0.25),
    (28.5, {"face": -1, "neck": (0.4, 1.68), "hf": (0.75, 1.9)}, 0.06),
    (28.75, {"face": 1, "neck": (-0.25, 1.72), "hf": (0.4, 2.35), "x": 0.35}, 0.08),
    (
        28.92,
        {
            "face": 1,
            "neck": (0.0, 1.8),
            "hf": (0.12, 0.75),
            "hb": (-0.08, 0.75),
            "nod": 0.0,
            "open": 0.0,
            "lids": (1.0, 1.0),
        },
        0.05,
    ),
    (
        29.06,
        {
            **LIE,
            "rot": 90.0,
            "x": 0.75,
            "y": F + 0.17,
            "rag": None,
            "brow": -0.3,
            "mouth": -0.5,
            "hb": (-0.1, 1.0),
            "hf": (0.1, 0.95),
            "unravel": 0.66,
        },
        0.06,
    ),
    (29.45, {"lids": (1.0, 0.0), "look": (-0.8, 0.8)}, 0.03),
    (29.6, {"rag": "pillow", "nod": 8.0}, 0.04),
    (
        29.8,
        {"prop": "flower", "prop_rot": -90.0, "hf": (0.34, 1.2), "hb": (0.36, 1.3)},
        0.08,
    ),
    (29.95, {"lids": (1.0, 1.0)}, 0.03),
    (32.75, {"lids": (1.0, 0.0), "look": (0.9, -0.9)}, 0.03),
    (33.1, {"lids": (1.0, 1.0), "brow": 0.8}, 0.03),
    (33.4, {"lids": (0.0, 0.0), "brow": -1.0, "look": (0.0, -1.0)}, 0.03),
    # He gets up.
    (
        33.9,
        {
            **NORMAL,
            "face": 1,
            "rot": 0.0,
            "x": 0.0,
            "y": F,
            "walk": 1,
            "prop": None,
            "rag": "B",
            "brow": -0.8,
            "look": (0.8, -1.0),
            "nod": -14.0,
        },
        0.2,
    ),
    (34.3, {"x": 0.42, "unravel": 0.72}, 0.25),
    (35.0, {"y": 0.4, "walk": 0, "hf": (0.45, 1.9), "hb": (0.4, 1.4)}, 0.55),
    (35.25, {**NORMAL, "walk": 1, "x": 0.72, "nod": -4.0}, 0.2),
    (35.45, {"hf": (0.95, 1.75), "hb": (0.7, 1.4)}, 0.12),
    # Silence.
    (
        35.65,
        {
            "prop": "kettle",
            "prop_rot": 0.0,
            "hf": (0.75, 1.35),
            "hb": (0.1, 0.95),
            "brow": -0.3,
            "mouth": 0.0,
            "nod": -14.0,
        },
        0.12,
    ),
    (36.35, {"face": -1, "nod": 0.0, "look": (1.0, 0.0)}, 0.08),
    (36.6, {"prop": None, "rag": "F", "hf": (0.6, 1.0)}, 0.1),
    # He wipes the heart.
    (37.0, {"x": -0.24, "unravel": 0.8}, 0.38),
    (37.2, {"hf": (0.8, 1.35), "nod": -6.0, "mouth": 0.3}, 0.12),
    # He sits down on the leg of the house and moves carefully to the knee.
    (
        38.0,
        {
            **NORMAL,
            **SEAT,
            "face": 1,
            "x": 2.2,
            "y": 0.5,
            "walk": 0,
            "rag": "B",
            "hf": (0.45, 0.2),
            "hb": (0.0, 0.25),
            "nod": -14.0,
            "look": (0.6, -1.0),
            "mouth": 0.0,
            "brow": -0.8,
            "unravel": 0.88,
        },
        0.0,
    ),
    (38.25, {"x": 2.42, "y": 0.56}, 0.1),
    (38.45, {"x": 2.62, "y": 0.62}, 0.1),
    (38.55, {"rag": "F", "mouth": 0.2, "nod": -20.0, "brow": -0.5}, 0.06),
    (
        39.2,
        {
            "rag": "B",
            "hb": (-0.1, 0.45),
            "hf": (0.45, 0.6),
            "nod": 26.0,
            "look": (-0.6, 1.0),
        },
        0.2,
    ),
    (40.0, {"nod": 6.0, "look": (1.0, 0.1), "mouth": 0.6}, 0.2),
]

ROOM = [
    (0, dom.ROOM),
    (4.35, {"plant_r": (0.85, 0.0)}, 0.2),
    (5.15, {"plant_l": (-0.85, 0.0)}, 0.33),
    (5.85, {"frame": (0.0, 2.98, 9.0)}, 0.25),
    (6.0, {"frame": (0.0, 2.98, -6.0)}, 0.1),
    (6.1, {"frame": (0.0, 2.98, 0.0)}, 0.1),
    (7.25, {"stripes": 1.95}, 0.5),
    (7.5, {"blinds": 0.0}, 0.1),
    (7.62, {"crack": 0.62}, 0.08),
    (7.74, {"crack": 0.8}, 0.08),
    (7.86, {"crack": 1.0}, 0.08),
    (8.44, {"bricks": 1.0}, 0.02),
    (8.54, {"bricks": 2.0}, 0.02),
    (8.9, {"bricks": 20.0}, 0.34),
    (8.96, {"bricks": 21.0}, 0.02),
    (18.6, {"blinds": 1.0}, 0.35),
    (22.62, {"blinds": 0.55}, 0.1),
    (25.9, {"blinds": 0.0}, 0.15),
]

HOUSE = [
    (0, {**dom.STAND, "x": -14.0, "lids": (1.0, 1.0)}),
    (0.5, {"lids": (0.7, 1.0)}, 0.12),
    (0.75, {"lids": (1.0, 1.0)}, 0.1),
    (1.0, {"lids": (0.5, 0.45), "look": (0.0, 0.2)}, 0.15),
    (1.3, {"look": (-0.7, -0.6)}, 0.12),
    (10.3, {"look": (0.8, -0.2)}, 0.2),
    (12.5, {"x": -3.2, "tilt": 3.0}, 2.2),
    (12.75, {"lids": (0.05, 0.0), "look": (0.6, -1.0), "tilt": -2.0}, 0.1),
    (13.12, {"flag": 1.0}, 0.12),
    (13.6, {"lids": (0.45, 0.4)}, 0.2),
    (14.9, {"x": 0.0, "tilt": 2.0}, 1.0),
    (15.2, {"lids": (0.8, 0.75), "look": (0.3, -1.0), "tilt": 1.0}, 0.2),
    (15.75, {"sit": 1.0, "tilt": 2.0, "lids": (0.95, 0.95)}, 0.45),
    (16.4, {"hand": (2.75, 0.95), "lids": (0.6, 0.55), "look": (0.9, -1.0)}, 0.4),
    (17.2, {"look": (0.4, -1.0), "lids": (0.88, 0.85)}, 0.25),
    (18.0, {"look": (0.0, -1.0)}, 0.1),
    (26.0, {"flag": 0.0, "look": (0.0, -1.0), "lids": (0.5, 0.45)}, 0.0),
    (29.2, {"lids": (0.3, 0.3)}, 0.1),
    (30.6, {"lids": (0.6, 0.55), "look": (0.4, -1.0), "boil": 0.5}, 1.0),
    (32.6, {"boil": 1.0}, 1.6),
    (33.5, {"lids": (0.2, 0.15)}, 0.1),
    (35.52, {"kettle": 0}, 0.02),
    (35.7, {"boil": 0.0, "lids": (0.5, 0.45)}, 0.15),
    (36.6, {"kettle": 1}, 0.02),
    (37.6, {"lids": (0.8, 0.78), "look": (-0.5, -1.0)}, 0.4),
    (38.0, {"hand": (2.3, 0.95), "lids": (0.5, 0.45), "look": (0.9, -1.0)}, 0.0),
    (40.0, {"look": (1.0, 0.0), "lids": (0.4, 0.35)}, 0.3),
    (40.75, {"lids": (0.72, 0.7)}, 0.4),
]

CAMERA = [  # centre x, centre y, width; measured from the body of the house
    (0, {"at": (0.0, 4.5, 3.6)}),
    (2.0, {"at": (-0.35, 2.85, 4.9)}, 0.6),
    (3.4, {"at": (-0.55, 2.8, 3.7)}, 1.2),
    (4.1, {"at": (0.1, 2.8, 4.5)}, 0.5),
    (7.2, {"at": (0.05, 2.82, 4.7)}, 1.0),
    (7.86, {"at": (0.25, 3.0, 3.6)}, 0.3),
    (8.45, {"at": (-0.6, 2.78, 3.9)}, 0.35),
    (9.1, {"at": (0.0, 2.8, 4.8)}, 0.2),
    (9.6, {"at": (-0.8, 2.85, 3.3)}, 0.3),
    (10.0, {"at": (0.8, 1.9, 17.5)}, 0.0),
    (12.3, {"at": (1.0, 1.9, 16.5)}, 2.0),
    (12.75, {"at": (1.3, -0.1, 8.0)}, 0.25),
    (13.3, {"at": (-0.1, 2.75, 3.7)}, 0.12),
    (14.05, {"at": (0.6, 2.7, 4.4)}, 0.3),
    (14.6, {"at": (1.1, 2.75, 3.6)}, 0.3),
    (14.95, {"at": (1.4, 1.9, 15.5)}, 0.0),
    (15.74, {"at": (0.9, 2.75, 4.6)}, 0.0),
    (16.15, {"at": (1.5, 2.3, 12.5)}, 0.0),
    (17.9, {"at": (1.5, 2.4, 11.8)}, 1.5),
    (18.0, {"at": (0.1, 2.82, 4.5)}, 0.0),
    (19.4, {"at": (-0.1, 2.85, 3.6)}, 0.8),
    (20.5, {"at": (0.05, 2.82, 4.6)}, 0.35),
    (24.2, {"at": (0.0, 2.75, 3.6)}, 0.4),
    (25.95, {"at": (0.05, 2.7, 4.4)}, 0.9),
    (26.0, {"at": (0.8, 2.0, 15.0)}, 0.0),
    (26.6, {"at": (0.0, 2.8, 4.6)}, 0.45),
    (28.9, {"at": (0.0, 2.75, 4.3)}, 0.3),
    (29.3, {"at": (-0.1, 2.6, 3.0)}, 0.25),
    (32.4, {"at": (0.1, 2.3, 9.0)}, 2.3),
    (32.5, {"at": (-0.25, 2.4, 1.9)}, 0.0),
    (33.55, {"at": (0.1, 1.9, 5.8)}, 0.0),
    (35.3, {"at": (0.7, 1.35, 4.2)}, 0.9),
    (37.1, {"at": (-0.75, 1.15, 3.5)}, 0.6),
    (38.0, {"at": (2.5, 1.15, 5.4)}, 0.0),
    (39.1, {"at": (2.45, 1.3, 5.6)}, 1.0),
    (40.6, {"at": (1.9, 2.5, 13.0)}, 1.2),
]


def extra_moves(s, t):
    """Small repeated movements on top of the track."""
    beat = t * 4
    if 6.7 < t < 7.2:
        s["hf"] = (0.7, 1.75 + 0.45 * math.sin(beat * math.pi * 2))
    if 8.38 < t < 8.97:  # the hand puts the bricks in their places
        level = (int(track(ROOM, t)["bricks"]) // 3) * 0.147 / 0.46
        s["hf"] = (0.9 if int(t * 24) % 2 else 0.6, 0.25 + min(level, 1.9))
    if 3.1 < t < 3.5:  # he asks
        s["open"] = 0.7 * max(0.0, math.sin(beat * math.pi * 2))
    if 10.3 < t < 13.2:  # he pulls the levers to the beat
        s["hf"] = (0.75 + 0.14 * math.sin(beat * math.pi), 1.3)
        s["hb"] = (0.7 - 0.14 * math.sin(beat * math.pi), 1.22)
        s["neck"] = (0.18 + 0.07 * math.sin(beat * math.pi), 1.76)
    if 13.8 < t < 15.6:  # he shouts and shakes his fist
        s["open"] = 0.9 * max(0.0, math.sin(beat * math.pi * 2))
        s["hb"] = (-0.4, 2.2 + 0.12 * math.sin(beat * math.pi * 4))
    if 26.7 < t < 27.9:
        s["open"] = 0.9 * max(0.0, math.sin(beat * math.pi * 2))
        s["hf"] = (0.86, 1.2 + 0.1 * math.sin(beat * math.pi * 2))
    if 34.45 < t < 35.0:
        s["hf"] = (0.45, 1.8 + 0.3 * math.sin(beat * math.pi * 4))
        s["hb"] = (0.4, 1.8 - 0.3 * math.sin(beat * math.pi * 4))
    if 37.2 < t < 38:  # slowly, with care
        s["hf"] = (1.0, 1.35 + 0.35 * math.sin(beat * math.pi))
    if 38.55 < t < 39:
        s["hf"] = (0.62 + 0.16 * math.sin(beat * math.pi), 0.32)
    if t >= 38:  # his legs swing like the legs of the house
        kick = 0.12 * math.sin(t * math.pi * 2)
        s["fb"], s["ff"] = (0.52 + kick, -0.32), (0.62 - kick, -0.28)
    if (t * 1.3) % 1 < 0.035 and not 28.9 < t < 33.5:
        s["lids"] = (1.0, 1.0)
    return s


def tenant_at(t):
    s = track(TENANT, t)
    e = 0.02
    speed = (track(TENANT, t + e)["x"] - track(TENANT, t - e)["x"]) / (2 * e)
    return extra_moves(walking(s, speed, s["x"]), t)


def house_at(t):
    h = track(HOUSE, t)
    beat = (t * 4) % 1
    loud = 2.0 if 31.4 < t < 33.6 else 1.0  # the house does not stop
    h["heart"] = (
        1 + loud * 0.09 * math.exp(-beat * 5) + 0.05 * math.exp(-((beat - 0.3) % 1) * 7)
    )
    return h


CUTS = (18, 26, 38)  # the tenant is in a new place
STEP = 1.7  # length of one step of the house


def steps(h, x0):
    """Feet of the walking house, measured from the body. One foot always stays on the ground."""
    x = h["x"]
    out = []
    for i, rest in enumerate((-1.15, 1.0)):
        phase = (x - x0) / STEP / 2 + i / 2
        n, u = math.floor(phase), phase % 1
        swing = ease((u - 0.5) * 2) if u > 0.5 else 0.0
        place = (n - i / 2 + swing) * 2 * STEP + x0 + rest * 0.85 + STEP / 2
        lift = 0.5 * math.sin(math.pi * swing) if u > 0.5 else 0.0
        out.append((place - x, place, lift))
    return out


def legs(h, t):
    """Hips and soles, measured from the body of the house (the change of the height is included)."""
    base = dom.ground(h["x"])
    if t < 10 or t > 14.9:
        soles = [(-1.15, -dom.SOLE), (1.0, -dom.SOLE)]
        moving = 0.0
    else:
        moving = ramp(t, 10.0, 10.5) * (1 - ramp(t, 14.6, 14.9))
        soles = []
        for rest, (dx, place, lift) in zip((-1.15, 1.0), steps(h, -14.0), strict=True):
            y = dom.ground(place) - base + lift
            if (
                rest > 0 and 12.5 < t < 14.2
            ):  # the knee is stuck: two tries, then nothing
                tries = (
                    max(0.0, math.sin((t - 12.5) / 0.5 * 2 * math.pi))
                    if t < 13.0
                    else 0.0
                )
                y += (
                    (0.3 + 0.3 * tries)
                    * ramp(t, 12.5, 12.55)
                    * (1 - ramp(t, 14.0, 14.2))
                )
            soles.append((blend(rest, dx, moving), -dom.SOLE + blend(0.0, y, moving)))
    hips = [(-1.15, 0.15), (1.0, 0.15)]
    s = h["sit"]
    if s:
        kick = 0.12 * s * math.sin(t * math.pi * 2)
        hips = [blend(hips[0], (2.0, 0.42), s), blend(hips[1], (1.9, 0.2), s)]
        soles = [
            blend(soles[0], (3.25 + kick, -0.8), s),
            blend(soles[1], (2.95 - kick, -1.0), s),
        ]
    return hips, soles


def draw(t, drawing):
    """Paper for bar t and the camera (x, y, width) in the world."""
    p = Paper(boil=drawing // 4 % 3)
    # The tenant moves in jumps: 6 poses each second. The house moves smoothly.
    step = t / drawing if drawing else 0
    tt = (drawing // 2) * 2 * step
    if any(tt < cut <= t for cut in CUTS):  # never show an old pose after a cut
        tt = t
    h, r = house_at(t), track(ROOM, t)
    h["dim"] = r["blinds"] < 0.03
    s = tenant_at(tt)
    bx = h["x"]
    bob = 0.0
    if 10 < t < 14.9:
        bob = 0.09 * math.sin((bx + 14) / STEP * 2 * math.pi)
    stand = dom.ground(bx) + dom.SOLE - 0.05 + bob
    by = blend(stand, dom.ground(bx) + 0.06, h["sit"]) + h["y"]
    cx, cy, width = track(CAMERA, t)["at"]
    cx, cy = cx + bx, cy + by
    night = 26 <= t < 38
    sun = max(0.0, (t - 38) / 3) if t >= 38 else None
    wide = width > 5.2

    dom.landscape(p, cx, night, width * 0.7, sun)
    if wide:
        dom.ridge(p, cx, width * 0.7)

    def people():
        dom.room(p, r)
        if 10 <= t < 18:
            dom.levers(p, t, t > 13.42)
        light = track(LIGHT, t)
        shown = light["w"] * min(1.0, r["blinds"] * 3)
        if 18 <= t < 26:
            for bar, x, y in HITS:
                if t > bar + 0.02:
                    dom.ghost(p, x, y)
            if t < 23.6 and shown > 0.05:
                dom.light(p, *light["at"], shown, bars=t > 19.7)
        if 22.6 < t < 25.9:
            dom.zebra(p, ramp(t, 22.6, 22.75))
        if t >= 38:
            return
        if s["rag"] == "pillow":
            dom.pillow(p, s["x"] - 1.0, F)
        start = tenant(p, s, tt)
        if t > 6.0 and s["y"] < 1.7:  # through the hole in the floor
            loose_thread(
                p,
                [
                    start,
                    (start[0] * 0.5 + 0.2, s["y"] + 0.03),
                    (0.36, 0.9),
                    (0.36, F),
                    (0.4, F + 0.3),
                    NAIL,
                ],
            )
        elif t > 6.0:
            thread(p, start, F, NAIL, taut=6.2 < tt < 6.6)
        if 23.6 <= t < 25.1 and shown > 0.05:
            dom.light(p, s["x"] - s["face"] * 0.13, F + 0.66, 0.5 * shown, bars=True)

    hips, soles = legs(h, t)

    knees = {}

    def paint_legs():
        for i in (0, 1):
            with p.at(bx, by, seed=f"leg{i}"):
                sole = (soles[i][0], soles[i][1] + (0 if h["sit"] else 0.05 - bob))
                knees[i] = dom.leg(p, hips[i], sole, i)

    if wide and h["sit"] < 0.3:
        paint_legs()
    with p.at(bx, by, h["tilt"], seed=f"house{drawing // 6 % 2}"):
        dom.body(p, h, t, people, night)
    if wide and h["sit"] >= 0.3:
        paint_legs()
    if h["flag"] > 0.02 and knees:
        with p.at(bx, by, seed="flag"):
            dom.flag(p, knees[1], h["flag"], h["sit"], t)
    if h["hand"] and wide:
        hx, hy = h["hand"]
        rub = (0.17 if t < 18 else 0.0) * math.sin(t * math.pi * 4)
        with p.at(bx, by, seed="arm"):
            dom.arm(p, (2.45, 2.5), (hx + rub, hy))
    if t >= 38:
        with p.at(bx, by, seed="knee"):
            start = tenant(p, s, tt)
            loose_thread(
                p,
                [start, (2.2, 0.75), (2.3, 1.9), (1.4, F + 0.05), (0.6, F + 0.1), NAIL],
            )
    return p, (cx, cy, width)
