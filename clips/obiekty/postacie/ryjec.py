# ABOUTME: Mossy log that flies head first: a round tin face with goggles and a drill for a nose, on dripping columns.
# ABOUTME: ryjec_wiertlo turns round its own x axis; ryjec_leb is the face; ryjec_iskra is a small flame in the air.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kit as k
import mechanika as m
import zielnik as z

PATTERN = "itoito 5ab4e54402d9777f_6.jpg: omszały pień lecący skosem, okrągła blaszana twarz z goglami, spiralny ryj, słupy jak zacieki, pęk rur, wiszące krople, iskra"
SIZE = (9.19, 8.20, 10.47)  # metres: x, y, z
PARTS = ("ryjec_tulow", "ryjec_leb", "ryjec_wiertlo", "ryjec_iskra")
HEAD = np.array((1.6, -1.6, 5.4))
WAY = f.unit(np.array((0.56, -0.7, 0.42)))
LONG = 8.0


LOG = [
    (-LONG + 0.05, 0.3),
    (-LONG + 0.8, 0.62),
    (-5.5, 0.95),
    (-3.5, 1.2),
    (-2, 1.36),
    (-0.5, 1.45),
    (0, 1.45),
]  # x, radius


def trunk():
    bark = lambda s, t: 0.09 * np.abs(np.sin(11 * t + 0.5 * np.sin(2 * s))) + 0.04 * np.sin(5 * t + 1.4 * s) + 0.03 * np.sin(3.1 * s + 2 * t)  # fmt: skip
    side = [(-LONG, 0.02), *LOG, (0.02, 0.02)]
    return f.lathe(side, 160, 120, relief=bark)


def figure():
    root = k.empty("ryjec")
    moss = k.paint("ryjec_kora", ["#1A1A10", "#3E3C24", "#6C644A"], scale=1.3, wrinkles=1.0, patches=("#3E5420", 0.4), bands=0.6, rough=0.95)  # fmt: skip
    tin = m.rust("ryjec_blacha", ("#5A4A3E", "#947E6C", "#C4B09C"), "#6A3820", 0.4, 1.1)
    dark = m.rust(
        "ryjec_ciemny", ("#14100C", "#362C22", "#5E5040"), "#4A2818", 0.25, 1.5
    )
    slime = k.paint("ryjec_zaciek", ["#2E241C", "#64503E", "#988068"], scale=0.9, wrinkles=1.0, patches=("#28241A", 0.35), rough=0.8)  # fmt: skip
    yaw = np.degrees(np.arctan2(WAY[1], WAY[0]))
    lift = -np.degrees(np.arcsin(WAY[2]))
    body = k.empty("ryjec_tulow", root, HEAD, (0, lift, yaw))
    log = trunk()
    k.add("ryjec_pien", log, moss, body)
    places, ways = czesci.sow(log, 3000, None, 2)
    ways = ways + (-0.9, 0, 0)
    keep = places[:, 0] > -LONG
    k.add(
        "ryjec_mech",
        czesci.hairs(
            places[keep], ways[keep], 0.17, 0.022, (0, 0, -0.35), 0.15, 5, 3, 3
        ),
        moss,
        body,
    )
    cables = []
    rng = np.random.default_rng(6)
    for a in np.arange(9) * 0.42 + 0.2:
        line = []
        for x in np.linspace(-0.1, -rng.uniform(2, 6), 9):
            q = np.interp(x, *np.transpose(LOG)) + 0.07
            line.append(
                (x, q * np.cos(a + 0.12 * np.sin(x)), q * np.sin(a + 0.12 * np.sin(x)))
            )
        cables.append(czesci.wire(line, 0.035, 50, 7))
    k.add("ryjec_przewody", f.gather(cables), dark, body)

    head = k.empty("ryjec_leb", body, (0, 0, 0))
    face = [
        (-0.55, 1.5),
        (-0.5, 1.72),
        (0.0, 1.7),
        (0.04, 1.58),
        (0.14, 1.2),
        (0.24, 0.65),
        (0.27, 0.02),
    ]
    k.add("ryjec_twarz", f.lathe(face, 70, 90), tin, head)
    hoops = [
        f.turned(
            f.tube(f.ring(q, q, r, n=49), 100, 10, closed=True, hint=(0, 1, 0)),
            90,
            2,
            (x, 0, 0),
        )
        for q, r, x in ((1.72, 0.05, -0.02), (1.76, 0.06, -0.5))
    ]
    k.add("ryjec_obrecze", f.gather(hoops), dark, head)
    # in the plane of the face: +y is the right side of the picture, z is up
    for side, y, w in (("l", -0.95, 0.5), ("p", 0.12, 0.85)):
        rim = f.turned(
            f.gather(
                [m.disc(0.46, 0.4, 3), m.moved(d.coil(0.32, 0.035, 3), (0, -0.25, 0))]
            ),
            90,
            2,
            (0.24, y, w),
        )
        k.add(f"ryjec_gogle_{side}", rim, dark, head)
        hoop = f.tube(f.ring(0.5, 0.5, 0.07, n=33), 60, 10, closed=True, hint=(0, 1, 0))
        k.add(f"ryjec_oprawa_{side}", f.turned(hoop, 90, 2, (0.42, y, w)), tin, head)
    mouth = [
        f.box((0.1, 0.62, 0.16), (0.2, -0.75, -0.2)),
        f.tube(
            [
                (0.2, -1.1, -0.35, 0.03),
                (0.3, -0.7, -0.6, 0.03),
                (0.33, -0.3, -0.4, 0.03),
            ],
            20,
            8,
        ),
    ]
    mouth += [
        f.turned(m.disc(0.2, 0.3, 2), 90, 2, (0.05, y, w))
        for y, w in ((1.2, -0.35), (-1.05, -0.95))
    ]
    k.add("ryjec_usta", f.gather(mouth), dark, head)
    dots = [
        (0.2, 1.25 * q * np.cos(a), 1.25 * q * np.sin(a))
        for a, q in zip(rng.uniform(0, f.TAU, 26), rng.uniform(0.6, 1, 26), strict=True)
    ]
    cheeks = [
        f.turned(
            f.turned(m.block(0.75, 0.08, 0.5, (0, 0, -0.25), 0.7, 0.03, 0.1), a, 1),
            90,
            2,
            (x, y, w),
        )
        for y, w, a, x in (
            (1.05, 0.55, -25, 0.16),
            (1.15, -0.55, 40, 0.13),
            (-0.55, -0.95, -10, 0.18),
            (-1.2, -0.1, 80, 0.12),
        )
    ]
    k.add("ryjec_policzki", f.gather(cheeks), tin, head)
    k.add("ryjec_nity", m.bolts(dots, 0.05, "x"), dark, head)
    frame = [
        f.tube([(-0.2, 1.45, w, 0.05), (0.5, 2.0, w + 0.05, 0.05)], 10, 8)
        for w in (-0.75, 0.3)
    ] + [
        f.turned(m.disc(0.24, 0.35, 2), 90, 2, (0.45, 1.85, -0.75)),
        f.turned(m.disc(0.18, 0.3, 2), 90, 2, (0.5, 1.9, 0.33)),
    ]
    k.add("ryjec_stelaz", f.gather(frame), dark, head)
    drill = k.empty("ryjec_wiertlo", head, (0.2, 0.5, -0.15))
    a = np.linspace(0, 8.5 * f.TAU, 240)  # the band that winds round the snout
    x = np.linspace(0.05, 2.85, 240)
    q = np.interp(x, (0, 0.5, 1.6, 2.8), (0.58, 0.45, 0.33, 0.3))
    wrap = f.tube(
        np.stack([x, q * np.cos(a), q * np.sin(a), 0.075 + 0.02 * np.sin(1.7 * a)], -1),
        480,
        8,
    )
    nose = [(0, 0, 0, 0.55), (0.5, 0, 0, 0.42), (1.6, 0, 0, 0.3), (2.8, 0, 0, 0.27)]
    k.add("ryjec_ryj", f.gather([f.tube(nose, 170, 40), wrap]), tin, drill)
    k.add(
        "ryjec_ryj_koniec",
        f.turned(m.disc(0.2, 0.2, 2), 90, 2, (2.98, 0, 0)),
        dark,
        drill,
    )

    # what hangs and stands straight, whatever the log does
    at = lambda t: HEAD - WAY * t
    columns = []
    for i, t in enumerate((1.8, 2.5, 3.2, 4.0, 4.9, 5.8, 6.7, 7.4)):
        p = at(t) + (rng.uniform(-0.3, 0.3), rng.uniform(-0.4, 0.4), 0)
        r = rng.uniform(0.18, 0.44)
        columns.append(
            f.tube(
                [
                    (*p, 1.1 * r),
                    (p[0], p[1], 0.6 * p[2], r),
                    (p[0] + 0.05, p[1], 0.3 * p[2], 0.6 * r),
                    (p[0], p[1], 0.1, 0.75 * r),
                ],
                60,
                22,
                relief=f.folds(1.6, 0.22, i),
            )
        )
    k.add("ryjec_slupy", f.gather(columns), slime, root)
    pipes = []
    for i in range(30):
        t = rng.uniform(1.8, 7.0)
        p = at(t) + (0, rng.uniform(-0.3, 0.7), 0.4)
        high = rng.uniform(5.6, 10.2)
        r = 0.035 + 0.13 * rng.random() ** 2
        pipes.append(
            f.tube(
                [
                    (*p, r),
                    (p[0], p[1], (p[2] + high) / 2, 0.8 * r),
                    (p[0], p[1], high - 0.4, r),
                    (p[0], p[1], high, 1.5 * r),
                ],
                50,
                16,
                relief=f.folds(2.4, 0.2, i),
            )
        )
    k.add("ryjec_rury", f.gather(pipes), slime, root)
    under = [
        at(t) + (rng.normal(0, 0.4), rng.normal(0, 0.5), -1.15)
        for t in rng.uniform(-0.4, 5, 150)
    ]
    k.add("ryjec_krople", m.drips(np.array(under), 0.2, 2.6, 0.035, 4), dark, root)
    pods, threads = [], []
    for i, (x, w, r) in enumerate(
        (
            (-0.5, 8.2, 0.28),
            (0.9, 9.2, 0.26),
            (0.95, 8.0, 0.16),
            (1.7, 9.7, 0.34),
            (1.75, 8.4, 0.28),
            (2.0, 9.2, 0.2),
        )
    ):
        pods.append(m.moved(f.ball(r, steps=30, sides=30), (x, 0.3, w)))
        pods[-1].verts[:, 2] += 0.05 * np.sin(
            17 * pods[-1].verts[:, 0]
        ) + 0.05 * np.sin(23 * pods[-1].verts[:, 1])
        threads.append(f.tube([(x, 0.3, w, 0.014), (x, 0.3, 10.1, 0.014)], 4, 6))
        threads.append(
            m.drips(
                np.array(
                    [(x + q, 0.3, w - 0.5 * r) for q in np.linspace(-0.7, 0.7, 7) * r]
                ),
                0.3,
                1.8,
                0.02,
                i,
            )
        )
    k.add("ryjec_kokony", f.gather(pods + threads), slime, root)
    spark = k.empty("ryjec_iskra", root, (5.4, -0.5, 1.1))
    flame = [
        f.tube(
            [
                (x, 0, -0.35, 0.035),
                (0.6 * x, 0, 0.1, 0.05),
                (0.3 * x, 0, 0.5 + 2 * abs(x), 0.004),
            ],
            20,
            8,
        )
        for x in (-0.12, 0, 0.1)
    ]
    k.add(
        "ryjec_plomien",
        f.gather(flame),
        z.light("ryjec_plomien", "#FFB878", 1.8),
        spark,
    )
    k.add(
        "ryjec_blask",
        f.ball((0.5, 0.5, 0.9), (0, 0, 0.1)),
        z.halo("ryjec_blask", "#FF7A28", 1.0),
        spark,
    )
    return root
