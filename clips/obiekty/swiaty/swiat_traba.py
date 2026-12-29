# ABOUTME: Grey road with rough pale kerbs that winds between red banks to a dark funnel; the funnel becomes the cloud.
# ABOUTME: swiat_traba_lej is the funnel (it can turn round z); the free middle is the road at z = 0.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kamien
import kit as k
import las
import pogoda
import zielnik as z

PATTERN = "itoito 899edd4120175b0c_0.jpg: szara droga z jasnymi krawężnikami, czerwone skarpy, czarny rów, pole w paski, ciemna trąba przechodząca w chmurę"
SIZE = (529.70, 469.60, 151.82)  # metres: x, y, z
PARTS = ("swiat_traba_lej",)
CAMERA = ((-3, -44, 10), (8, 40, 12), 27)  # place, aim, lens
LINE = [
    (-6, -75, 0),
    (-3, -30, 0),
    (1, 10, 0),
    (6, 50, 0),
    (18, 95, 0),
    (48, 140, 0),
    (74, 176, 0),
]
FUNNEL = (84, 190, 0)


def dust(name, solid, clear_at, colors, low=0.0, high_at=90.0, edges=(0.97, 0.55)):
    """Dark dust that melts into the sky: full up to the height `solid`, nothing at `clear_at`.

    colors: from the height `low` to `high_at`. edges: how soft the outline is.
    """
    n = k.shader(name)
    n.material.surface_render_method = "BLENDED"
    n.material.use_backface_culling = True
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    high = n("ShaderNodeSeparateXYZ", {0: place}, out=2)
    flat = n("ShaderNodeVectorMath", {0: place, 1: (1, 1, 0.35)}, operation="MULTIPLY")
    grain = n("ShaderNodeTexNoise", {0: flat, 2: 0.06, 3: 8.0, 4: 0.65})
    color = n.ramp(n.math("ADD", n.span(high, low, high_at), n.math("MULTIPLY", n.math("SUBTRACT", grain, 0.5), 0.5)),
                   colors)  # fmt: skip
    edge = n("ShaderNodeLayerWeight", {0: 0.5}, out=1)
    soft = n.math(
        "MULTIPLY",
        n.math("MAXIMUM", n.span(edge, *edges), n.span(high, 14.0, 6.0)),
        n.math("MULTIPLY", n.span(high, clear_at, solid), 0.97),
    )
    shine = n("ShaderNodeEmission", {0: color, 1: 1.0})
    clear = n("ShaderNodeBsdfTransparent")
    return z.finish(n, n("ShaderNodeMixShader", {0: soft, 1: clear, 2: shine}))


def sunk(form):
    """Lets a bank go down into the ground before the funnel."""
    y = form.verts[:, 1]
    form.verts[:, 2] = form.verts[:, 2] * np.clip((168 - y) / 55, 0, 1) - 0.4 * (
        y > 150
    )
    return form


def figure():
    root = k.empty("swiat_traba")
    k.air("#94816C", 95, 270, 0.8)
    road = k.paint(
        "swiat_traba_asfalt",
        ["#6A605A", "#8C827A", "#A89E94"],
        scale=0.3,
        wrinkles=0.3,
        rough=0.9,
    )
    paint = k.paint(
        "swiat_traba_pasy",
        ["#A89C84", "#D8D0B8"],
        scale=0.8,
        rough=0.9,
        patches=("#7C7268", 0.35),
    )
    kerb = k.paint(
        "swiat_traba_kraweznik",
        ["#6A5636", "#B8A272", "#E4D6AA"],
        scale=0.9,
        wrinkles=1.0,
        rough=0.95,
    )
    red = k.paint(
        "swiat_traba_skarpa",
        ["#3E0C06", "#80200C", "#AC4020"],
        scale=0.12,
        wrinkles=0.2,
        rough=0.95,
    )
    black = k.paint(
        "swiat_traba_row", ["#020101", "#080403", "#140907"], scale=0.3, rough=0.95
    )
    field = k.paint(
        "swiat_traba_pole",
        ["#4A3E24", "#6A5832", "#8C7444"],
        scale=0.2,
        wrinkles=0.2,
        rough=0.95,
        low=("#120E08", 0.15, 0.95),
    )

    half = 8.5
    k.add(
        "swiat_traba_droga",
        las.ribbon(LINE, [(-half, 0.05), (0, 0.12), (half, 0.05)]),
        road,
        root,
    )
    marks = [las.ribbon(LINE, [(-1.4, 0.14), (-0.6, 0.14)])]
    fine = f.curve(np.array(LINE, float), 900)
    for a, w, on, off in ((-4.6, 0.09, 14, 9), (2.6, 0.06, 26, 5), (4.2, 0.12, 12, 12)):
        marks += [las.ribbon(fine[i : i + on], [(a - w, 0.14), (a + w, 0.14)], on) for i in range(0, 880, on + off)]  # fmt: skip
    k.add("swiat_traba_linie", f.gather(marks), paint, root)
    lumps, grit = kamien.rough(0.8, 0.12, 4), kamien.rough(4.5, 0.16, 9)
    sides = []
    for s in (-1, 1):
        a = np.linspace(0, np.pi, 13)
        form = las.ribbon(
            LINE,
            [(s * (half + 0.7) - 0.9 * np.cos(q), 0.75 * np.sin(q)) for q in a],
            1400,
        )
        v = form.verts.copy()
        form.verts[:, 2] += (lumps(v) + grit(v)) * (v[:, 2] > 0.1)
        form.verts[:, 0] += 0.5 * lumps(v[:, [2, 0, 1]]) + 1.2 * grit(v[:, [2, 0, 1]])
        sides.append(form)
    k.add("swiat_traba_krawezniki", f.gather(sides), kerb, root)
    # left: a black ditch wall and a red slope behind it; right: a red bank that falls to the field
    k.add(
        "swiat_traba_rowy",
        sunk(las.ribbon(LINE, [(-19.4, 3.6), (-19, 3.4), (-11, 0.3), (-9.4, 0.02)])),
        black,
        root,
    )
    k.add(
        "swiat_traba_listwa",
        sunk(las.ribbon(LINE, [(-19.9, 3.55), (-19.6, 3.85), (-19.2, 3.55)])),
        paint,
        root,
    )
    banks = [las.ribbon(LINE, [(-70, 0.0), (-45, 4.2), (-28, 4.6), (-19.6, 3.6)])]
    banks.append(
        las.ribbon(
            LINE, [(9.6, 0.02), (12, 1.3), (16, 2.5), (21, 2.7), (27, 1.2), (31, 0.0)]
        )
    )
    k.add("swiat_traba_skarpy", sunk(f.gather(banks)), red, root)

    right = las.side_of(fine)

    def furrows(u, v):
        i = v * (len(fine) - 1)
        far = 29 + 115 * u
        x, y = (
            np.interp(i, np.arange(len(fine)), fine[:, j])
            + far * np.interp(i, np.arange(len(fine)), right[:, j])
            for j in (0, 1)
        )
        w = 1.2 * np.abs(np.sin(0.7 * y + 0.4 * np.sin(0.09 * x))) + 0.08 * np.sin(
            0.7 * x + 3 * np.sin(0.4 * y)
        )
        return x, y, w * np.clip(40 * u, 0, 1) + 0.1

    k.add("swiat_traba_zagony", z.sheet(furrows, 90, 560), field, root)

    lej = k.empty("swiat_traba_lej", root, FUNNEL)
    side = [(0, 46), (3, 34), (9, 24), (18, 20), (32, 19), (48, 21), (62, 28), (76, 44), (90, 76), (104, 120), (124, 190)]  # fmt: skip
    twist = lambda s, t: (
        0.05 * np.sin(3 * t + 0.09 * s) + 0.035 * np.sin(7 * t - 0.16 * s)
    )
    form = f.upright(f.lathe(side, 120, 110, relief=twist, hollow=True))
    k.add(
        "swiat_traba_pyl",
        form,
        dust(
            "swiat_traba_pyl",
            80.0,
            112.0,
            [(0.0, "#4A342C"), (0.25, "#2E2824"), (0.6, "#302C24"), (1.0, "#363026")],
        ),
        lej,
    )
    # solid core: no sky shows through the folds of the dust
    core = f.upright(
        f.lathe([(h, 0.9 * r) for h, r in side], 120, 110, relief=twist, hollow=True)
    )
    k.add(
        "swiat_traba_rdzen",
        core,
        dust(
            "swiat_traba_rdzen",
            62.0,
            92.0,
            [(0.0, "#4A342C"), (0.25, "#2E2824"), (1.0, "#302C24")],
            edges=(3.0, 2.0),
        ),
        lej,
    )
    # arm of the cloud across the sky, thin on the left
    arm = [(-230, 190, 112, 10), (-110, 195, 112, 26), (0, 195, 108, 34), (84, 190, 112, 36), (150, 190, 108, 26), (230, 190, 116, 8)]  # fmt: skip
    cloud = f.tube(
        arm,
        90,
        60,
        relief=lambda s, t: (
            0.08 * np.sin(0.05 * s + 3 * t) + 0.05 * np.sin(0.11 * s - 5 * t)
        ),
    )
    k.add(
        "swiat_traba_chmura",
        cloud,
        dust(
            "swiat_traba_chmura",
            500.0,
            600.0,
            [(0.0, "#2E2A22"), (0.5, "#4A3C2A"), (1.0, "#7A5636")],
            68.0,
            108.0,
            (0.92, 0.12),
        ),
        root,
    )
    k.air()
    return root


def mood(scroll=None, light=1.0):
    """Sky, ground and light. scroll: speed of the ground, for a drive. light: 0 is night."""
    pogoda.weather(
        [(0, "#B09C8A"), (0.1, "#948468"), (0.32, "#5C523C"), (0.6, "#7A5230")],
        "#A08C70", 0.5, ["#4A2A18", "#7A4422", "#94562C"], scroll, light,
        near=60, end=240, dunes=0.0, bump=0.05,
    )  # fmt: skip
    k.lamp("left", (-46, -20, 40), (0, 20, 0), 60000 * light, "#FFE0B8", 14)
    k.lamp("front", (10, -50, 26), (6, 10, 0), 22000 * light, "#FFD0A0", 12)
    k.lamp("far", (20, 90, 40), (40, 150, 6), 60000 * light, "#E8C8A8", 20)
