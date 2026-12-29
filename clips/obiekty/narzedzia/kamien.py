# ABOUTME: Porous stone for several objects: rough relief, holes and a pumice material.
# ABOUTME: warm() stores the light of a lamp on the skin in c, so the stone looks lit without a lamp.
import zaplecze  # noqa: F401
import numpy as np

import forma as f
import kit as k
import rzezba
import zielnik as z


def rough(rate, depth, seed=0, waves=14):
    """Smooth lumps for Clay.carve(): fn(points) gives a height up to about `depth`."""
    rng = np.random.default_rng(seed)
    ways = (
        f.unit(rng.normal(0, 1, (waves, 3))) * rate * rng.uniform(0.5, 1.6, (waves, 1))
    )
    phase = rng.uniform(0, f.TAU, waves)
    return lambda p: depth * np.sin(p @ ways.T + phase).sum(-1) / waves**0.5


def strap(points, wide, steps=40):
    """Limb along (x, y, z, radius) that is `wide` times deeper in y than in the plane of the picture."""
    points = np.array(points, float)
    middle = points[:, 1].mean()
    points[:, 1] = (points[:, 1] - middle) / wide
    distance, low, high = rzezba.limb(points, steps)
    ratio, shift = np.array((1, wide, 1)), np.array((0, middle, 0))
    return (
        lambda p: distance((p - shift) / ratio),
        low * ratio + shift,
        high * ratio + shift,
    )


def holes(clay, places, sizes, k_=0.05):
    for place, size in zip(places, sizes, strict=True):
        clay.cut(rzezba.ball(place, size), k_)
    return clay


def warm(clay, form, lamps, reach=1.0, gap=0.3):
    """Stores the light of the lamps ((x, y, z), power) in c, with the shadows that the clay throws.

    reach: distance in metres where a lamp of power 1 gives full light. gap: free space round a lamp.
    """
    v = form.verts
    slope = [np.zeros(len(v)) for _ in range(3)]
    last = np.array(clay.d.shape) - 1

    def look(p):
        i = np.clip(np.rint((p - clay.low) / clay.voxel).astype(int), 0, last)
        return clay.d[i[:, 0], i[:, 1], i[:, 2]]

    for i in range(3):
        step = np.eye(3)[i] * 2 * clay.voxel
        slope[i] = look(v + step) - look(v - step)
    normal = f.unit(np.stack(slope, -1) + 1e-9)
    total = np.zeros(len(v))
    for place, power in lamps:
        way = np.array(place) - v
        far = np.linalg.norm(way, axis=1)
        way /= far[:, None]
        open_ = np.ones(len(v))
        for t in np.linspace(0.04, 1, 40):
            q = (
                v
                + normal * 2.5 * clay.voxel
                + way * (t * np.maximum(far - gap, 0))[:, None]
            )
            open_ = np.minimum(open_, np.clip(look(q) / clay.voxel + 0.8, 0, 1))
        face = np.clip((normal * way).sum(1) * 0.9 + 0.1, 0, 1)
        total += power * face * open_ * reach**2 / (far**2 + 0.15 * reach**2)
    form.c = np.clip(total, 0, 1.5)
    return form


def cold(form):
    """Clears c: tubes, lathes and sheets use it for another thing, and pumice() would shine."""
    form.c = np.zeros(len(form.verts))
    return form


def pumice(
    name,
    colors,
    glow="#FFB040",
    strength=1.0,
    pores=6.0,
    amount=0.5,
    dark="#17120E",
    bump=0.05,
    wide=1.0,
):
    """Stone with pores. pores: number per metre. amount: share of open pores. c: light of a near lamp.

    Only warm() gives a correct c. Use cold() for a form that no lamp lights.
    """
    n = k.shader(name)
    place = n("ShaderNodeAttribute", out=1, attribute_name="rest")
    c = n("ShaderNodeAttribute", out=2, attribute_name="c")

    def noise(rate, detail=6.0):
        return n("ShaderNodeTexNoise", {0: place, 2: rate / wide, 3: detail, 4: 0.65})

    big, fine = noise(0.9), noise(9.0, 8.0)
    spots = n("ShaderNodeVectorMath", {0: place, 1: n("ShaderNodeVectorMath", {
        0: n("ShaderNodeTexNoise", {0: place, 2: 0.8 * pores}, out=1), 3: 0.5 / pores}, operation="SCALE")}, operation="ADD")  # fmt: skip
    solid = None
    for rate, chance in ((pores, 0.0), (2.3 * pores, -0.03)):
        cell = n("ShaderNodeTexVoronoi", {0: spots, 2: rate}, out=0)
        size = n.math(
            "ADD", n.math("MULTIPLY", big, 0.55), 0.55 * amount - 0.27 + chance
        )
        layer = n(
            "ShaderNodeMapRange",
            {0: n.math("SUBTRACT", cell, size), 1: -0.05, 2: 0.08},
            interpolation_type="SMOOTHSTEP",
        )
        solid = n.math("MULTIPLY", solid, layer) if solid else layer
    tone = n.math("ADD", n.math("MULTIPLY", big, 0.6), n.math("MULTIPLY", fine, 0.4))
    m = len(colors)
    color = n.ramp(tone, [(0.36 + 0.3 * i / (m - 1), h) for i, h in enumerate(colors)])
    color = n.mix(solid, n.mix(0.8, color, k.rgba(dark)), color)
    height = n.math(
        "ADD", n.math("MULTIPLY", solid, 0.8), n.math("MULTIPLY", fine, 0.35)
    )
    lit = n.mix(1.0, color, k.rgba(glow), "MULTIPLY")
    skin = n(
        "ShaderNodeBsdfPrincipled",
        {
            "Base Color": color,
            "Roughness": 0.95,
            "Specular IOR Level": 0.15,
            "Normal": n("ShaderNodeBump", {0: 0.9, 1: bump, 3: height}),
            "Emission Color": lit,
            "Emission Strength": n.math("MULTIPLY", c, 4.0 * strength),
        },
    )
    return z.finish(n, skin)
