# ABOUTME: Three lamps of glowing cobbles: one on a stone pillar, two on heaps of dark stones.
# ABOUTME: Each zarnik_kula_<n> has its origin on its foot, so it can turn or rise; 0 is the lamp on the pillar.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kamien
import kit as k
import rzezba as r
import zielnik as z

PATTERN = "organic made from stone ... hiperrealistic_9.jpg: kule z jasnych brukowych łusek w ciemnych szczelinach, światło od dołu, kamienny słup, stosy kamieni"
SIZE = (8.38, 3.47, 5.26)  # metres: x, y, z
PARTS = ("zarnik_kula_0", "zarnik_kula_1", "zarnik_kula_2")
LAMPS = (  # foot, size of the ball, cobbles
    ((0.2, 0.3, 3.55), (1.1, 1.05, 0.86), 330),
    ((-2.85, -0.6, 1.1), (1.1, 1.1, 1.02), 300),
    ((2.75, -0.5, 0.95), (1.0, 1.0, 1.0), 280),
)


def cobbles(size, count, seed):
    """Ball of round cobbles. s = height from 0 to 1, c = 0 in a gap and 1 on a cobble."""
    rng = np.random.default_rng(seed)
    form = f.ball(1.0, steps=170, sides=200)
    v = f.unit(form.verts)
    seeds = f.unit(czesci.spread(count, seed) + rng.normal(0, 0.045, (count, 3)))
    near = np.sort(np.concatenate([np.partition(np.linalg.norm(q[:, None] - seeds, axis=-1), 1, axis=1)[:, :2] for q in np.array_split(v, 40)]), axis=1)  # fmt: skip
    edge = np.clip((near[:, 1] - near[:, 0]) / 0.1, 0, 1)
    dome = edge * edge * (3 - 2 * edge)
    lump = 1 + 0.06 * dome + kamien.rough(1.8, 0.018, seed)(v)
    form.verts = v * lump[:, None] * size
    form.s, form.c = (v[:, 2] + 1) / 2, dome
    return form


def ember(name):
    """Pale cobbles with light behind them, brightest at the foot."""
    n = k.shader(name)
    s = n("ShaderNodeAttribute", out=2, attribute_name="s")
    c = n("ShaderNodeAttribute", out=2, attribute_name="c")
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    noise = n("ShaderNodeTexNoise", {0: place, 2: 2.2, 3: 6.0, 4: 0.65})
    fine = n("ShaderNodeTexNoise", {0: place, 2: 16.0, 3: 5.0, 4: 0.7})
    # the gaps grow to the top: there the cobbles are small islands
    grain = n.math(
        "ADD",
        n.math("MULTIPLY", n.math("SUBTRACT", fine, 0.5), 0.9),
        n.math("MULTIPLY", s, -0.45),
    )
    crumb = n.span(n.math("ADD", c, grain), 0.0, 0.3)
    color = n.mix(
        crumb, k.rgba("#2A1C12"), n.ramp(noise, [(0.35, "#B08C60"), (0.6, "#E0C8A0")])
    )
    low = n.math(
        "POWER",
        n.span(
            n.math("ADD", s, n.math("MULTIPLY", n.math("SUBTRACT", noise, 0.5), 0.5)),
            0.95,
            0.0,
        ),
        1.5,
    )
    warm = n.ramp(low, [(0.0, "#FFA850"), (0.5, "#FFD078"), (1.0, "#FFF2C0")])
    power = n.math(
        "MULTIPLY",
        n.math("ADD", n.math("MULTIPLY", crumb, 0.85), 0.15),
        n.math("ADD", n.math("MULTIPLY", low, 1.9), 0.12),
    )
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": 0.85,
            "Normal": n("ShaderNodeBump", {0: 0.6, 1: 0.03, 3: fine}),
            "Emission Color": warm,
            "Emission Strength": power,
        },
    )
    return z.finish(n, skin)


def lit_stone(forms, low, high, lamp, seed, melt):
    clay = r.Clay(low, high, 0.035)
    for form in forms:
        clay.add(form, melt)
    clay.carve(kamien.rough(2.0, 0.05, seed)).carve(kamien.rough(9, 0.014, seed + 9))
    clay.cut(r.slab((0, 0, -0.5), (12, 12, 1.0), 0.0))
    return kamien.warm(clay, clay.shape(), [(lamp, 1.0)], 1.3, 0.1)


def figure():
    root = k.empty("zarnik")
    grey = kamien.pumice(
        "zarnik_slup", ["#6E675E", "#9A948A", "#BCB6A8"], "#FFDC98", 0.8, 6, 0.2
    )
    dark = kamien.pumice(
        "zarnik_glaz", ["#3C3C3C", "#66645F", "#8C8A82"], "#FFDC98", 0.8, 10, 0.28
    )
    # the pillar stands with one edge to the viewer
    clay_box = r.slab((0, 0, 1.72), (2.0, 2.0, 3.44), 0.08)
    a = np.radians(52)
    spin = np.array(((np.cos(a), -np.sin(a), 0), (np.sin(a), np.cos(a), 0), (0, 0, 1)))
    box = lambda p: clay_box[0]((p - (0.2, 0.3, 0)) @ spin)
    x, y, w = LAMPS[0][0]
    pillar = lit_stone([(box, np.array((-1.3, -1.2, 0)), np.array((1.7, 1.8, 3.5)))], (-1.7, -1.6, -0.2), (2.1, 2.2, 3.9), (x, y - 0.1, w + 0.35), 3, 0)  # fmt: skip
    k.add("zarnik_slup", pillar, grey, root)
    for i, heap in ((1, ((-0.75, 0.0, 0.55, 0.68, 0.6), (0.15, -0.55, 0.48, 0.62, 0.52), (0.85, 0.05, 0.62, 0.62, 0.55), (0.0, 0.6, 0.5, 0.7, 0.55))),
                    (2, ((-0.65, 0.0, 0.48, 0.66, 0.52), (0.3, -0.6, 0.42, 0.5, 0.48), (0.75, 0.15, 0.5, 0.55, 0.5), (0.0, 0.55, 0.45, 0.6, 0.48)))):  # fmt: skip
        x, y, w = LAMPS[i][0]
        stones = [r.ball((x + a, y + b, c), (d, 0.9 * d, e)) for a, b, c, d, e in heap]
        form = lit_stone(
            stones,
            (x - 1.8, y - 1.6, -0.2),
            (x + 1.8, y + 1.6, 1.8),
            (x, y - 0.1, w + 0.4),
            i,
            0.08,
        )
        k.add(f"zarnik_glazy_{i}", form, dark, root)
    brass = k.paint("zarnik_stopa", ["#6E5830", "#A88C54", "#D0B880"], rough=0.5)
    glow = ember("zarnik_luska")
    for i, (foot, size, count) in enumerate(LAMPS):
        part = k.empty(f"zarnik_kula_{i}", root, foot)
        base = [(-0.12, 0.44), (-0.06, 0.52), (0.08, 0.52), (0.12, 0.48)]
        k.add(f"zarnik_stopa_{i}", f.upright(f.lathe(base, 20, 48)), brass, part)
        k.add(
            f"zarnik_bruk_{i}",
            cobbles(np.array(size), count, i),
            glow,
            part,
            loc=(0, 0, 0.92 * size[2]),
        )
    return root
