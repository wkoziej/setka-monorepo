"""Story clock of the clip, in bars of 4/4. The tempo is a parameter: the song does not exist yet."""

import math
from dataclasses import dataclass

DRAWINGS = 12  # drawings per second (the film has 24 frames per second)

PARTS = {
    "wstep": (0, 2),
    "wnetrze": (2, 10),
    "cialo": (10, 18),
    "szczescie": (18, 26),
    "zycie": (26, 34),
    "final": (34, 41),
}
BARS = 41


@dataclass(frozen=True)
class Clock:
    bpm: float = 96

    @property
    def drawings(self) -> int:
        return math.ceil(BARS * 240 / self.bpm * DRAWINGS)

    def bar(self, drawing: float) -> float:
        return drawing / DRAWINGS * self.bpm / 240

    def drawing(self, bar: float) -> int:
        return round(bar * 240 / self.bpm * DRAWINGS)


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def ramp(t, a, b):
    """0 before bar a, 1 after bar b."""
    return ease((t - a) / (b - a))


def blend(a, b, u):
    if isinstance(a, tuple):
        return tuple(blend(x, y, u) for x, y in zip(a, b, strict=True))
    return a + (b - a) * u if isinstance(b, float) and isinstance(a, float) else b


def track(keys, t):
    """keys: [(bar of arrival, changes, length of the move)]. Before a move the pose holds.

    Only floats and tuples of floats move. All other values change when the move starts.
    """
    state = dict(keys[0][1])
    before = keys[0][0]
    current = None
    for bar, changes, *length in keys[1:]:
        start = bar - (length[0] if length else 0.2)
        if start < before - 1e-9:
            raise ValueError(f"the move to bar {bar} starts before bar {before}")
        before = bar
        if current is None and t < bar:
            current = dict(state)
            if t >= start:
                u = ease((t - start) / (bar - start))
                for k, v in changes.items():
                    current[k] = blend(state[k], v, u) if k in state else v
        state.update(changes)
    return state if current is None else current
