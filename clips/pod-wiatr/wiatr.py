# ABOUTME: The air of "Pod wiatr": long streaks and leaves on the open road, rising specks behind the slab, and gusts.
# ABOUTME: All places are functions of the frame of the film, made with numpy and drawn with woda.show.
import numpy as np

import ciag
import swiat_traba
import woda

T = ciag.tick
FRAMES = 41 * 60
WAY = np.array((-0.29, -0.957, 0))  # the wind comes from the whirlwind
ROAD_Y, ROAD_X = [q[1] for q in swiat_traba.LINE], [q[0] for q in swiat_traba.LINE]

# speed of the wind on the open road, metres per second
BEATS, SPEEDS = zip(
    (0, 2), (T(5, 2), 12), (T(6), 22), (T(8, 2), 7), (T(9, 3), 18), (T(11), 8), (T(14), 22), (T(16), 10), (T(31, 3), 12), (T(33, 3), 3), (T(36), 14), (T(39, 3), 6), (T(42), 3),
    strict=True,
)  # fmt: skip
SPEED = np.interp(np.arange(FRAMES) / 15, BEATS, SPEEDS)
DIST = np.cumsum(SPEED) / 24


def calm(places):
    """True behind the slab: from the left edge of the quiet strip to the side of the rock."""
    x, y = places[:, 0], places[:, 1]
    middle = np.interp(y, (-20, -17, 0, 18, 37), (1.5, 1.5, 3, 5, 7))
    half = np.interp(y, (-20, -15, 3, 9, 15, 37), (0.5, 3.5, 3.5, 1.3, 3.5, 3.5))
    return (y > -20) & (y < 38) & (x > middle - half) & (x < 26)


def clip(frame):
    return min(max(int(frame), 1), FRAMES) - 1


def streaks(name, count, seed, material, first, wide, long=0.11, high=8.0):
    """Long level lines that race along the whole road, but not behind the slab."""
    rng = np.random.default_rng(seed)
    x, y = rng.uniform(-13, 15, count), rng.uniform(0, 160, count)
    z = 0.25 + high * rng.random(count) ** 1.4
    pace = rng.uniform(0.75, 1.25, count)

    def make(i):
        d, speed = DIST[clip(i)], SPEED[clip(i)]
        yy = (y + WAY[1] * d * pace) % 160 - 50
        xx = (x + 13 + WAY[0] * d * pace) % 28 - 13 + np.interp(yy, ROAD_Y, ROAD_X)
        places = np.stack([xx, yy, z + 0.2 * np.sin(0.3 * d + x)], -1)
        half = WAY * np.clip(long * speed, 0.3, 2.8) * pace[:, None]
        on = ~(calm(places - half) | calm(places) | calm(places + half))
        on &= woda.far(places, 7)
        return woda.needles(places[on], half[on], wide)

    woda.show(name, count, 6, woda.NEEDLE, make, first, material)


def leaves(name, count, seed, material, first):
    """Leaves and scraps that tumble with the wind and hop above the road."""
    rng = np.random.default_rng(seed)
    x, y = rng.uniform(-11, 12, count), rng.uniform(0, 160, count)
    pace, phase = rng.uniform(0.6, 1.0, count), rng.uniform(0, 7, count)
    size = rng.uniform(0.22, 0.45, count)

    def make(i):
        d = DIST[clip(i)]
        yy = (y + WAY[1] * d * pace) % 160 - 50
        xx = (x + 11 + WAY[0] * d * pace) % 23 - 11 + np.interp(yy, ROAD_Y, ROAD_X)
        places = np.stack([xx, yy, 0.3 + 2.2 * np.abs(np.sin(0.16 * d * pace + phase))], -1)  # fmt: skip
        turn = 0.9 * d * pace + phase
        half = np.stack([np.cos(turn), 0.4 * np.sin(1.7 * turn), np.sin(turn)], -1) * size[:, None]  # fmt: skip
        on = ~calm(places) & woda.far(places, 6)
        return woda.needles(places[on], half[on], 0.45 * size[on])

    woda.show(name, count, 6, woda.NEEDLE, make, first, material)


def specks(name, count, seed, material, first):
    """Small grains that rise almost straight up in the quiet air behind the slab."""
    rng = np.random.default_rng(seed)
    y = rng.uniform(-18, 37, count)
    side = rng.random(count)
    z, phase = rng.uniform(0, 7, count), rng.uniform(0, 7, count)

    def make(i):
        t = i / 24
        left = np.interp(y, (-18, -15, 3, 9, 15, 37), (1.0, -1.7, -0.4, 3.0, 1.0, 3.8))
        places = np.stack([left + 9 * side + 0.15 * np.sin(t + phase), y, 0.2 + (z + 0.6 * t) % 7], -1)  # fmt: skip
        places = places[calm(places) & woda.far(places, 6)]
        return woda.needles(places, np.broadcast_to((0, 0, 0.2), places.shape), 0.055)

    woda.show(name, count, 6, woda.NEEDLE, make, first, material)


def density(places, size):
    """Share of the lines of a gust that show: all in the middle, none at the edge, so a front is a soft cloud."""
    r2 = np.sum((places / np.array(size)) ** 2, axis=1)
    return np.clip(1.15 * (1 - r2), 0, 1)


def gust(name, count, seed, material, first, centre, power, size, way=WAY, long=1.4, wide=0.06, pace=20.0):  # fmt: skip
    """A front of dense lines. centre(frame) = its middle, power(frame) from 0 to 1, size = half sizes."""
    rng = np.random.default_rng(seed)
    offset = rng.uniform(-1, 1, (count, 3)) * size
    need = rng.random(count)
    way = np.array(way) / np.linalg.norm(way)
    # each line has its own slant and length, so the front is no hatching
    lines = (
        (way + rng.normal(0, 0.09, (count, 3)))
        * long
        * rng.uniform(0.4, 1.3, (count, 1))
    )

    def make(i):
        flow = offset + way * (pace * i / 24)
        flow = (flow + size) % (2 * np.array(size)) - size
        places = flow + np.array(centre(i))
        on = (
            (need < power(i) * density(flow, size))
            & (places[:, 2] > 0.15)
            & woda.far(places, 6)
        )
        return woda.needles(places[on], lines[on], wide)

    woda.show(name, count, 6, woda.NEEDLE, make, first, material)
