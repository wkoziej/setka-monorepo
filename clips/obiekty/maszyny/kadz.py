# ABOUTME: Mossy iron pot with a low turret and an eye, on two machine legs with long steel toes; paint runs down its front.
# ABOUTME: The turret turns round z, the eye moves in its ring, each leg swings from the hip, the runs of paint can sway.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import mechanika as m

PATTERN = "itoito 32b7e943b302684c_6.jpg: omszały garnek z wieżyczką i okiem, skrzynka na boku, dwie mechaniczne nogi z długimi palcami, rude i żółte krople"
SIZE = (13.53, 6.76, 11.22)  # metres: x, y, z
PARTS = ("kadz_wieza", "kadz_oko", "kadz_noga_0", "kadz_noga_1", "kadz_krople")
VIEW = 8
RIM = 8.15  # height of the brim
TOWER, TALL = 1.98, 1.4  # radius and height of the turret
SIDE = (  # height and radius of the pot
    (4.0, 2.4), (4.2, 2.6), (5.2, 2.78), (6.6, 2.92), (7.55, 2.98), (7.7, 3.04), (7.78, 3.2), (8.05, 3.27), (8.15, 3.2), (8.2, 2.9),
)  # fmt: skip
HIPS = ((-3.85, -0.5, 5.0), (5.0, -0.5, 4.7))


def hull(a, w, out=0.0):
    """Point on the pot. a: angle from the front to the right, in radians; w: height."""
    r = np.interp(w, *np.transpose(SIDE)) + out
    return np.stack(np.broadcast_arrays(r * np.sin(a), -r * np.cos(a), w), -1)


def crust(seed):
    """Relief of old moss: runs from top to bottom, broken by lumps."""
    p = np.random.default_rng(seed).uniform(0, 6, 5)
    return lambda s, t: (
        0.010 * np.sin(31 * t + 1.6 * np.sin(2.3 * s + p[0]) + p[1])
        + 0.008 * np.sin(58 * t + 2 * np.sin(4 * s + p[2]))
        + 0.010 * np.sin(13 * t + 5 * s + p[3]) * np.sin(9 * s - 6 * t + p[4])
    )


def torus(r, thick, y=0.0, squash=1.0):
    return m.moved(
        f.tube(f.ring(r, squash * r, thick, 0, 360, 40), 56, 12, closed=False),
        (0, y, 0),
    )


def pits(rng, count):
    """Small dark holes in the moss of the pot, more of them in the middle of the front."""
    out = []
    for _ in range(count):
        a, w = rng.normal(0, 1.1), rng.uniform(4.3, 7.5)
        r = 0.03 + 0.07 * rng.random() ** 3
        form = f.ball((r, 0.05, r * rng.uniform(0.9, 2.2)), steps=6, sides=8)
        out.append(f.turned(form, np.degrees(a), 2, tuple(hull(a, w, 0.0))))
    return out


def leg(rng, side):
    """Forms of one leg with the hip at the origin: rust, dark and steel. side: -1 is the left leg."""
    rust, dark, steel = [], [], []
    rust += [torus(0.72, 0.15), torus(0.7, 0.1, -0.24), torus(0.7, 0.1, 0.24), torus(0.5, 0.05, -0.3)]  # fmt: skip
    dark += [m.disc(0.42, 0.6, 3), f.ball((0.6, 0.12, 0.6))]
    rust += [m.moved(m.disc(r, deep, 2), q) for r, deep, q in (
        (0.24, 0.5, (0.04, -0.3, 0.1)), (0.17, 0.35, (-0.18, -0.42, -0.5)), (0.27, 0.45, (0.55 * side, -0.1, -1.05)),
        (0.24, 0.4, (-0.5 * side, 0.05, -1.25)), (0.26, 0.5, (0.42 * side, -0.05, -2.25)), (0.2, 0.36, (-0.4 * side, -0.1, -2.6)))]  # fmt: skip
    steel += [m.moved(m.disc(0.16, 0.3, 2), (0.2, -0.45, -0.52)), torus(0.58, 0.035, -0.32)]  # fmt: skip
    rust.append(m.block(0.75, 0.4, 0.42, (0.75 * side, 0, -1.3), 0.9, count=64))
    # shin: a bundle of rods between plates
    ankle = HIPS[0 if side < 0 else 1][2] - 1.45
    dark.append(f.tube([(0, 0, -0.5, 0.26), (0, 0, -ankle, 0.24)], 14, 14))
    for x in np.linspace(-0.27, 0.27, 5):
        y = -0.3 + 0.8 * x**2
        rust.append(f.tube([(x, y, -0.45, 0.07), (x, y, -ankle, 0.065)], 20, 8, relief=f.folds(3, 0.2, int(50 * x + 20))))  # fmt: skip
        rust.append(f.tube([(x, 0.3, -0.45, 0.07), (x, 0.3, -ankle, 0.065)], 12, 8))
    for w in (-0.95, -1.6, -2.3, -2.95):
        rust.append(m.moved(m.block(0.78, 0.72, 0.13, (0, 0, 0), 1, 0.03, 0.03, count=64), (0, 0, w)))  # fmt: skip
    for i in range(5):  # hoses
        x, w = rng.choice((-1, 1)) * rng.uniform(0.35, 0.6), rng.uniform(-1.5, -0.3)
        dark.append(f.tube([(0.2 * x, -0.35, w + 0.3, 0.035), (1.5 * x, -0.3, w - 0.1, 0.035), (1.3 * x, -0.25, w - 0.7, 0.035), (0.4 * x, -0.3, w - 1.0, 0.035)], 26, 7))  # fmt: skip
    # foot: a knot of joints and long toes
    knot = np.array((0, 0, -ankle - 0.1))
    dark.append(f.ball((0.85, 0.7, 0.4), tuple(knot)))
    for x, y, r in ((-0.55, -0.55, 0.27), (0.02, -0.68, 0.3), (0.55, -0.52, 0.27), (-0.2, -0.6, 0.18), (0.85, -0.2, 0.22), (-0.88, -0.2, 0.22)):  # fmt: skip
        rust.append(m.moved(m.disc(r, 0.4, 2), knot + (x, y, 0.02)))
    ground = -HIPS[0 if side < 0 else 1][2]
    for i, a in enumerate(np.radians((-172, -130, -95, -52, -12, 60, 122))):
        far = rng.uniform(1.95, 2.45) * (0.85 if i == 2 else 1)
        way = np.array((np.cos(a), np.sin(a), 0))
        points = [knot + 0.5 * way, knot + 0.42 * far * way + (0, 0, 0.02)]
        tip = far * way + (0, 0, ground + 0.17)
        middle = 0.45 * points[1] + 0.55 * tip
        rust.append(m.ribbed([(*points[0], 0.21), (*points[1], 0.19), (*middle, 0.16)], 7, 0.09, 12, 40))  # fmt: skip
        rust.append(f.ball(0.24, tuple(points[1]), 10, 14))
        steel.append(f.tube([(*(points[1] + (0, 0, 0.12)), 0.09), (*middle, 0.16), (*(0.5 * middle + 0.5 * tip), 0.15), (*tip, 0.17)], 20, 12, relief=f.folds(2, 0.1, i)))  # fmt: skip
    return rust, dark, steel


def runs():
    """Paint that runs down from the turret over the brim and hangs in front of the pot."""
    red, ochre = [], []
    for i, (x, start, low, r) in enumerate((
        (0.62, 8.45, 5.8, 0.045), (1.2, 9.1, 3.3, 0.05), (1.36, 9.1, 2.7, 0.038), (1.5, 9.05, 3.6, 0.04), (1.68, 9.08, 3.0, 0.045),
        (1.8, 9.0, 4.4, 0.03), (2.08, 8.1, 5.9, 0.04), (0.95, 8.1, 6.6, 0.03), (-0.6, 8.1, 7.0, 0.03), (2.4, 8.1, 6.4, 0.03))):  # fmt: skip
        path = []
        if start > 8.3:
            y = -np.sqrt(TOWER**2 - x**2) - 0.03
            path += [(x, y, start, 0.5 * r), (x, y, 8.35, r), (x, y - 0.12, 8.24, r)]
        y = -np.sqrt(3.29**2 - x**2) - 0.03
        path += [(x, y + 0.2, 8.2, r), (x, y, 8.08, r)]
        path += [(x + 0.02 * np.sin(7 * q + i), y, 8.0 + (low - 8.0) * q, r * (1.05 - 0.5 * q)) for q in np.linspace(0.08, 1, 6)]  # fmt: skip
        bead = lambda s, t, i=i: 0.35 * np.sin(5.5 * s + i) + 0.2 * np.sin(13 * s + 2 * i)  # fmt: skip
        (red if i in (0, 1, 3, 6) else ochre).append(f.tube(path, 110, 7, relief=bead))
    return red, ochre


def figure():
    root = k.empty("kadz")
    rng = np.random.default_rng(29)
    moss = k.paint("kadz_mech", ["#1C140B", "#4C391C", "#7E6634"], scale=1.1, wrinkles=1.0, rough=0.95, patches=("#43200F", 0.42), low=("#2C160C", 3.6, 5.6))  # fmt: skip
    fur = k.paint("kadz_strzepy", ["#2E2410", "#5A4A20", "#857338"], scale=2, rough=0.95)  # fmt: skip
    under = k.paint("kadz_spod", ["#080504", "#160C08", "#2C1810"], scale=1.5, wrinkles=0.8, rough=0.95)  # fmt: skip
    pit = k.paint("kadz_otwory", ["#060403", "#0E0805"], rough=0.95)
    rust = m.rust("kadz_rdza", ("#180C08", "#40241A", "#70482E"), "#94562C", 0.3, 1.6)
    dark = m.rust("kadz_ciemny", ("#0E0807", "#24140F", "#40261A"), "#5E3018", 0.3, 1.6)
    steel = k.paint("kadz_stal", ["#2C3644", "#566A80", "#8EA4B8"], scale=2, rough=0.4, metal=0.4, patches=("#4A2C1E", 0.5))  # fmt: skip
    red = k.paint("kadz_krople_rude", ["#5A2812", "#8E4A26", "#B07444"], scale=3, rough=0.6)  # fmt: skip
    ochre = k.paint("kadz_krople_zolte", ["#6A5420", "#A08A3C", "#C8B468"], scale=3, rough=0.6)  # fmt: skip
    glass = k.paint("kadz_szklo", ["#4C5464", "#8890A0", "#BCC4CC"], scale=3, rough=0.2, coat=0.6)  # fmt: skip

    # pot with a black ragged bottom
    pot = [*SIDE, (8.18, 0.02)]
    k.add("kadz_garnek", f.upright(f.lathe(pot, 230, 300, relief=crust(1))), moss, root)
    ragged = lambda s, t: 0.09 * np.sin(9 * t + 3 * s) + 0.07 * np.sin(21 * t - 7 * s) + 0.05 * np.sin(12 * s)  # fmt: skip
    base = [(2.95, 0.02), (3.0, 0.8), (3.3, 1.25), (3.8, 1.85), (4.3, 2.1), (4.6, 2.1)]
    k.add("kadz_dno", f.upright(f.lathe(base, 60, 110, relief=ragged, hollow=True)), under, root)  # fmt: skip
    holes = pits(rng, 420)
    marks = ((0.2, 7.3, 0.12, 0.2), (0.36, 6.75, 0.12, 0.13), (0.32, 6.25, 0.12, 0.1), (0.33, 5.05, 0.2, 0.2), (0.1, 5.5, 0.08, 0.08), (-0.5, 5.4, 0.2, 0.08), (0.75, 5.9, 0.1, 0.12), (-0.25, 6.9, 0.08, 0.07))  # fmt: skip
    rims = []
    for a, w, x, h in marks:
        place = tuple(hull(a, w, 0.01))
        holes.append(f.turned(f.ball((x, 0.07, h)), np.degrees(a), 2, place))
        rims.append(f.turned(f.tube(f.ring(x + 0.02, h + 0.02, 0.03, 0, 360, 24), 32, 7), np.degrees(a), 2, tuple(hull(a, w, 0.03))))  # fmt: skip
    k.add("kadz_dziury", f.gather(holes), pit, root)
    k.add("kadz_obrzeza", f.gather(rims), moss, root)

    # moss tufts on the pot and the brim, dark drops from the lower edge
    n = 5200
    a, w = rng.uniform(0, f.TAU, n), 4.1 + 4.0 * rng.random(n)
    out = np.stack([np.sin(a), -np.cos(a), 0 * a], -1)
    tufts = [czesci.hairs(hull(a, w, -0.02), 0.5 * out + rng.normal(0, 0.2, (n, 3)) - (0, 0, 0.8), rng.uniform(0.07, 0.24, n), np.full(n, 0.022), (0, 0, 0), 0.03, 3, 4, 2)]  # fmt: skip
    a = rng.uniform(0, f.TAU, 700)
    tufts.append(m.drips(hull(a, np.full(700, 7.86), -0.06), 0.08, 0.5, 0.035, 5))
    k.add("kadz_kosmyki", f.gather(tufts), fur, root)
    a = rng.uniform(0, f.TAU, 620)
    drops = [m.drips(hull(a, rng.uniform(4.0, 4.4, 620), -0.05), 0.08, 0.5, 0.03, 6)]
    a, q = rng.uniform(0, f.TAU, 260), rng.uniform(0.3, 1, 260)
    w = np.interp(2.3 * q, [r for _, r in base[:5]], [h for h, _ in base[:5]]) + 0.12
    drops.append(m.drips(np.stack([2.2 * q * np.sin(a), -2.2 * q * np.cos(a), w], -1), 0.12, 0.9, 0.032, 7))  # fmt: skip
    # black hollow that is torn out of the lower edge at the front
    a = rng.uniform(0, f.TAU, 40)
    hollow = [f.turned(f.ball((1.25, 0.1, 0.5)), 6, 2, tuple(hull(0.1, 4.45)))]
    for q in a:
        place = hull(0.1 + 0.42 * np.cos(q), 4.45 + 0.42 * np.sin(q), -0.02)
        hollow.append(f.ball((0.2, 0.09, 0.17), tuple(place), 8, 10))
    hollow.append(f.turned(f.ball((0.75, 0.1, 0.95)), -58, 2, tuple(hull(np.radians(-58), 6.4, -0.02))))  # fmt: skip
    k.add("kadz_wneka", f.gather(hollow), pit, root)
    k.add("kadz_sople", f.gather(drops), under, root)

    # box under the brim on the left
    turn = -58
    case = [m.block(1.15, 0.8, 1.3, (0, 0, -0.65), 0.95, 0.08, 0.16)]
    case += [m.moved(m.disc(0.3, 0.2, 3), (0, -0.42, 0.22))]
    k.add("kadz_skrzynka", f.turned(f.gather(case), turn, 2, tuple(hull(np.radians(turn), 7.0, 0.05))), moss, root)  # fmt: skip
    prop = [m.block(1.0, 0.7, 0.7, (0, 0, -0.5), 1.2, 0.08, 0.12, count=64), f.ball((0.3, 0.4, 0.35), (0.1, 0, -0.75))]  # fmt: skip
    k.add("kadz_wspornik", f.turned(f.gather(prop), turn, 2, tuple(hull(np.radians(turn), 6.15, -0.08))), under, root)  # fmt: skip

    # turret and eye
    tower = k.empty("kadz_wieza", root, (0, 0, RIM))
    side = [(-0.1, TOWER), (0.5, TOWER), (1.05, 0.98 * TOWER), (1.28, 0.93 * TOWER), (1.38, 0.8 * TOWER), (TALL, 0.02)]  # fmt: skip
    k.add("kadz_beben", f.upright(f.lathe(side, 110, 220, relief=crust(2))), moss, tower)  # fmt: skip
    spots = []
    for _ in range(110):
        a, r = rng.uniform(-np.pi, np.pi), rng.uniform(0.025, 0.07)
        spots.append(f.turned(f.ball((r, 0.05, 1.6 * r), steps=6, sides=8), np.degrees(a), 2, (TOWER * np.sin(a), -TOWER * np.cos(a), rng.uniform(0.15, 1.0))))  # fmt: skip
    k.add("kadz_beben_dziury", f.gather(spots), pit, tower)
    n = 1500
    a, q = rng.uniform(0, f.TAU, n), rng.uniform(0.75, 0.96, n)
    roots = np.stack([TOWER * q * np.sin(a), -TOWER * q * np.cos(a), np.interp(q, (0.8, 0.93, 0.96), (1.36, 1.26, 1.12))], -1)  # fmt: skip
    ways = np.stack([np.sin(a), -np.cos(a), 0.6 + 0 * a], -1) + rng.normal(0, 0.4, (n, 3))  # fmt: skip
    k.add("kadz_beben_mech", czesci.hairs(roots, ways, rng.uniform(0.05, 0.2, n), np.full(n, 0.02), (0, 0, 0), 0.03, 3, 4, 8), fur, tower)  # fmt: skip
    x = 0.68
    face = -np.sqrt(TOWER**2 - x**2)
    turn = np.degrees(np.arctan2(x, -face))
    frame = [torus(0.44, 0.1, -0.1), torus(0.33, 0.05, -0.17), m.moved(m.disc(0.46, 0.4, 1), (0, 0.12, 0))]  # fmt: skip
    k.add("kadz_oprawa", f.turned(f.gather(frame), turn, 2, (x, face, 0.7)), rust, tower)  # fmt: skip
    eye = k.empty("kadz_oko", tower, (x, face - 0.08, 0.7), (0, 0, turn))
    k.add("kadz_galka", f.ball((0.31, 0.16, 0.31)), dark, eye)
    k.add("kadz_soczewka", f.ball((0.13, 0.08, 0.22), (0.1, -0.12, 0.02)), glass, eye)
    k.add("kadz_powieki", f.gather([f.tube([(-0.05, -0.16, -0.27, 0.025), (-0.03, -0.18, 0.27, 0.025)], 8, 7), f.tube([(-0.28, -0.1, 0.03, 0.02), (-0.04, -0.18, 0.05, 0.02)], 8, 7)]), rust, eye)  # fmt: skip
    spikes = [f.tube([(px, -1.2, 1.05, 0.05), (px + 0.02, -1.2, 1.3 + 0.5 * h, 0.04), (px, -1.2, 1.3 + h, 0.008)], 50, 7, relief=lambda s, t: 0.35 * np.sin(17 * s) + 0.2 * np.sin(31 * s)) for px, h in ((0.55, 1.75), (1.2, 0.85), (1.45, 0.4))]  # fmt: skip
    k.add("kadz_prety", f.gather(spikes), red, tower)

    # axles and legs
    left, right = HIPS
    axles = [
        m.ribbed([(-2.2, -0.5, 5.0, 0.36), (-3.05, -0.5, 5.0, 0.32)], 3, 0.12, 20),
        f.tube([(-2.9, -0.5, 5.0, 0.16), (*left, 0.16)], 8, 12),
        m.moved(
            m.block(0.35, 0.8, 0.95, (0, 0, -0.45), 0.9, count=64), (-2.6, -0.5, 5.0)
        ),
        f.tube(
            [(2.1, -0.5, 4.85, 0.24), (3.4, -0.5, 4.82, 0.2), (*right, 0.22)],
            24,
            14,
            relief=f.folds(1.5, 0.15, 3),
        ),
        m.moved(
            m.block(1.9, 0.5, 0.16, (0, 0, 0), 1, 0.03, 0.03, count=64),
            (3.45, -0.5, 4.98),
        ),
        m.moved(m.disc(0.27, 0.5, 2), (3.7, -0.65, 4.2)),
        f.tube(
            [
                (2.5, -0.6, 4.5, 0.05),
                (3.0, -0.65, 4.15, 0.05),
                (3.7, -0.65, 4.2, 0.06),
                (4.6, -0.6, 4.4, 0.06),
            ],
            24,
            8,
        ),
    ]
    k.add("kadz_osie", f.gather(axles), rust, root)
    for i, (hip, s) in enumerate(zip(HIPS, (-1, 1), strict=True)):
        limb = k.empty(f"kadz_noga_{i}", root, hip)
        for name, forms, look in zip(("rdza", "ciemna", "stal"), leg(rng, s), (rust, dark, steel), strict=True):  # fmt: skip
            if name == "rdza" and i == 0:  # two rods that point back from the foot
                forms += [f.tube([(0, -0.3, w, 0.05), (-1.9, -0.45, w + 0.06, 0.04)], 12, 7) for w in (-3.45, -3.62)]  # fmt: skip
                forms.append(m.moved(m.disc(0.1, 0.3, 1), (-1.9, -0.45, -3.4)))
            k.add(f"kadz_noga_{name}_{i}", f.gather(forms), look, limb)
        n = 260
        roots = np.stack([rng.uniform(-0.8, 0.8, n), rng.uniform(-0.5, 0.5, n), rng.uniform(-3.7, -3.2, n)], -1)  # fmt: skip
        roots[: n // 2, 2] = rng.uniform(-0.9, 0.2, n // 2)
        k.add(f"kadz_noga_strzepy_{i}", m.drips(roots, 0.1, 0.5, 0.025, 30 + i, 0.4), dark, limb)  # fmt: skip

    sway = k.empty("kadz_krople", root, (1.2, -3.2, RIM))
    for name, forms, look in zip(("rude", "zolte"), runs(), (red, ochre), strict=True):
        k.add(f"kadz_krople_{name}", m.moved(f.gather(forms), (-1.2, 3.2, -RIM)), look, sway)  # fmt: skip
    return root
