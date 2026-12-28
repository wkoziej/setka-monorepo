"""The story: four tracks (tenant, room, house, camera) in bars, and the function that draws bar t."""

import math

import dom
from czas import blend, ease, ramp, track
from dom import FLOOR
from papier import BLACK, BLUE, WHITE, Paper, bend
from postac import (
    BEG,
    LIE,
    NORMAL,
    REACH,
    SEAT,
    SIT,
    STOOP,
    THREAT,
    cup,
    kettle,
    loose_thread,
    tenant,
    thread,
    walking,
)

F = FLOOR
NAIL = (0.44, 2.72)  # the sweater gets caught here
CROOKED = 10.0  # the angle of the picture, of the room and, at the end, of the tenant
SLIDE = {
    **NORMAL,
    "neck": (-0.1, 1.72),
    "hb": (-0.6, 1.9),
    "hf": (0.7, 2.0),
    "brow": -1.2,
    "nod": 8.0,
}
PUSH = {
    **NORMAL,
    "neck": (0.32, 1.7),
    "hb": (0.95, 1.5),
    "hf": (1.0, 1.65),
    "brow": 1.2,
    "nod": -4.0,
}
DRIVE = {
    **NORMAL,
    "face": 1,
    "rot": 0.0,
    "x": -0.35,
    "y": F,
    "walk": 1,
    "prop": None,
    "brow": 0.3,
    "hf": (0.75, 1.3),
    "hb": (0.7, 1.2),
    "rag": "B",
}
CLIMB = {
    **NORMAL,
    "face": -1,
    "walk": 0,
    "rag": None,
    "hf": (0.4, 2.1),
    "hb": (0.35, 1.5),
}
WORK = {  # on the shoe of the house
    **NORMAL,
    "face": -1,
    "x": 1.0,
    "y": 0.34,
    "walk": 0,
    "look": (1.0, 0.4),
    "nod": 8.0,
}
WRENCH = 0.62  # from the bolt to his hand
LOOSEN = 0.5

# Each hit of the hammer adds bars to the cage.
HITS = [22.1, 22.45, 22.75, 23.0, 23.22]


def hammering():
    keys = []
    for bar in HITS:
        keys += [
            (bar - 0.06, {"prop_rot": -5.0, "hf": (0.85, 1.6)}, 0.06),
            (bar, {"prop_rot": -75.0, "hf": (0.8, 1.45), "brow": 1.0}, 0.05),
        ]
    return keys


# Happiness. Its places are measured from the body of the house.
PERCH = (-0.82, 2.78)
WINDOW = (1.48, 2.72)
BIRD = [
    (0, {"at": WINDOW, "size": 0.0, "fade": 0.0, "face": -1}),
    (18.72, {"size": 0.55}, 0.06),
    (18.95, {"at": (1.2, 3.25)}, 0.2),
    (19.25, {"at": (1.0, 2.65)}, 0.25),
    # On his hand, see bird_at. Then in the cage.
    (20.7, {"at": PERCH, "face": 1}, 0.0),
    (21.47, {"fade": 0.34}, 0.02),
    (21.6, {"fade": 0.67}, 0.02),
    (21.72, {"fade": 1.0}, 0.02),
    # It gets out behind the bars and flies away over his head.
    (23.35, {"at": (-1.2, 2.85), "face": -1}, 0.12),
    (23.5, {"at": (-0.75, 3.3), "face": 1, "fade": 0.34}, 0.13),
    (23.8, {"at": (0.8, 3.2), "fade": 0.0}, 0.28),
    (23.98, {"at": WINDOW}, 0.16),
    (24.05, {"size": 0.0}, 0.05),
    # It comes back because nobody holds it.
    (38.85, {"at": (6.0, 3.6), "size": 0.62, "face": -1}, 0.0),
    (39.35, {"at": (3.0, 0.62)}, 0.5),
    # He took his hand back. Now it comes closer.
    (40.12, {"at": (2.9, 0.76)}, 0.05),
    (40.18, {"at": (2.8, 0.62)}, 0.05),
]


FEATHER = [
    (0, {"at": (-1.42, 2.74), "turn": 0.0}),
    (24.6, {"turn": 30.0}, 0.0),
    (25.5, {"at": (-1.42, F + 0.05), "turn": 0.0}, 0.9),
    # In his hand, see feather_at. Then in the picture.
    (27.98, {"at": (0.0, 3.0), "turn": 20.0}, 0.0),
    (28.62, {"at": (0.64, F + 0.05), "turn": 180.0}, 0.24),
]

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
    (
        6.7,
        {
            "face": 1,
            "prop": "roller",
            "prop_rot": 0.0,
            "hf": (0.7, 1.7),
            "mouth": 1.0,
            "brow": -0.4,
        },
        0.06,
    ),
    (7.25, {"x": 0.95}, 0.5),
    # He shuts the blinds.
    (7.4, {"prop": None, "hf": (0.85, 2.2), "rag": "B", "nod": 14.0}, 0.12),
    (7.6, {"hf": (0.8, 1.2)}, 0.12),
    # The picture is crooked. He makes it straight and the whole room leans.
    (7.75, {**NORMAL, "face": -1, "look": (0.6, 1.0), "brow": -1.2, "nod": 16.0}, 0.08),
    (7.88, {"x": 0.72, "hf": (0.6, 1.85), "brow": 0.4}, 0.12),
    (7.97, {"hf": (0.6, 2.25)}, 0.07),
    (8.18, {**SLIDE, "x": -0.95}, 0.18),
    # He pushes the room back and the picture is crooked again.
    (8.28, {**PUSH, "face": -1, "x": -1.1}, 0.08),
    (8.4, {"neck": (0.42, 1.68), "x": -1.2}, 0.1),
    (8.52, {**NORMAL, "face": 1, "look": (0.6, 1.0), "brow": -1.2, "nod": 16.0}, 0.05),
    (8.64, {"x": -0.72, "hf": (0.6, 1.85), "brow": 0.8}, 0.1),
    (8.71, {"hf": (0.6, 2.25)}, 0.05),
    (8.89, {**SLIDE, "x": 0.95}, 0.16),
    (8.98, {**PUSH, "face": 1, "x": 1.1}, 0.07),
    (9.08, {"neck": (0.42, 1.68), "x": 1.2}, 0.08),
    (9.2, {**NORMAL, "face": -1, "look": (0.6, 1.0), "brow": -1.2, "nod": 16.0}, 0.05),
    (9.38, {"x": 1.02, "nod": 8.0, "brow": 0.0}, 0.12),
    # He leans like the picture. Now it looks straight.
    (
        9.52,
        {
            "rot": CROOKED,
            "mouth": 1.5,
            "brow": -0.5,
            "hf": (0.3, 1.0),
            "hb": (0.1, 1.0),
            "nod": 4.0,
        },
        0.1,
    ),
    # Verse 2. He drives the house with levers.
    (10.0, {**DRIVE, "unravel": 0.18}, 0.0),
    (11.3, {"brow": 1.0, "mouth": -1.0, "look": (0.6, -1.0)}, 0.1),
    # Down the rope ladder. Outside, x and y are measured from the sole of the front leg.
    (12.2, {**CLIMB, "x": 1.33, "y": 2.0, "look": (0.6, -1.0)}, 0.0),
    (12.44, {"y": 0.36}, 0.22),
    (
        12.52,
        {**WORK, "prop": "oil", "prop_rot": 10.0, "x": 1.1, "hf": (0.85, 1.75)},
        0.07,
    ),
    (12.64, {"prop_rot": -24.0, "hf": (0.92, 2.1)}, 0.08),
    (12.82, {"prop_rot": 10.0, "hf": (0.75, 1.5), "mouth": 1.2, "brow": -0.3}, 0.08),
    # He rides on the shoe. The house walks like a new machine.
    (
        13.0,
        {
            "face": 1,
            "x": 0.8,
            "prop": None,
            "hf": (0.4, 1.0),
            "hb": (-0.35, 1.0),
            "nod": 10.0,
        },
        0.06,
    ),
    # This is not enough for him.
    (
        13.44,
        {
            "face": -1,
            "x": 0.95,
            "mouth": -1.0,
            "brow": 1.2,
            "look": (1.0, 0.4),
            "nod": 4.0,
        },
        0.05,
    ),
    (13.54, {"prop": "wrench", "prop_rot": -20.0, "hf": (0.85, 1.35)}, 0.05),
    (13.7, {**WORK, "prop": None, "brow": 1.2, "mouth": -1.0}, 0.03),
    (14.5, {"brow": -1.2, "open": 0.5, "nod": 10.0}, 0.03),
    # Up the ladder: measured from the body of the house.
    (
        14.6,
        {
            **CLIMB,
            "x": 2.33,
            "y": -1.7,
            "prop": None,
            "open": 0.0,
            "brow": 1.2,
            "look": (0.6, 0.6),
        },
        0.0,
    ),
    (14.88, {"y": 0.0}, 0.28),
    # The knee is stuck. He threatens the house.
    (
        14.9,
        {
            **THREAT,
            "x": 0.62,
            "y": F,
            "face": 1,
            "walk": 1,
            "open": 0.0,
            "fist": 1,
            "hf": (0.7, 0.72),
            "nod": -18.0,
            "look": (1.0, -1.0),
            "unravel": 0.2,
        },
        0.0,
    ),
    (15.1, {"x": 0.45}, 0.15),
    # The house sits down and throws him into the air.
    (
        15.88,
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
        15.97,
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
    # Verse 3. The light comes back. He hangs up a cage. It is still empty.
    (
        18.0,
        {
            **REACH,
            "face": -1,
            "x": -0.45,
            "walk": 1,
            "rag": None,
            "unravel": 0.35,
            "brow": -0.3,
            "mouth": 0.4,
        },
        0.0,
    ),
    (18.3, {"hf": (0.62, 1.9)}, 0.06),
    (18.66, {**NORMAL, "face": 1, "x": 0.5, "rag": "B", "nod": -4.0}, 0.32),
    # Happiness flies in through the window and sits down on his hand.
    (18.75, {"look": (1.0, 0.6), "nod": 12.0, "brow": -1.0}, 0.06),
    (19.1, {"hf": (0.98, 1.22), "mouth": 0.6, "look": (0.8, 0.8)}, 0.2),
    (19.45, {"mouth": 1.5, "brow": -0.6, "nod": 6.0, "look": (1.0, 0.2)}, 0.1),
    (19.85, {"mouth": -0.4, "brow": 0.4}, 0.06),
    # He wants to keep it for ever.
    (20.1, {"face": -1, "unravel": 0.38}, 0.05),
    (20.55, {"x": -0.3}, 0.42),
    (20.68, {"hf": (1.0, 1.35)}, 0.1),
    (20.85, {**NORMAL, "face": -1, "mouth": 1.4, "brow": 0.2}, 0.08),
    # He makes the cage beautiful.
    (21.05, {"rag": "F", "hf": (0.75, 1.7)}, 0.1),
    (
        21.42,
        {"x": -0.14, "hf": (0.3, 0.95), "mouth": -0.8, "brow": -1.0, "nod": 6.0},
        0.05,
    ),
    (
        21.98,
        {"x": -0.06, "rag": "B", "prop": "hammer", "prop_rot": 0.0, "hf": (0.8, 1.4)},
        0.06,
    ),
    *hammering(),
    (
        23.55,
        {"prop": None, "x": -0.25, "hf": (0.35, 0.95), "mouth": 1.4, "brow": 0.2},
        0.1,
    ),
    # The cage is perfect. It is empty.
    (24.35, {"neck": (0.34, 1.7), "nod": 4.0, "look": (1.0, 0.2), "mouth": 0.4}, 0.12),
    (
        24.65,
        {
            "neck": (0.02, 1.78),
            "nod": 12.0,
            "brow": -1.4,
            "mouth": -1.4,
            "open": 0.8,
            "unravel": 0.5,
        },
        0.05,
    ),
    (24.95, {"open": 0.0, "look": (0.8, -1.0), "nod": -12.0}, 0.1),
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
        25.55,
        {
            **SIT,
            "rag": None,
            "neck": (0.02, 1.2),
            "hf": (0.5, 0.14),
            "hb": (0.3, 0.12),
            "nod": -34.0,
            "lids": (1.0, 1.0),
            "brow": -0.6,
            "unravel": 0.55,
        },
        0.25,
    ),
    # Verse 4. Slowly he gets up. The feather is all that he has.
    (26.75, {"lids": (1.0, 0.0), "look": (0.3, 1.0)}, 0.03),
    (
        27.05,
        {
            **SIT,
            "rot": 0.0,
            "face": -1,
            "x": -0.55,
            "y": F,
            "lids": (0.0, 0.0),
            "brow": -1.0,
            "unravel": 0.62,
        },
        0.06,
    ),
    (27.3, {**NORMAL, "walk": 1, "x": -0.95, "look": (0.8, -1.0)}, 0.2),
    (27.42, {**STOOP, "hf": (0.85, 0.2), "hb": (0.2, 0.6)}, 0.08),
    (27.56, {**NORMAL, "hf": (0.6, 1.5), "look": (1.0, -0.2), "brow": -0.6}, 0.1),
    # His life must have a meaning: he puts it in the frame.
    (
        27.85,
        {"face": 1, "x": -0.48, "hf": (0.9, 1.95), "look": (0.8, 0.8), "nod": 10.0},
        0.25,
    ),
    (27.98, {"hf": (0.95, 2.05)}, 0.05),
    (28.2, {**NORMAL, "x": -0.95, "mouth": 1.2, "brow": -0.4, "nod": 8.0}, 0.15),
    (28.6, {"look": (0.8, -1.0), "nod": -10.0, "mouth": -1.0, "brow": 0.6}, 0.1),
    # Then he puts himself in the frame.
    (28.86, {"x": 0.0, "look": (0.6, 0.0), "nod": 4.0}, 0.24),
    (
        28.95,
        {
            "neck": (0.04, 1.84),
            "nod": 10.0,
            "mouth": 1.6,
            "brow": -0.4,
            "hf": (0.38, 0.95),
            "hb": (-0.4, 1.0),
        },
        0.06,
    ),
    (29.28, {"look": (0.0, 1.0), "mouth": -0.6}, 0.04),
    (
        29.4,
        {
            "neck": (0.0, 1.76),
            "nod": 24.0,
            "brow": 1.2,
            "mouth": -1.4,
            "hf": (0.98, 1.5),
            "hb": (-0.72, 1.5),
            "rag": None,
        },
        0.08,
    ),
    # Nothing happens. He is offended and lies down.
    (29.95, {**SIT, "face": -1, "x": -0.5, "open": 0.0, "brow": 1.0}, 0.12),
    (
        30.12,
        {
            **LIE,
            "rot": -90.0,
            "x": -0.85,
            "y": F + 0.17,
            "brow": 1.0,
            "mouth": -1.2,
            "lids": (1.0, 1.0),
            "hb": (0.26, 0.98),
            "hf": (0.3, 1.1),
            "unravel": 0.66,
        },
        0.14,
    ),
    (30.3, {"lids": (1.0, 0.0), "look": (-0.6, 0.8)}, 0.03),
    (30.45, {"lids": (1.0, 1.0)}, 0.03),
    # The steam comes to his nose.
    (32.55, {"nod": 12.0, "brow": 0.2}, 0.1),
    (32.7, {"lids": (1.0, 0.0), "look": (0.4, 1.0)}, 0.03),
    (32.9, {"lids": (1.0, 1.0), "brow": 1.0, "nod": 0.0}, 0.05),
    (33.12, {"lids": (0.0, 0.0), "brow": -0.8, "nod": 12.0, "mouth": 0.2}, 0.05),
    # He gets up because he wants to.
    (33.45, {**SIT, "rot": 0.0, "x": -0.5, "y": F, "look": (0.4, 0.0)}, 0.06),
    (
        33.68,
        {**NORMAL, "face": 1, "walk": 1, "rag": "B", "brow": -0.8, "look": (0.8, -1.0)},
        0.15,
    ),
    (34.0, {"x": 0.42, "unravel": 0.72}, 0.3),
    (34.42, {"y": 0.4, "walk": 0, "hf": (0.45, 1.9), "hb": (0.4, 1.4)}, 0.4),
    (34.55, {**NORMAL, "walk": 1, "x": 0.55}, 0.1),
    # Tea. He takes the cup and the house pours.
    (34.68, {"hf": (0.98, 1.2), "look": (1.0, -0.6)}, 0.08),
    (
        34.78,
        {
            "prop": "cup",
            "prop_rot": 0.0,
            "hf": (0.85, 1.25),
            "look": (0.9, 1.0),
            "nod": 8.0,
        },
        0.06,
    ),
    (35.3, {"look": (0.8, -0.6), "mouth": 0.6, "nod": -4.0}, 0.05),
    (35.46, {"hf": (0.62, 1.5), "mouth": 0.9, "brow": -0.4}, 0.07),
    # One cup for the heart.
    (35.8, {"face": -1, "x": -0.2, "unravel": 0.8, "look": (1.0, 0.0)}, 0.3),
    (35.92, {**STOOP, "hf": (0.88, 0.2), "hb": (0.2, 0.6)}, 0.08),
    (
        36.06,
        {
            **NORMAL,
            "prop": None,
            "x": -0.12,
            "look": (0.8, 0.8),
            "nod": 10.0,
            "brow": -1.0,
        },
        0.1,
    ),
    # His cloth stays on the heart.
    (36.2, {"rag": "F", "x": -0.3, "hf": (0.95, 1.5), "nod": 0.0, "mouth": 0.4}, 0.12),
    (36.6, {"rag": None, "hf": (0.98, 1.3)}, 0.03),
    # Upstairs. He looks at the cage, takes the bars away and opens the blinds.
    (
        36.85,
        {
            **NORMAL,
            "face": -1,
            "x": -0.12,
            "y": F,
            "rag": None,
            "look": (1.0, 0.2),
            "nod": 4.0,
            "brow": -0.8,
        },
        0.0,
    ),
    (36.98, {"hf": (0.85, 1.8), "x": -0.2}, 0.05),
    (37.03, {"hf": (0.5, 0.95)}, 0.04),
    (37.08, {"hf": (0.85, 1.8)}, 0.04),
    (37.13, {"hf": (0.5, 0.95)}, 0.04),
    (37.18, {"hf": (0.85, 1.8)}, 0.04),
    (37.23, {"hf": (0.5, 0.95), "nod": -6.0}, 0.04),
    (37.54, {**NORMAL, "face": 1, "x": 0.86, "hf": (0.85, 1.2)}, 0.3),
    (37.68, {"hf": (0.85, 2.2), "nod": 14.0, "mouth": 0.8}, 0.1),
    # Outside. He loosens the knee.
    (
        38.0,
        {
            **NORMAL,
            **SEAT,
            "face": 1,
            "x": 2.06,
            "y": 0.52,
            "walk": 0,
            "rag": None,
            "hf": (0.6, 0.4),
            "hb": (0.5, 0.4),
            "nod": -14.0,
            "look": (0.8, -1.0),
            "mouth": 0.0,
            "brow": -0.8,
            "unravel": 0.88,
        },
        0.0,
    ),
    (38.75, {"x": 2.3, "hf": (0.6, 0.12), "hb": (-0.1, 0.25), "mouth": 0.4}, 0.12),
    (39.1, {"nod": 16.0, "look": (1.0, 0.8), "brow": -0.6}, 0.12),
    (39.4, {"nod": -4.0, "look": (1.0, -0.6), "mouth": 1.0}, 0.1),
    # He could catch it. He takes his hand back.
    (39.58, {"hf": (0.98, 0.72)}, 0.12),
    (39.88, {"hf": (0.42, 0.22), "look": (1.0, -0.2), "mouth": 0.6}, 0.16),
    (40.3, {"mouth": 1.4, "nod": 2.0, "look": (0.8, -0.5)}, 0.1),
]

ROOM = [
    (0, dom.ROOM),
    (4.35, {"plant_r": (0.85, 0.0)}, 0.2),
    (5.15, {"plant_l": (-0.85, 0.0)}, 0.33),
    (5.85, {"frame": (0.0, 2.98, 9.0)}, 0.25),
    (6.0, {"frame": (0.0, 2.98, -6.0)}, 0.1),
    (6.1, {"frame": (0.0, 2.98, 0.0)}, 0.1),
    (6.42, {"frame": (0.0, 2.98, CROOKED)}, 0.05),  # the thread pulls it
    (7.25, {"stripes": 1.95}, 0.5),
    (7.5, {"blinds": 0.0}, 0.1),
    (7.97, {"frame": (0.0, 2.98, 0.0)}, 0.07),
    (8.4, {"frame": (0.0, 2.98, -CROOKED)}, 0.1),
    (8.71, {"frame": (0.0, 2.98, 0.0)}, 0.05),
    (9.08, {"frame": (0.0, 2.98, CROOKED)}, 0.08),
    (18.0, {"cage": 1.0}, 0.0),
    (18.6, {"blinds": 1.0}, 0.35),
    (20.8, {"bars": 1.0}, 0.02),
    *[(bar + 0.02, {"bars": 2.0 + i}, 0.01) for i, bar in enumerate(HITS)],
    (25.9, {"blinds": 0.0}, 0.15),
    (37.0, {"bars": 4.0}, 0.01),
    (37.1, {"bars": 2.0}, 0.01),
    (37.2, {"bars": 0.0}, 0.01),
    (37.66, {"blinds": 1.0}, 0.08),
]

HOUSE = [
    (0, {**dom.STAND, "loose": 0.0, "x": -14.0, "wrench": -16.0, "lids": (1.0, 1.0)}),
    (0.5, {"lids": (0.7, 1.0)}, 0.12),
    (0.75, {"lids": (1.0, 1.0)}, 0.1),
    (1.0, {"lids": (0.5, 0.45), "look": (0.0, 0.2)}, 0.15),
    (1.3, {"look": (-0.7, -0.6)}, 0.12),
    (7.99, {"tilt": CROOKED}, 0.08),
    (8.4, {"tilt": 0.0, "look": (0.6, -0.6)}, 0.1),
    (8.73, {"tilt": -CROOKED}, 0.06),
    (9.08, {"tilt": 0.0}, 0.08),
    (10.0, {"tilt": 1.5}, 0.0),
    (10.3, {"look": (0.8, -0.2)}, 0.2),
    (12.15, {"x": -4.0, "look": (0.6, -1.0), "lids": (0.3, 0.25)}, 1.85),
    (12.3, {"tilt": 0.0}, 0.1),
    (12.95, {"lids": (0.5, 0.45), "look": (0.8, -0.2)}, 0.1),
    (13.4, {"x": -2.0}, 0.4),
    # The wrench: three pulls. The house does not like them.
    (13.72, {"wrench": -16.0, "look": (0.6, -1.0)}, 0.02),
    (13.88, {"wrench": -46.0, "bolt": -30.0}, 0.08),
    (13.98, {"wrench": -16.0}, 0.06),
    (14.1, {"wrench": -46.0, "bolt": -80.0, "lids": (0.05, 0.0)}, 0.08),
    (14.36, {"wrench": -16.0}, 0.06),
    (14.5, {"wrench": -44.0, "bolt": -118.0}, 0.12),
    (14.55, {"lids": (0.0, 0.0)}, 0.05),
    (15.1, {"x": 0.0, "tilt": 2.0}, 0.48),
    (15.3, {"lids": (0.3, 0.25), "look": (0.8, -1.0), "tilt": 5.0}, 0.15),
    # It stops at the edge and sits down.
    (15.44, {"tilt": 6.0, "lids": (0.05, 0.0)}, 0.08),
    (15.85, {"sit": 1.0, "tilt": 2.0, "lids": (0.95, 0.95)}, 0.4),
    (15.86, {"hand": (2.55, 2.1)}, 0.0),
    (16.4, {"hand": (2.75, 0.72), "lids": (0.6, 0.55), "look": (0.9, -1.0)}, 0.4),
    (17.0, {"look": (-0.2, -1.0), "lids": (0.45, 0.4)}, 0.3),
    (17.7, {"lids": (0.88, 0.85)}, 0.2),
    (18.0, {"look": (0.0, -1.0)}, 0.1),
    (26.0, {"look": (0.0, -1.0), "lids": (0.5, 0.45)}, 0.0),
    (30.55, {"lids": (0.3, 0.25), "look": (0.5, -1.0)}, 0.08),
    # The house does what it can: it makes tea.
    (30.95, {"hand": (1.8, 0.92)}, 0.35),
    (31.05, {"boil": 0.6}, 0.04),
    (31.2, {"boil": 1.0}, 0.1),
    (31.5, {"hand": (2.75, 0.72)}, 0.25),
    (32.35, {"steam": 1.0}, 0.8),
    (33.5, {"lids": (0.2, 0.15)}, 0.1),
    (34.3, {"steam": 0.0}, 0.35),
    (34.7, {"hand": (1.42, 1.7), "boil": 0.0}, 0.3),
    (34.71, {"cup": 0}, 0.0),
    (34.96, {"pour": 1.0}, 0.12),
    (35.28, {"pour": 1.0}, 0.1),
    (35.4, {"pour": 0.0}, 0.1),
    (35.75, {"hand": (2.75, 0.72)}, 0.3),
    (35.92, {"cup": 2}, 0.0),
    (36.57, {"patch": 1}, 0.0),
    (36.8, {"lids": (0.8, 0.78)}, 0.2),
    (
        38.0,
        {
            "hand": None,
            "wrench": 118.0,
            "lids": (0.2, 0.15),
            "look": (0.9, -1.0),
        },
        0.0,
    ),
    (38.2, {"wrench": 160.0, "bolt": -60.0}, 0.1),
    (38.28, {"wrench": 118.0}, 0.05),
    (38.44, {"wrench": 160.0, "bolt": 0.0}, 0.1),
    (38.62, {"loose": 1.0, "lids": (0.95, 0.95)}, 0.14),
    (39.3, {"lids": (0.4, 0.35), "look": (1.0, -0.6)}, 0.2),
    (40.75, {"lids": (0.72, 0.7)}, 0.4),
]

KNEE = (1.45, -0.95, 3.7)
CAMERA = [  # centre x, centre y, width; measured from the body of the house
    (0, {"at": (0.0, 4.5, 3.6)}),
    (2.0, {"at": (-0.35, 2.85, 4.9)}, 0.6),
    (3.4, {"at": (-0.55, 2.8, 3.7)}, 1.2),
    (4.1, {"at": (0.1, 2.8, 4.5)}, 0.5),
    (6.3, {"at": (-0.2, 2.72, 2.6)}, 0.0),  # the sweater is caught
    (6.68, {"at": (0.05, 2.82, 4.6)}, 0.0),
    (7.2, {"at": (0.05, 2.82, 4.7)}, 0.5),
    (7.75, {"at": (0.05, 2.8, 4.3)}, 0.3),
    (9.3, {"at": (0.1, 2.8, 4.3)}, 0.1),
    (9.6, {"at": (0.35, 2.8, 3.6)}, 0.25),
    (10.0, {"at": (0.8, 1.9, 17.5)}, 0.0),
    (12.15, {"at": (1.0, 1.9, 16.5)}, 1.8),
    (12.2, {"at": (1.7, -0.75, 4.6)}, 0.0),
    (12.5, {"at": KNEE}, 0.25),
    (13.0, {"at": (1.2, 0.6, 11.0)}, 0.0),
    (13.42, {"at": KNEE}, 0.0),
    (14.12, {"at": (0.0, 4.55, 4.4)}, 0.0),  # it hurts. He does not look.
    (14.36, {"at": (1.45, -0.95, 3.2)}, 0.0),
    (14.6, {"at": (1.4, 0.8, 11.5)}, 0.0),
    (14.9, {"at": (0.7, 2.75, 4.2)}, 0.0),
    (15.38, {"at": (1.4, 1.9, 14.0)}, 0.0),
    (16.15, {"at": (1.5, 2.3, 12.5)}, 0.4),
    (17.9, {"at": (1.5, 2.4, 11.8)}, 1.5),
    (18.0, {"at": (0.1, 2.82, 4.5)}, 0.0),
    (19.3, {"at": (0.65, 2.85, 3.4)}, 0.5),
    (20.65, {"at": (-0.4, 2.82, 3.3)}, 0.6),
    (21.4, {"at": (-0.84, 2.89, 1.15)}, 0.0),  # the bird turns into a zebra
    (22.06, {"at": (-0.55, 2.84, 3.1)}, 0.0),
    (23.0, {"at": (-0.5, 2.84, 3.0)}, 0.9),
    (23.4, {"at": (0.0, 2.84, 4.3)}, 0.25),
    (24.5, {"at": (-0.45, 2.78, 3.2)}, 0.3),
    (25.95, {"at": (-0.2, 2.72, 4.0)}, 0.9),
    (26.0, {"at": (0.8, 2.0, 15.0)}, 0.0),
    (26.65, {"at": (-0.45, 2.55, 3.6)}, 0.4),
    (27.95, {"at": (-0.35, 2.78, 3.4)}, 0.6),
    (28.9, {"at": (0.0, 2.9, 2.9)}, 0.4),
    (29.3, {"at": (0.0, 2.8, 4.2)}, 0.1),
    (30.05, {"at": (-0.1, 2.6, 3.6)}, 0.3),
    (30.5, {"at": (0.9, 2.5, 11.0)}, 0.0),
    (30.76, {"at": (1.45, 1.05, 3.2)}, 0.0),
    (31.45, {"at": (0.6, 1.85, 4.2)}, 0.0),
    (32.35, {"at": (0.3, 2.3, 3.4)}, 0.8),
    (32.42, {"at": (0.2, 2.45, 1.9)}, 0.0),
    (33.35, {"at": (0.1, 2.3, 5.0)}, 0.0),
    (34.55, {"at": (0.9, 1.3, 3.5)}, 0.8),
    (35.85, {"at": (-0.7, 1.1, 3.1)}, 0.35),
    (36.85, {"at": (0.0, 2.82, 4.0)}, 0.0),
    (38.0, {"at": (2.4, 0.95, 3.7)}, 0.0),
    (38.9, {"at": (2.5, 1.15, 4.6)}, 0.35),
    (39.95, {"at": (2.45, 1.2, 4.4)}, 0.4),
    (40.7, {"at": (1.9, 2.55, 11.4)}, 0.7),
]


def extra_moves(s, t):
    """Small repeated movements on top of the track."""
    beat = t * 4
    if 6.7 < t < 7.2:
        s["hf"] = (0.98, 1.55 + 0.4 * math.sin(beat * math.pi * 2))
    if 3.1 < t < 3.5:  # he asks
        s["open"] = 0.7 * max(0.0, math.sin(beat * math.pi * 2))
    if 12.2 <= t < 12.42 or 14.6 <= t < 14.9:
        s["hf"] = (0.4, 1.8 + 0.3 * math.sin(beat * math.pi * 4))
        s["hb"] = (0.35, 1.8 - 0.3 * math.sin(beat * math.pi * 4))
    if 10 <= t < 12.2:  # he pulls the levers to the beat
        s["hf"] = (0.75 + 0.14 * math.sin(beat * math.pi), 1.3)
        s["hb"] = (0.7 - 0.14 * math.sin(beat * math.pi), 1.22)
        s["neck"] = (0.18 + 0.07 * math.sin(beat * math.pi), 1.76)
    if 14.9 <= t < 15.7:  # he shouts and shakes his fist
        s["open"] = 0.9 * max(0.0, math.sin(beat * math.pi * 2))
        s["hb"] = (-0.4, 2.2 + 0.12 * math.sin(beat * math.pi * 4))
    if 21.05 < t < 21.35:  # he polishes the cage
        s["hf"] = (0.8, 1.6 + 0.35 * math.sin(beat * math.pi * 2))
    if 29.4 < t < 29.85:  # he demands an answer
        s["open"] = 0.9 * max(0.0, math.sin(beat * math.pi * 2))
    if 30.15 < t < 33.3:  # he is only offended: he breathes and taps his foot
        s["ff"] = (0.12 + 0.12 * max(0.0, math.sin(beat * math.pi * 2)), -0.05)
        s["hem"] = (0.03 * math.sin(beat * math.pi / 2), 0.75)
    if 34.05 < t < 34.42:
        s["hf"] = (0.45, 1.8 + 0.3 * math.sin(beat * math.pi * 4))
        s["hb"] = (0.4, 1.8 - 0.3 * math.sin(beat * math.pi * 4))
    if 36.2 < t < 36.57:  # slowly, with care
        s["hf"] = (0.98, 1.4 + 0.2 * math.sin(beat * math.pi * 2))
    if t >= 38:  # his legs swing like the legs of the house
        kick = 0.12 * math.sin(t * math.pi * 2)
        s["fb"], s["ff"] = (0.52 + kick, -0.32), (0.62 - kick, -0.28)
    if (t * 1.3) % 1 < 0.035 and not 30 < t < 33.3:
        s["lids"] = (1.0, 1.0)
    return s


def tenant_at(t):
    s = track(TENANT, t)
    e = 0.02
    speed = (track(TENANT, t + e)["x"] - track(TENANT, t - e)["x"]) / (2 * e)
    return extra_moves(walking(s, speed, s["x"]), t)


def hand_of(s):
    return (s["x"] + s["face"] * s["hf"][0] * 0.46, s["y"] + s["hf"][1] * 0.46)


def pot(pour):
    """Place and rotation of the kettle: on the stove, or over his cup."""
    return 1.42 + 0.2 * pour, 0.95 + 0.3 * pour, 32.0 * pour


def on_pot(pour, x, y):
    px, py, turn = pot(pour)
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return px + x * c - y * s, py + x * s + y * c


def spout_of(pour):
    return on_pot(pour, -0.47, 0.33)


def bird_at(t, s):
    b = track(BIRD, t)
    if 19.25 <= t < 20.7:
        x, y = hand_of(s)
        b["at"] = (x + s["face"] * 0.06, y + 0.03)
        b["face"] = -s["face"]
    return b


def feather_at(t, s):
    f = track(FEATHER, t)
    if 27.42 <= t < 27.98:
        x, y = hand_of(s)
        f["at"], f["turn"] = (x + s["face"] * 0.05, y + 0.08), 60.0
    return f


def paint_bird(p, s, t):
    b = bird_at(t, s)
    if b["size"] < 0.05:
        return
    a, c = track(BIRD, t - 0.02)["at"], track(BIRD, t + 0.02)["at"]
    flies = math.dist(a, c) > 0.012 and not 19.25 <= t < 20.75
    song = (19.4 < t < 21.35 or t > 39.6) and (t * 4) % 1 < 0.5
    flap = int(t * 30) % 2 == 0 if flies else None
    dom.bird(p, *b["at"], b["size"], b["fade"], b["face"], flap, song, t)


def house_at(t):
    h = track(HOUSE, t)
    beat = (t * 4) % 1
    loud = 2.0 if 31.4 < t < 33.1 or 36.57 < t < 36.85 else 1.0  # the house answers
    h["heart"] = (
        1 + loud * 0.09 * math.exp(-beat * 5) + 0.05 * math.exp(-((beat - 0.3) % 1) * 7)
    )
    return h


def outside(t):
    """He stands on the shoe of the house and repairs the knee."""
    return 12.2 <= t < 14.9


def knee_of(h, t):
    hips, soles = legs(h, t)
    x, y = soles[1]
    return bend(hips[1], (x, y + 0.5), 0.86, 0.86, 1)


def with_wrench(s, h, t):
    """The hand holds the wrench."""
    if t >= 38:
        kx, ky = knee_of(h, t)
        a = math.radians(h["wrench"])
        x, y = kx + LOOSEN * math.cos(a), ky + LOOSEN * math.sin(a)
        hand = ((x - s["x"]) / 0.46, (y - s["y"]) / 0.46)
        return {**s, "hf": hand, "hb": (hand[0] - 0.12, hand[1] + 0.05)}
    sole = legs(h, t)[1][1]
    kx, ky = knee_of(h, t)
    a = math.radians(h["wrench"])
    x, y = kx + WRENCH * math.cos(a), ky + WRENCH * math.sin(a)
    hand = ((sole[0] + s["x"] - x) / 0.46, (y - sole[1] - s["y"]) / 0.46)
    return {
        **s,
        "hf": hand,
        "hb": (hand[0] - 0.12, hand[1] - 0.05),
        "rag": None,
        "prop": None,
    }


CUTS = (10, 12.2, 14.6, 14.9, 18, 26, 36.85, 38)  # the tenant is in a new place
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
    if t < 10 or t > 15.1:
        soles = [(-1.15, -dom.SOLE), (1.0, -dom.SOLE)]
    else:
        moving = (
            ramp(t, 10.0, 10.5) * (1 - ramp(t, 11.95, 12.15))
            + ramp(t, 13.0, 13.1) * (1 - ramp(t, 13.3, 13.4))
            + ramp(t, 14.6, 14.65) * (1 - ramp(t, 15.0, 15.1))
        )
        soles = []
        for rest, (dx, place, lift) in zip((-1.15, 1.0), steps(h, -14.0), strict=True):
            y = dom.ground(place) - base + lift
            if rest > 0 and t >= 14.5:  # the stiff leg: the house pulls it along
                dx, y = rest + 0.1, 0.0
            soles.append((blend(rest, dx, moving), -dom.SOLE + blend(0.0, y, moving)))
    hips = [(-1.15, 0.15), (1.0, 0.15)]
    s = h["sit"]
    if s:
        stiff = 1 - h["loose"]  # the tightened leg cannot bend
        kick = 0.12 * s * math.sin(t * math.pi * 2)
        hips = [blend(hips[0], (2.0, 0.42), s), blend(hips[1], (1.9, 0.2), s)]
        soles = [
            blend(soles[0], (3.25 + kick, -0.8), s),
            blend(soles[1], blend((2.95 - kick, -1.0), (3.58, -0.28), stiff), s),
        ]
    return hips, soles


def repair(p, s, h, t, tt, body, knee, sole):
    """The knee with its bolt, and the tenant when he works on it."""
    with p.at(*body, seed="repair"):
        dom.bolt(p, knee, h["bolt"])
        beat = (t * 4) % 1
        if 11.2 < t < 12.45 and beat < 0.5:  # it squeaks
            dom.rays(p, knee, 0.42, 0.72, BLACK, (-40, 0, 40, 140, 180, 220))
        if 12.8 < t < 13:  # it shines
            dom.rays(p, knee, 0.36, 0.56, WHITE, (60, 100, 140, 180))
        if 14.42 < t < 15.1 or 15.9 < t < 16.4:  # it is stuck
            dom.rays(p, knee, 0.4, 0.85, BLACK, range(20, 380, 45))
        if 38 <= t < 38.5:
            dom.wrench(p, knee, h["wrench"], LOOSEN)
        if 12.2 <= t < 15.1:
            dom.rope_ladder(p, 2.2, 0.1, -1.6)
        if not outside(t):
            return
        if 13.7 <= t < 14.6:
            s = with_wrench(s, h, t)
            dom.wrench(p, knee, h["wrench"], WRENCH)
        elif 12.64 <= t < 12.8:  # one drop
            u = (t - 12.64) / 0.16
            p.spot(knee[0] + 0.16, knee[1] + 0.2 - 0.18 * u, 0.045, BLACK)
        with p.at(*(sole if t < 14.6 else (0.0, 0.0))):
            start = tenant(p, s, tt)
            if t < 14.6:
                end = (2.5 - sole[0], 0.2 - sole[1])  # the edge of the house
                pts = [
                    start,
                    (start[0] + 0.4, start[1] - 0.1),
                    (end[0] + 0.12, end[1] - 0.5),
                    end,
                ]
            else:
                pts = [start, (start[0] + 0.3, start[1] - 0.1), (2.55, 0.0), (2.5, 0.2)]
            loose_thread(p, pts)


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
    if h["pour"]:
        h["kettle"] = 0
    s = tenant_at(tt)
    bx = h["x"]
    bob = 0.0
    if 10 < t < 15.1:
        bob = 0.09 * math.sin((bx + 14) / STEP * 2 * math.pi)
    stand = dom.ground(bx) + dom.SOLE - 0.05 + bob
    by = blend(stand, dom.ground(bx) + 0.06, h["sit"]) + h["y"]
    cx, cy, width = track(CAMERA, t)["at"]
    cx, cy = cx + bx, cy + by
    night = 26 <= t < 38
    sun = max(0.0, (t - 38) / 3) if t >= 38 else None
    wide = width > 5.2

    dom.landscape(p, cx, night, width * 0.7, sun)
    if wide or outside(t) or t >= 38:
        dom.ridge(p, cx, width * 0.7)

    def people():
        dom.room(p, r)
        if 10 <= t < 12.2:
            dom.levers(p, t)
        caged = 20.7 <= t < 23.25
        if caged:
            paint_bird(p, s, t)
        if r["cage"] > 0.02:
            dom.cage(p, r["cage"], r["bars"], 23.2 < t < 37.2)
        if t >= 38:
            f = track(FEATHER, t)
            dom.feather(p, *f["at"], f["turn"])
        if t >= 38 or outside(t):
            return
        if t > 30:
            dom.feather(p, *feather_at(tt, s)["at"], feather_at(tt, s)["turn"])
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
            tenant(p, s, tt)  # the thread is behind him
        elif t > 6.0:
            thread(p, start, F, NAIL, taut=6.2 < tt < 6.6)
        if 24.6 <= t <= 30:
            f = feather_at(tt, s)
            dom.feather(p, *f["at"], f["turn"])
        if h["cup"] == 1:
            cup(p, 1.07, 0.94, 0.6)
        if h["pour"]:
            x, y, turn = pot(h["pour"])
            with p.at(x, y, turn):
                kettle(p, 0.0, 0.0)
            if h["pour"] > 0.95:
                x, y = spout_of(h["pour"])
                p.brush([(x, y), (x - 0.02, y - 0.16)], 0.035, BLUE, 0, 3)
        if h["steam"] > 0.05:
            dom.steam(p, h["steam"], t)
        if 18 <= t < 26 and not caged:
            paint_bird(p, s, t)

    hips, soles = legs(h, t)

    knees = {}

    def paint_legs():
        for i in (0, 1):
            with p.at(bx, by, seed=f"leg{i}"):
                sole = (soles[i][0], soles[i][1] + (0 if h["sit"] else 0.05 - bob))
                knees[i] = dom.leg(p, hips[i], sole, i)

    helps = (
        30.4 < t < 31.45 or 34.4 < t < 35.8
    )  # the hand of the house is in the kitchen
    legs_seen = wide or outside(t) or t >= 38
    if legs_seen and h["sit"] < 0.8:
        paint_legs()
    with p.at(bx, by, h["tilt"], seed=f"house{drawing // 6 % 2}"):
        dom.body(p, h, t, people, night)
        if t >= 38:  # the side door is open: he sits in it
            p.cut([(1.94, 0.3), (2.66, 0.28), (2.7, 1.82), (1.96, 1.8)], dom.NIGHT, 1)
    if legs_seen and h["sit"] >= 0.8:
        paint_legs()
    if t >= 10 and knees:
        repair(p, s, h, t, tt, (bx, by), knees[1], soles[1])
    if h["hand"] and (wide or helps):
        hx, hy = h["hand"]
        if h["pour"]:
            hx, hy = on_pot(h["pour"], 0.0, 0.55)
            hy += 0.2
        rub = (0.17 if t < 18 else 0.0) * math.sin(t * math.pi * 4)
        with p.at(bx, by, seed="arm"):
            dom.arm(p, (2.45, 2.5), (hx + rub, hy))
    if t >= 38:
        if t < 38.55:
            s = with_wrench(s, h, t)
        with p.at(bx, by, seed="knee"):
            start = tenant(p, s, tt)
            loose_thread(
                p,
                [
                    start,
                    (1.92, 0.7),
                    (1.96, 1.8),
                    (1.4, F + 0.05),
                    (0.6, F + 0.1),
                    NAIL,
                ],
            )
    if t >= 38:
        with p.at(bx, by):
            paint_bird(p, s, t)
    return p, (cx, cy, width)
