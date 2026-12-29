# ABOUTME: Dark riveted platform over a gulf of turquoise mist; hundreds of blue rock towers, a dripping beam above.
# ABOUTME: The floor is the platform itself at z = 0, so there is no ground plane and `scroll` does nothing.
import zaplecze  # noqa: F401
import bpy
import numpy as np

import deska as d
import forma as f
import kit as k
import mechanika as m
import pogoda
import zielnik as z

PATTERN = "itoito 7c8436c1b974273a_0.jpg: czarno-bordowe płyty z nitami, ociekająca belka u góry, niebieskie iglice w turkusowej mgle, ciepła plama światła"
SIZE = (452.12, 314.95, 124.89)  # metres: x, y, z
PARTS = ("swiat_przepasc_wieze", "swiat_przepasc_sople")
CAMERA = ((-24, -36, 23), (9, 30, 1), 30)  # place, aim, lens
EDGE = 14.0


def mist(name):
    """Towers as flat shapes in the mist: blue at the top, turquoise in the depth, paler far away."""
    n = k.shader(name)
    place = n("ShaderNodeNewGeometry", out=0)
    high = n("ShaderNodeSeparateXYZ", {0: place}, out=2)
    far = n("ShaderNodeSeparateXYZ", {0: place}, out=1)
    stain = n("ShaderNodeTexNoise", {0: place, 2: 0.12, 3: 6.0})
    level = n.math(
        "ADD",
        n.span(high, -58.0, 22.0),
        n.math("MULTIPLY", n.math("SUBTRACT", stain, 0.5), 0.35),
    )
    color = n.ramp(
        level, [(0.0, "#8CE8D8"), (0.3, "#74BCC8"), (0.6, "#5A749C"), (1.0, "#46547C")]
    )
    color = n.mix(
        n.math("MULTIPLY", n.span(far, 40.0, 210.0), 0.8), color, k.rgba("#B4DCDC")
    )
    side = n("ShaderNodeSeparateXYZ", {0: place}, out=0)
    warm = n.math(
        "MULTIPLY",
        n.math("MULTIPLY", n.span(side, 10.0, 120.0), n.span(high, -30.0, 10.0)),
        0.75,
    )
    color = n.mix(warm, color, k.rgba("#F0C09C"))
    return z.finish(n, n("ShaderNodeEmission", {0: color, 1: 1.0}))


def tower(x, y, top, r, seed):
    rng = np.random.default_rng(seed)
    out = []
    for i in range(4):
        a, b = rng.normal(0, 0.7 * r, 2)
        high = top - (0 if i == 0 else rng.uniform(3, 20))
        q = r * rng.uniform(0.4, 0.75)
        rows = [
            (-75, 2.4 * q, 2.4 * q, 3),
            (min(-35, high - 16), 1.6 * q, 1.5 * q, 4),
            (high - 9, q, q, 4),
            (high - 4, 0.8 * q, 0.7 * q, 4),
            (high - 1.5, 0.42 * q, 0.4 * q, 4),
            (high, 0.1 * q, 0.1 * q, 4),
        ]
        p = rng.uniform(0, 6, 3)
        rough = lambda s, t, p=p: (
            0.09 * np.sign(np.sin(0.7 * s + 3 * np.sin(2 * t + p[0]) + p[1]))
            + 0.1 * np.sin(5 * t + p[2] + 0.1 * s)
        )
        out.append(m.moved(m.loft(rows, 16, 32, rough), (x + a, y + b, 0)))
    return f.gather(out)


def figure():
    root = k.empty("swiat_przepasc")
    dark = m.rust(
        "swiat_przepasc_plyta", ("#0A070A", "#180D16", "#302028"), "#3E1412", 0.3, 0.35
    )
    wine = m.rust(
        "swiat_przepasc_listwa", ("#2A0C0C", "#5C1C18", "#8A3226"), "#1A1216", 0.3, 0.5
    )
    steel = k.paint(
        "swiat_przepasc_nit", ["#4A4048", "#8C8488", "#C8C4C0"], rough=0.35, metal=0.3
    )
    carved = d.carved(
        "swiat_przepasc_belka",
        ["#0E0C12", "#221C24", "#40343C"],
        "#6E5C60",
        "#050406",
        scale=0.35,
        depth=0.2,
    )
    rng = np.random.default_rng(8)
    k.add(
        "swiat_przepasc_pomost",
        m.block(64, 74, 5, (0, EDGE - 37, -5.0), 1.0, 0.3, 0.03),
        dark,
        root,
    )
    lines_x, lines_y = np.arange(-30, 31, 7.5), np.arange(EDGE - 0.6, -58, -7.5)
    bars = [
        m.block(0.9, 73, 0.1, (x, EDGE - 37, -0.04), 1.0, 0.03, 0.03) for x in lines_x
    ]
    bars += [m.block(63, 0.9, 0.1, (0, y, -0.03), 1.0, 0.03, 0.03) for y in lines_y]
    k.add("swiat_przepasc_listwy", f.gather(bars), wine, root)
    k.add(
        "swiat_przepasc_nity",
        m.bolts([(x, y, 0.07) for x in lines_x for y in lines_y], 0.22, "z"),
        steel,
        root,
    )

    # the beam above and the block on its left end
    beam = k.empty("swiat_przepasc_strop", root, (0, 24, 16), (0, -4, 14))
    k.add(
        "swiat_przepasc_dzwigar",
        m.block(120, 7, 6, (10, 0, 0), 1.0, 0.3, 0.05),
        wine,
        beam,
    )
    k.add(
        "swiat_przepasc_polka",
        f.gather(
            [m.block(122, 9, 1.6, (10, 0, w), 1.0, 0.25, 0.05) for w in (-1.2, 5.6)]
        ),
        carved,
        beam,
    )
    k.add(
        "swiat_przepasc_blok",
        m.block(26, 15, 22, (-38, -2, -6), 1.0, 0.8, 0.08),
        carved,
        beam,
    )
    k.add(
        "swiat_przepasc_belka_nity",
        m.bolts(
            [(x, -3.7, w) for x in np.arange(-22, 66, 3.0) for w in (0.9, 5.1)], 0.25
        ),
        steel,
        beam,
    )
    n = 520
    roots = np.stack(
        [rng.uniform(-24, 68, n), rng.uniform(-4, 4, n), np.full(n, -1.0)], -1
    )
    left = np.stack(
        [rng.uniform(-50, -26, 260), rng.uniform(-9, 5, 260), np.full(260, -5.8)], -1
    )
    drops = [
        m.drips(roots, 0.6, 7, 0.24, 3, 0.03),
        m.drips(left, 1.5, 12, 0.34, 4, 0.03),
    ]
    k.add("swiat_przepasc_sople", f.gather(drops), dark, beam)

    towers = []
    for i in range(200):
        y = 42 + 175 * rng.random() ** 1.3
        x = rng.uniform(-0.6, 1.3) * (y + 40)
        towers.append(
            tower(
                x, y, rng.uniform(-34, -8) + 0.17 * (y - 40), rng.uniform(1.9, 4.2), i
            )
        )
    k.add("swiat_przepasc_wieze", f.gather(towers), mist("swiat_przepasc_mgla"), root)
    k.add(
        "swiat_przepasc_zorza",
        f.ball((75, 20, 45), (125, 235, 5)),
        z.halo("swiat_przepasc_zorza", "#FFC090", 0.8),
        root,
    )
    return root


def mood(scroll=None, light=1.0):
    """Sky and light; the towers shine with the sky. scroll: not used, the floor is a fixed platform."""
    stops = [
        (-0.75, "#58D8C4"),
        (-0.35, "#A0F0E0"),
        (-0.08, "#D4ECE8"),
        (0.06, "#F4CFA8"),
        (0.3, "#A8A8BC"),
    ]
    k.sky(
        [(q, pogoda.dim(c, light)) for q, c in stops],
        fill="#8CC4C8",
        fill_strength=0.5 * light,
    )
    for name, power in (("mgla", 1.0), ("zorza", 0.8)):
        skin = bpy.data.materials.get(f"swiat_przepasc_{name}")
        if skin:
            shine = next(q for q in skin.node_tree.nodes if q.type == "EMISSION")
            shine.inputs["Strength"].default_value = power * light
    k.lamp("gulf", (0, 60, 6), (0, 6, 4), 15000 * light, "#A8F0E4", 22)
    k.lamp("warm", (40, 20, 34), (0, 0, 0), 24000 * light, "#FFC48C", 8)
    k.lamp("front", (-22, -34, 26), (0, 14, 10), 14000 * light, "#C8D4E8", 10)
