# ABOUTME: Pale wall with a hundred round stones that grow out of it; raking light makes long shadows.
# ABOUTME: Nothing moves; large stones lie on the floor at both sides of the free middle.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kamien
import kamienie
import kit as k
import pogoda
import zielnik as z

PATTERN = "organic made from stone ... hiperrealistic_0.jpg i _9.jpg: ściana z wyrastającymi kamieniami, światło z dołu i z boku, gładka posadzka"
SIZE = (190.00, 23.14, 63.88)  # metres: x, y, z
PARTS = ()
CAMERA = ((0, -40, 8), (0, 20, 14), 34)  # place, aim, lens
WALL = 30.0


def rock(size, place, seed):
    form = kamienie.stone(np.full(3, 0.39), seed)
    return f.Shape(form.verts / 0.39 * size + place, form.faces, form.s, form.c)


def figure():
    root = k.empty("swiat_sciana")
    rng = np.random.default_rng(12)
    tones = ["#8C8270", "#B9AE9A", "#DED4C0"]
    plaster = kamien.pumice(
        "swiat_sciana_tynk",
        tones,
        pores=1.6,
        amount=0.06,
        dark="#6A5E4E",
        bump=0.15,
        wide=6,
    )
    looks = [
        kamien.pumice(
            f"swiat_sciana_kamien_{i}",
            tones,
            pores=q,
            amount=w,
            dark="#4A4034",
            bump=0.4,
            wide=4,
        )
        for i, (q, w) in enumerate(((2.6, 0.48), (3.6, 0.44), (2.6, 0.12)))
    ]
    lumps, grain = kamien.rough(0.14, 0.7, 1), kamien.rough(0.6, 0.12, 2)

    def flat(u, v):
        x, w = 190 * u - 95, 62 * v - 0.5
        p = np.stack([x, 0 * x, w], -1)
        return x, WALL + lumps(p) + grain(p), w

    wall = z.sheet(flat, 380, 130)
    wall.c[:] = 0  # no light of a near lamp
    k.add("swiat_sciana_tynk", wall, plaster, root)
    done, groups = [], ([], [], [])
    for i in range(12000):
        x, w = rng.uniform((-62, 2), (62, 52))
        # heavy clusters at both sides, small stones in the middle
        r = 0.9 + (5.6 if abs(x) > 19 else 1.9) * rng.random() ** 1.7
        if any(np.hypot(x - a, w - b) < 0.76 * (r + q) for a, b, q in done):
            continue
        done.append((x, w, r))
        size = r * rng.uniform(0.8, 1.15, 3)
        groups[rng.choice(3, p=(0.4, 0.35, 0.25))].append(
            rock(size, (x, WALL - 0.45 * r, w), i)
        )
        if len(done) == 150:
            break
    for i, (x, y, r) in enumerate(((-27, 21, 5.5), (-36, 16, 4.2), (25, 23, 3.6), (31, 18, 5.8), (40, 14, 3.6), (-22.5, 25, 2.2))):  # fmt: skip
        size = r * rng.uniform(0.85, 1.1, 3)
        form = rock(size, (x, y, 0), 7000 + i)
        form.verts[:, 2] -= form.verts[:, 2].min() + 0.1
        groups[2].append(form)
    for i, (stones, look) in enumerate(zip(groups, looks, strict=True)):
        k.add(f"swiat_sciana_kamienie_{i}", f.gather(stones), look, root)
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, "#8A8478"), (0.3, "#5C5C60"), (0.7, "#2C3038")],
        "#7C8494", 0.22, ["#8C8270", "#B0A48C", "#CFC4AA"], scroll, light,
        near=90, end=260, dunes=0.0, bump=0.02,
    )  # fmt: skip
    k.lamp("low_left", (-15, 14, 2), (-14, WALL, 24), 7500 * light, "#FFE9CA", 3)
    k.lamp("low_right", (17, 14, 2), (18, WALL, 24), 7500 * light, "#FFDFB4", 3)
    k.lamp("middle", (-40, 4, 30), (0, WALL, 16), 5000 * light, "#FFE8B8", 3)
    k.lamp("cold", (-60, -20, 40), (0, 20, 5), 22000 * light, "#9CB0D4", 12)
