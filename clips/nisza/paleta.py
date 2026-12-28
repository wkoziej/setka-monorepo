"""The colours of the clip in OKLCH: lightness, chroma, hue.

Rule 60/30/10. 60 %: the night. 30 %: neighbours of the night (analogous colours).
10 %: the opposite side of the wheel (complementary accent): light, brass and the finger.
"""

import math


def oklch(light, chroma, hue):
    a, b = (chroma * f(math.radians(hue)) for f in (math.cos, math.sin))
    lms = [
        (light + 0.3963377774 * a + 0.2158037573 * b) ** 3,
        (light - 0.1055613458 * a - 0.0638541728 * b) ** 3,
        (light - 0.0894841775 * a - 1.2914855480 * b) ** 3,
    ]
    rows = (
        (4.0767416621, -3.3077115913, 0.2309699292),
        (-1.2684380046, 2.6097574011, -0.3413193965),
        (-0.0041960863, -0.7034186147, 1.7076147010),
    )
    out = "#"
    for row in rows:
        c = min(1.0, max(0.0, sum(k * v for k, v in zip(row, lms, strict=True))))
        c = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
        out += f"{round(c * 255):02X}"
    return out


COOL = {
    "NIGHT": (0.20, 0.06, 280),
    "INDIGO": (0.42, 0.12, 282),
    "BLUE": (0.52, 0.10, 256),
    "MIST": (0.66, 0.07, 262),
    "PLUM": (0.44, 0.11, 318),
    "MAUVE": (0.60, 0.09, 312),
}
WARM = {
    "BRASS": (0.76, 0.13, 78),
    "SKIN": (0.78, 0.085, 65),
    "CREASE": (0.44, 0.08, 60),
    "WINDOW": (0.86, 0.11, 82),
    "TEA": (0.72, 0.13, 66),
    "MOON": (0.74, 0.025, 88),
    "BONE": (0.92, 0.04, 88),
}
HEX = {name: oklch(*v) for name, v in {**COOL, **WARM}.items()}
CITY = [HEX[n] for n in ("INDIGO", "BLUE", "MIST", "PLUM", "MAUVE")]
DARK = "#100F18"
