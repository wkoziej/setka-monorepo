# ABOUTME: Puts the worlds of "Okulary" into each other: the picture of the next world goes into the glass.
# ABOUTME: Usage: skladanie.py <folder with the shots> <folder for the film> [first last]
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np

import filmy


def into(picture, corners, size):
    """The picture, laid into a frame of `size` (width, height). corners: from the upper left, clockwise, in pixels.

    Outside its corners the picture goes on as in a mirror, so it fills a round glass.
    """
    corners = np.array(corners, np.float32)
    wide = np.linalg.norm(corners[1] - corners[0])
    h, w = picture.shape[:2]
    if wide < 0.75 * w:  # a small copy first, or thin lines would flicker
        w = max(int(np.ceil(wide * 1.15)), 8)
        h = max(round(w * picture.shape[0] / picture.shape[1]), 5)
        picture = cv2.resize(picture, (w, h), interpolation=cv2.INTER_AREA)
    here = np.array([(0, 0), (w, 0), (w, h), (0, h)], np.float32) - 0.5
    m = cv2.getPerspectiveTransform(here, corners - 0.5)
    return cv2.warpPerspective(
        picture, m, size, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT
    )


COVER = 2.1  # so many times larger is a picture when its glass is small: it fills a round glass


def cover(corners):
    """Corners of the picture as it is seen: large in a far glass, in its own place at the end."""
    corners = np.array(corners, float)
    t = np.clip((np.ptp(corners[:, 0]) - 0.15) / 0.85, 0, 1)
    size = 1 + (COVER - 1) * (1 - t * t * (3 - 2 * t))
    middle = corners.mean(0)
    return middle + (corners - middle) * size


def melt(outer, mask, inner, corners):
    """The outer picture with the inner one in its glasses. mask: red = glass 0, green = glass 1."""
    h, w = outer.shape[:2]
    wide = max(np.ptp([x for x, _ in q]) for q in corners)
    # at the end the glass has no light of its own
    shine = 0.3 * float(np.clip((0.6 - wide) / 0.4, 0, 1))
    out = outer.copy()
    for i, q in enumerate(corners):
        m = mask[..., i : i + 1]
        seen = into(inner, [(x * w, y * h) for x, y in cover(q)], (w, h))
        out = out * (1 - m) + m * np.clip(
            seen * (1 - 0.15 * shine) + outer * shine, 0, 1
        )
    return out


def load(path):
    p = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if p is None:
        raise FileNotFoundError(path)
    return cv2.cvtColor(p, cv2.COLOR_BGR2RGB).astype(np.float32) / 255


@lru_cache(maxsize=8)
def world(folder, layers):
    """A world with all the worlds in its glasses. layers: from filmy.layers()."""
    (shot, frame), *rest = layers
    here = Path(folder) / shot
    outer = load(here / f"{frame:04}.png")
    if not rest:
        return outer
    mask = load(here / f"mask_{frame:04}.png")
    corners = json.loads((here / f"{frame:04}.json").read_text())
    return melt(outer, mask, world(folder, tuple(rest)), corners)


@lru_cache(maxsize=2)
def canvas(h, w):
    """Canvas weave, film grain and dark corners, the same as in the wasteland clip."""
    rng = np.random.default_rng(0)
    dots = rng.normal(0, 1, (h, w))
    soft = (
        dots + np.roll(dots, 1, 0) + np.roll(dots, 1, 1) + np.roll(dots, (1, 1), (0, 1))
    ) / 2
    threads = np.repeat(rng.normal(0, 1, (h, 1)), w, 1) + np.repeat(
        rng.normal(0, 1, (1, w)), h, 0
    )
    y, x = np.mgrid[-1 : 1 : h * 1j, -1 : 1 : w * 1j]
    corner = 1 - 0.22 * np.clip(x**2 * 0.6 + y**2 * 0.5 - 0.2, 0, 1)
    return (soft + 0.12 * threads).astype(np.float32), corner[..., None].astype(
        np.float32
    )


def finish(p, amount=0.02):
    noise, corner = canvas(*p.shape[:2])
    return np.clip(
        (p + (amount * noise * (0.35 + p.mean(-1)))[..., None]) * corner, 0, 1
    )


def frame(job):
    folder, out, number = job
    path = Path(out) / f"{number:04}.png"
    if path.exists():
        return
    shot = next(s for s, (a, b) in filmy.spans("okulary").items() if a <= number <= b)
    local = number - filmy.spans("okulary")[shot][0] + 1 + filmy.MELT
    p = finish(world(folder, tuple(filmy.layers(shot, local))))
    part = path.with_suffix(".part.png")
    cv2.imwrite(
        str(part),
        cv2.cvtColor((p * 255 + 0.5).astype(np.uint8), cv2.COLOR_RGB2BGR),
        [cv2.IMWRITE_PNG_COMPRESSION, 3],
    )
    part.rename(path)


def main():
    folder, out = sys.argv[1:3]
    first, last = map(int, sys.argv[3:5] or (1, filmy.end("okulary")))
    Path(out).mkdir(parents=True, exist_ok=True)
    cv2.setNumThreads(1)
    with ProcessPoolExecutor(8) as pool:
        list(
            pool.map(
                frame, [(folder, out, i) for i in range(first, last + 1)], chunksize=30
            )
        )


if __name__ == "__main__":
    main()
