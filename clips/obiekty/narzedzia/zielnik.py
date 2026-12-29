# ABOUTME: Leaves, twigs and glowing materials that several objects share: glass bubble, light, lit paper.
# ABOUTME: A leaf has s from root (0) to tip (1) and c across it (-1 to 1), so a film can bend it.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k


# --- forms ---
def sheet(place, nu, nv):
    """Surface from place(u, v), with u and v from 0 to 1. s = u, c = v from -1 to 1."""
    u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij")
    verts = np.stack(np.broadcast_arrays(*place(u, v)), -1).reshape(-1, 3)
    i = (np.arange(nu - 1)[:, None] * nv + np.arange(nv - 1)).ravel()
    faces = np.stack([i, i + nv, i + nv + 1, i + 1], -1).tolist()
    return f.Shape(verts, faces, u.ravel(), 2 * v.ravel() - 1)


def leaf(long, wide, droop=0.2, cup=0.15, point=1.0, wave=0.03, seed=0, nu=22, nv=13):
    """Leaf from the origin along +x, face up. point: 0.6 gives a round tip, 1.5 a sharp one."""
    p = np.random.default_rng(seed).uniform(0, 6.28, 2)

    def place(u, v):
        q = 2 * v - 1
        half = wide / 2 * np.sin(np.pi * u**0.8) ** point + 0.004 * long
        z = cup * wide * q**2 - droop * long * u**2
        z = z + wave * long * np.abs(q) * np.sin(9 * u + p[0] + 2 * q + p[1])
        return u * long, q * half, z

    return sheet(place, nu, nv)


def aim(form, loc, way, face=(0, 0, 1)):
    """Puts the root at loc, the x axis along `way` and the upper side to `face`."""
    x = f.unit(np.asarray(way, float))
    z = np.asarray(face, float)
    z = z - x * (z @ x)
    if np.linalg.norm(z) < 1e-3:
        z = np.cross(x, (1.0, 0, 0))
    z = f.unit(z)
    turn = np.stack([x, np.cross(z, x), z])
    return f.Shape(form.verts @ turn + loc, form.faces, form.s, form.c)


# --- materials ---
def finish(n, skin):
    n("ShaderNodeOutputMaterial", {0: skin})
    return n.material


def _noise(n, rate, detail=5.0):
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    return n("ShaderNodeTexNoise", {0: place, 2: rate, 3: detail, 4: 0.6})


def light(name, color, strength=3.0):
    n = k.shader(name)
    return finish(n, n("ShaderNodeEmission", {0: k.rgba(color), 1: strength}))


def leaf_paint(name, colors, vein="#B8C870", shine=0.0, rate=7.0):
    """Leaf with a midrib and side veins. shine: light that comes through the leaf."""
    n = k.shader(name)
    s = n("ShaderNodeAttribute", out=2, attribute_name="s")
    c = n("ShaderNodeAttribute", out=2, attribute_name="c")
    far = n.math("ABSOLUTE", c)
    m = len(colors)
    color = n.ramp(
        _noise(n, 2.2), [(0.34 + 0.32 * i / (m - 1), h) for i, h in enumerate(colors)]
    )
    slant = n.math("SUBTRACT", s, n.math("MULTIPLY", far, 0.22))
    comb = n.math("ABSOLUTE", n.math("SINE", n.math("MULTIPLY", slant, rate * np.pi)))
    side = n.math("MULTIPLY", n.span(comb, 0.2, 0.0), 0.45)
    veins = n.math("MAXIMUM", side, n.math("MULTIPLY", n.span(far, 0.09, 0.02), 0.8))
    color = n.mix(veins, color, k.rgba(vein))
    bumps = n("ShaderNodeBump", {0: 0.5, 1: 0.05, 3: veins})
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": 0.5,
            "Normal": bumps,
            "Emission Color": color,
            "Emission Strength": shine,
        },
    )
    through = n("ShaderNodeBsdfTranslucent", {0: color})
    return finish(n, n("ShaderNodeMixShader", {0: 0.3, 1: skin, 2: through}))


def halo(name, color, strength=1.5):
    """Shine round a lamp, for a ball: bright in the middle, nothing at the edge."""
    n = k.shader(name)
    n.material.surface_render_method = "BLENDED"
    edge = n("ShaderNodeLayerWeight", {0: 0.5}, out=1)
    near = n.math("POWER", n.math("SUBTRACT", 1.0, edge), 3.0)
    clear = n("ShaderNodeBsdfTransparent")
    shine = n("ShaderNodeEmission", {0: k.rgba(color), 1: strength})
    part = n.math("MULTIPLY", near, 0.45)
    return finish(n, n("ShaderNodeMixShader", {0: part, 1: clear, 2: shine}))


def bubble(name, tint, heart=None, strength=2.0, body=0.25, stain=None):
    """Clear glass. heart: color of a light in its middle, for a ball. body: how much the glass hides.

    stain: spots of a second color.
    """
    n = k.shader(name)
    n.material.surface_render_method = "BLENDED"
    edge = n("ShaderNodeLayerWeight", {0: 0.5}, out=1)
    core = n.math("POWER", n.math("SUBTRACT", 1.0, edge), 5.0) if heart else 0.0
    color = k.rgba(tint)
    if stain:
        color = n.mix(n.span(_noise(n, 1.6), 0.4, 0.62), color, k.rgba(stain))
    glow = n.mix(core, color, k.rgba(heart or tint))
    power = n.math("ADD", n.math("MULTIPLY", core, strength), 0.12)
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": 0.12,
            "Coat Weight": 0.5,
            "Emission Color": glow,
            "Emission Strength": power,
        },
    )
    hide = n.math("ADD", n.math("MULTIPLY", n.math("POWER", edge, 2.5), 0.6), body)
    hide = n.math("ADD", hide, n.math("MULTIPLY", core, 0.7), clamp=True)
    clear = n("ShaderNodeBsdfTransparent")
    return finish(n, n("ShaderNodeMixShader", {0: hide, 1: clear, 2: skin}))


def lit(name, colors, heart, strength=1.0, reach=1.0, weave=14.0):
    """Porous paper or moss with a light behind it: brightest where s = 0, dark where s = reach."""
    n = k.shader(name)
    s = n("ShaderNodeAttribute", out=2, attribute_name="s")
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    cells = n("ShaderNodeTexVoronoi", {0: place, 2: weave}, out=0)
    pores = n.span(cells, 0.05, 0.6)
    m = len(colors)
    tone = n.math(
        "ADD", n.math("MULTIPLY", _noise(n, 1.4), 0.7), n.math("MULTIPLY", pores, 0.3)
    )
    color = n.ramp(tone, [(0.3 + 0.4 * i / (m - 1), h) for i, h in enumerate(colors)])
    near = n.math("POWER", n.span(s, reach, 0.0), 1.6)
    power = n.math("MULTIPLY", near, n.math("ADD", n.math("MULTIPLY", pores, 0.8), 0.4))
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": 0.9,
            "Normal": n("ShaderNodeBump", {0: 0.7, 1: 0.03, 3: pores}),
            "Emission Color": n.mix(near, color, k.rgba(heart)),
            "Emission Strength": n.math("MULTIPLY", power, strength),
        },
    )
    return finish(n, skin)
