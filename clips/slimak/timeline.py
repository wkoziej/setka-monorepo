"""Story timing for the snail clip, in bars. Pure Python: no bpy.

All tables use story bars. In the cutaways the story clock slows down (see HOLDS),
so the film is longer than the story: use film_bar() to find the bar in the song.

One lap around the planet is one season and one stage of life.
The snail moves at a constant speed. The last frame leads into the first one.
"""

from dataclasses import dataclass

LAP = 5  # bars for one lap
BARS = 25
HOME_DEG = 130  # degrees clockwise from the start: the place where somebody waits

# (bar, visible width). The camera moves away between the visits.
CAMERA = [
    (0, 14),
    (0.8, 14),
    (1.8, 13),
    (2.6, 14),
    (4.2, 26),
    (6, 15),
    (7.6, 15),
    (9.2, 32),
    (11, 15),
    (12.6, 15),
    (14.2, 26),
    (16, 13),
    (18.1, 13),
    (18.9, 20),
    (20.1, 50),
    (21.6, 50),
    (24, 14),
    (25, 14),
]

SEASONS = [
    (0, "spring"),
    (3.2, "spring"),
    (5.2, "summer"),
    (8.2, "summer"),
    (10.2, "autumn"),
    (13.4, "autumn"),
    (15.4, "winter"),
    (19.6, "winter"),
    (22.5, "spring"),
    (25, "spring"),
]

# Length of the visible rainbow spiral in laps. In spring the old part disappears.
TRAIL = [(0, 0.8), (20.5, 4.9), (24.3, 0.8), (25, 0.8)]
TRAIL_COLOUR_CYCLES = (
    8  # whole rainbows in the clip; an integer keeps the loop seamless
)

# (start bar, end bar). They happen next to the snail. The snail does not notice.
ADVENTURES = {
    "frog": (2.8, 4.4),
    "crow": (5.3, 6.45),
    "train": (7.5, 9.9),
    "storm": (12.3, 14.0),
    "snowball": (17.95, 18.95),
    "rocket": (19.7, 21.9),
}

STRIKE = 13.0  # lightning

# Cutaways: what others see and the snail does not. (start bar, end bar)
SHOTS = {
    "waiting": (1.78, 2.7),
    "train_window": (8.5, 9.15),
    "eye": (12.75, 13.2),
    "empty_shell": (16.72, 17.8),
    "porthole": (20.4, 21.2),
}

# Extra film time for each cutaway, in bars: 1.6 bars = 4 s at 96 BPM.
# (story start, story end, extra bars). In the shots at home the story slows down
# only after the snail has left the picture, so the snail itself never slows down there.
HOLDS = [
    (2.25, 2.7, 1.6),
    (8.5, 9.15, 1.6),
    (12.75, 13.2, 1.6),
    (17.25, 17.8, 1.6),
    (20.4, 21.2, 1.6),
]


def film_bar(bar: float) -> float:
    """Convert a story bar to a bar of the film (and of the song)."""
    return bar + sum(
        extra * min(max((bar - a) / (b - a), 0), 1) for a, b, extra in HOLDS
    )


@dataclass(frozen=True)
class Timeline:
    bpm: float = 96
    fps: int = 24

    @property
    def beat(self) -> float:
        """Frames per beat."""
        return 60 / self.bpm * self.fps

    def frame(self, bar: float) -> int:
        return 1 + round(film_bar(bar) * 4 * self.beat)

    @property
    def end(self) -> int:
        return self.frame(BARS) - 1


def home_pass(lap: int) -> float:
    """Bar at which the snail passes the home in the given lap."""
    return LAP * (lap + HOME_DEG / 360)


def width_at(bar: float) -> float:
    for (b0, w0), (b1, w1) in zip(CAMERA, CAMERA[1:]):
        if b0 <= bar <= b1:
            return w0 + (w1 - w0) * (bar - b0) / (b1 - b0)
    raise ValueError(f"bar {bar} is outside the clip")
