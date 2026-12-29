# ABOUTME: The human head of the clips: one clay face with different characters.
# ABOUTME: Axes of the head: the face looks to -y, up is z, the eyes are at z = 0, the chin at -1.1.
import numpy as np

import rzezba as z

EYES = 0.27  # the eyes are at x = -EYES and x = EYES


def face(
    voxel=0.014, heavy=0.0, mouth=0.012, ears=True, neck=True, sad=0.03, wrinkles=1.0
):
    """Clay head. heavy: thicker brow and jaw. mouth: half height of the open mouth.

    sad: how far the corners of the mouth hang down.
    """
    low = -2.3 if neck else -1.35
    c = z.Clay((-1.15, -1.3, low), (1.15, 1.25, 1.4), voxel)
    c.add(z.ball((0, 0.13, 0.32), (0.74, 0.93, 0.84)))
    c.add(z.ball((0, -0.24, -0.26), (0.55, 0.56, 0.82)), 0.25)
    for part in z.both(lambda s: z.limb([(0.55 * s, 0.1, -0.3, 0.15), (0.47 * s, -0.12, -0.72, 0.15 + 0.03 * heavy),
                                         (0.2 * s, -0.55, -0.97, 0.16)])):  # fmt: skip
        c.add(part, 0.2)  # jaw
    c.add(z.ball((0, -0.66, -0.97), (0.19, 0.15, 0.14)), 0.12)  # chin
    for part in z.both(lambda s: z.ball((0.4 * s, -0.5, -0.2), (0.19, 0.17, 0.14))):
        c.add(part, 0.15)  # cheekbones
    for part in z.both(lambda s: z.ball((EYES * s, -0.85, -0.01), (0.2, 0.17, 0.13))):
        c.cut(part, 0.14)  # eye sockets
    brow = 0.07 + 0.025 * heavy
    for part in z.both(lambda s: z.limb([(0.07 * s, -0.8, 0.13, brow), (0.27 * s, -0.79, 0.19, brow),
                                         (0.47 * s, -0.62, 0.16, 0.06), (0.58 * s, -0.42, 0.05, 0.05)])):  # fmt: skip
        c.add(part, 0.12)
    for part in z.both(lambda s: z.ball((EYES * s, -0.61, 0.0), 0.155)):
        c.add(part, 0.03)  # closed eyes
    for part in z.both(lambda s: z.limb([(0.14 * s, -0.74, -0.03, 0.008), (EYES * s, -0.785, -0.055, 0.01),
                                         (0.41 * s, -0.7, -0.03, 0.008)])):  # fmt: skip
        c.cut(part, 0.02)
    # the nose
    c.add(
        z.limb(
            [
                (0, -0.76, 0.16, 0.075),
                (0, -0.86, -0.02, 0.06),
                (0, -0.98, -0.22, 0.07),
                (0, -1.05, -0.36, 0.085),
            ]
        ),
        0.1,
    )
    c.add(
        z.limb(
            [(0, -0.72, 0.1, 0.07), (0, -0.78, -0.12, 0.09), (0, -0.86, -0.34, 0.1)]
        ),
        0.06,
    )  # the body of the nose
    c.add(z.ball((0, -1.04, -0.38), (0.1, 0.1, 0.085)), 0.05)
    for part in z.both(
        lambda s: z.ball((0.115 * s, -0.91, -0.41), (0.075, 0.115, 0.075))
    ):
        c.add(part, 0.06)
    for part in z.both(
        lambda s: z.ball((0.07 * s, -0.96, -0.475), (0.036, 0.065, 0.05))
    ):
        c.cut(part, 0.02)
    # the mouth: a swelling, two lips and the slit between them
    c.add(z.ball((0, -0.66, -0.68), (0.27, 0.17, 0.2)), 0.14)
    for part in z.both(
        lambda s: z.limb(
            [(0.025 * s, -0.85, -0.46, 0.012), (0.035 * s, -0.86, -0.6, 0.014)]
        )
    ):
        c.add(part, 0.05)  # the groove under the nose lies between two ridges
    hang = lambda x: -sad * (x / 0.27) ** 2
    rows = np.linspace(-0.27, 0.27, 9)
    top = [(x, -0.855 + 1.6 * x**2, -0.645 - mouth * 0 + hang(x) + mouth * (1 - (x / 0.27) ** 2) + 0.018 * np.exp(-(((abs(x) - 0.06) / 0.05) ** 2)) - 0.03 * (x / 0.27) ** 2,
            0.047 * (1 - 0.72 * (x / 0.27) ** 2)) for x in rows]  # fmt: skip
    under = [(x * 0.92, -0.845 + 1.7 * x**2, -0.745 + hang(x) - mouth * (1 - (x / 0.27) ** 2) + 0.03 * (x / 0.27) ** 2,
              0.06 * (1 - 0.75 * (x / 0.27) ** 2)) for x in rows]  # fmt: skip
    c.add(z.limb(top), 0.035)
    c.add(z.limb(under), 0.035)
    slit = [
        (
            x * 1.04,
            -0.87 + 1.6 * x**2,
            -0.693 + hang(x),
            0.008 + mouth * (1 - (x / 0.27) ** 2),
        )
        for x in rows
    ]
    c.cut(z.limb(slit), 0.02)
    if mouth > 0.03:  # the dark of an open mouth
        c.cut(z.ball((0, -0.72, -0.693), (0.2, 0.2, mouth)), 0.03)
    if ears:
        for s in (-1, 1):
            c.add(z.ball((0.76 * s, 0.13, -0.08), (0.07, 0.15, 0.24)), 0.05)
            c.add(z.limb([(0.76 * s, -0.02, -0.12, 0.03), (0.81 * s, -0.02, 0.08, 0.035), (0.86 * s, 0.13, 0.17, 0.04),
                          (0.87 * s, 0.27, 0.06, 0.04), (0.83 * s, 0.2, -0.17, 0.035), (0.76 * s, 0.05, -0.32, 0.05)]), 0.03)  # fmt: skip
            c.cut(z.ball((0.86 * s, 0.09, -0.06), (0.06, 0.07, 0.12)), 0.03)
    if neck:
        c.add(
            z.limb(
                [(0, 0.25, -0.6, 0.47), (0, 0.3, -1.3, 0.45), (0, 0.33, -2.2, 0.55)]
            ),
            0.15,
        )
        for part in z.both(
            lambda s: z.limb(
                [
                    (0.5 * s, 0.2, -0.5, 0.09),
                    (0.33 * s, -0.08, -1.3, 0.1),
                    (0.1 * s, -0.2, -2.0, 0.09),
                ]
            )
        ):
            c.add(part, 0.1)
        c.add(z.ball((0, -0.17, -1.35), (0.09, 0.09, 0.12)), 0.1)
    if wrinkles:
        fold = 0.012 * wrinkles
        for i in range(4):  # forehead
            h = 0.36 + 0.105 * i
            c.cut(z.limb([(x, -0.83 + 0.55 * x**2 + 0.6 * (h - 0.36) ** 2, h + 0.025 * np.sin(7 * x + i), fold * (1 - (x / 0.5) ** 2) + 0.002)
                          for x in np.linspace(-0.45, 0.45, 9)]), 0.05)  # fmt: skip
        for part in z.both(
            lambda s: z.limb(
                [
                    (0.17 * s, -0.86, -0.4, fold),
                    (0.28 * s, -0.78, -0.55, fold * 1.3),
                    (0.35 * s, -0.68, -0.76, fold),
                ]
            )
        ):
            c.cut(part, 0.07)  # from the nose to the mouth
        for part in z.both(
            lambda s: z.limb(
                [(0.05 * s, -0.86, 0.1, fold), (0.045 * s, -0.86, 0.27, fold)]
            )
        ):
            c.cut(part, 0.05)
    return c
