# ABOUTME: Sky and ground of a world in one call; `light` dims both, so a film can start in the dark.
# ABOUTME: The horizon of the ground takes the lowest color of the sky, so no line is visible between them.
import zaplecze  # noqa: F401
import numpy as np

import kit as k


def dim(color, light):
    """The same color with less light: a hex value again."""
    linear = np.clip(np.array(k.rgba(color)[:3]) * light, 0, 1)
    srgb = np.where(
        linear <= 0.0031308, linear * 12.92, 1.055 * linear ** (1 / 2.4) - 0.055
    )
    return "#" + "".join(f"{round(q * 255):02X}" for q in srgb)


def weather(stops, fill, power, soil, scroll=None, light=1.0, **ground):
    """stops: colors of the sky from the horizon up. soil: colors of the ground. ground: more for kit.ground."""
    k.sky(
        [(q, dim(c, light)) for q, c in stops], fill=fill, fill_strength=power * light
    )
    k.ground(soil, dim(stops[0][1], light), scroll=scroll, **ground)
