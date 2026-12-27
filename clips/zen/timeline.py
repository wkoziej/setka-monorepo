"""Story timing for the zen clip, in bars. Pure Python: no bpy."""

from dataclasses import dataclass

VERSE = 2
CHORUS = 10  # hard cut: the dream ends, the room is back
CHORUSES = [10, 26, 42, 58]
CUTS = [10, 26]  # hard cuts back to the quiet room
BURST = 41.5  # the head cannot hold more
DUCK_LANDS = 42.05
HOLD = (50.6, 58)  # the breath stops in the air
BARS = 68
BREATH_BARS = 2  # one bar out, one bar in

# (start bar, size). The breath is visible on the paper, not in the dream.
EXHALES = [(0, 0.45), (2, 0.45), (18, 0.45), (34, 0.45), (66, 0.45)]
EXHALES += [(c + i, 1) for c in CHORUSES for i in (0, 2, 4, 6)]
EXHALES.sort()

# (start, end, text). Only for timing: the film has no captions.
VERSES = [
    [
        "gdy uprawiam zen",
        "to morzy mnie sen",
        "głośno krzyczę: nie!",
        "ale już we śnie",
    ],
    [
        "gdy na macie siadam",
        "to ze sobą gadam",
        "wewnętrzny słowotok",
        "myśli rwący potok",
    ],
    [
        "gdy chcę medytować",
        "cała moja głowa",
        "pełna jest myśli",
        "o niczym i o wszystkim",
    ],
    ["i oddech mi zapiera", "że tutaj i że teraz"] * 2,
]
REFRAIN = ["a oddech płynie", "teraz ciało siedzi tutaj", "pomyśl proszę"]
REFRAIN += ["o czym mówi ta nauka"]
LYRICS = [
    (VERSE + 2 * i, VERSE + 2 * i + 2, line)
    for i, line in enumerate(line for verse in VERSES for line in verse + REFRAIN)
]


def song_text():
    """All the lyrics as a note for the blend file."""
    blocks = []
    for i, verse in enumerate(VERSES, 1):
        blocks += [[f"Zwrotka {i}", *verse], ["Refren", *REFRAIN]]
    return "\n\n".join("\n".join(b) for b in blocks) + "\n"


EVENTS = {
    "enso": (0.2, 1.9),
    "first_nod": 3.6,
    "jerk": 4.35,  # the eyes open for a moment
    "asleep": 5.0,
    "water": 4.6,
    "afloat": 5.6,
    "under_water": 6.3,
    "scream_windup": 6.15,
    "scream": (6.4, 8.0),
    "no_leaves": 7.5,
    "last_no": 8.2,
    "no_pops": 9.2,
    "whale": (7.6, 10),
    # The chorus events are for the first chorus. The others repeat them.
    "mind_out": 12.05,
    "mind_back": 13.9,
    "asks": 14.1,
    "drop": 14.3,
    "drop_falls": 15.4,
    "splash": 15.65,
    "fish_up": 15.9,
    "question": 16.3,
    "eye_opens": 16.6,
    "question_pops": 17.2,
    "eye_closes": 17.4,
}


def breath_keys(start, end, empty, full):
    """[(bar, value)]: `full` at the end of each exhale."""
    half = BREATH_BARS / 2
    return [
        (start + i * half, full if i % 2 else empty)
        for i in range(round((end - start) / half) + 1)
    ]


# Verse 3. He chases the duck away, but it returns: (start, end) of each visit.
# The other thoughts have only a start.
THOUGHTS = {
    "duck": [(36.2, 37.0), (37.35, 38.1), (38.4, BURST)],
    "kettle": 38.7,
    "iron": 38.95,
    "bill": 39.2,
    "planet": 39.45,
    "dino": 39.7,
}

# Verse 4 and the last chorus: first the look, then the colours.
FINALE = {
    "sitter_wakes": 51.3,
    "duck_wakes": 52.1,
    "eyes_meet": 52.7,
    "smile": 53.4,
    "duck_colour": 54.1,
    "room": 54.8,
    "hand": (62.1, 63.2),  # he starts to ask, stops and gives up
}

# (bar, visible width, centre x, centre y). In the chorus the whole picture breathes.
CAMERA = [
    (0, 15.8, 0.3, 3.0),
    (4.4, 15, 0, 3.0),
    (5.8, 15, 0, 2.9),
    (6.3, 13.5, -0.4, 2.9),
    (6.45, 11.6, -0.6, 3.4),
    (7.5, 13.6, -0.1, 3.7),
    (8.9, 34, 1.5, 8.0),
    (9.98, 35, 1.5, 8.2),
    *((b, w, 0.4, 2.95) for b, w in breath_keys(10, 18, 15.5, 15.8)),
    # verse 2: the crowd, then the river
    (20, 15.6, 0.5, 3.0),
    (22.6, 19.5, 0.8, 3.7),
    (24.2, 20, 0.9, 3.8),
    (25.98, 18, 3.6, 3.6),
    *((b, w, 0.4, 2.95) for b, w in breath_keys(26, 34, 15.5, 15.8)),
    # verse 3: the head needs room
    (36, 15.4, 0, 3.1),
    (38, 18.5, -0.8, 4.2),
    (40.5, 21.5, -1.2, 5.0),
    (BURST, 21.5, -0.8, 5.3),
    (41.75, 20.5, -0.2, 4.9),
    (42.4, 15.5, 0.4, 2.95),
    (43, 15.8, 0.4, 2.95),
    *((b, w, 0.4, 2.95) for b, w in breath_keys(44, 50, 15.5, 15.8)),
    # verse 4: nothing moves, then a little closer. After that the camera is still.
    (55.5, 15.5, 0.4, 2.95),
    (57.8, 14.4, 0.7, 3.0),
    (59, 15.6, 0.4, 2.95),
    (66, 15.6, 0.4, 2.95),
    (68, 17.5, 0.4, 3.3),
]


@dataclass(frozen=True)
class Timeline:
    bpm: float = 70
    fps: int = 24

    @property
    def beat(self) -> float:
        """Frames per beat."""
        return 60 / self.bpm * self.fps

    def frame(self, bar: float) -> int:
        return 1 + round(bar * 4 * self.beat)

    @property
    def end(self) -> int:
        return self.frame(BARS) - 1
