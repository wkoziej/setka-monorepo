# ABOUTME: Huge skull of stone that stands in water: smooth dome, belt of pebbles, stone mask with eye frames, wax drips.
# ABOUTME: Bare branches grow round it; the branches, both eyes in the frames and their pupils can move.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kamien
import kit as k
import las
import mechanika as m
import rzezba as r

PATTERN = "itoito 46a2ec165406ff3e_3.jpg: czaszka-skała z gładką kopułą, pasem kamyków, kamienną maską na oczach, długim nosem, dziurami i zaciekami, dookoła nagie gałęzie"
SIZE = (14.28, 10.46, 13.00)  # metres: x, y, z
PARTS = (
    "czaszka_galezie",
    "czaszka_oko_l",
    "czaszka_oko_p",
    "czaszka_zrenica_l",
    "czaszka_zrenica_p",
)
GAZE = 1.15  # a pupil turns round a point this far behind the front of the eye
VIEW = 6
DOME = np.array((-0.2, 0.0, 7.6))
DOME_HALF = np.array((3.15, 3.0, 2.95))
WALL = np.array(  # height, half x, half y of the curtain of drips below the dome
    [(0, 4.5, 4.1), (0.5, 3.95, 3.6), (1.6, 3.65, 3.35), (4.0, 3.7, 3.35), (6.0, 3.85, 3.45), (7.4, 3.8, 3.4), (8.1, 3.2, 3.0)]
)  # fmt: skip
EYES = (
    (-1.84, 6.76, 0.86, 0.5),
    (1.55, 6.76, 0.98, 0.48),
)  # x, z, half width, half height


def spot(x, y):
    """From the picture to metres."""
    return (x - 830) / 125, (1470 - y) / 125


# nostrils, then the holes where teeth would be, the lowest ones cut the edge of the jaw: x, z, half width, half height
PITS = [(*spot(x, y), a, b) for x, y, a, b in (
    (740, 900, 0.22, 0.42), (866, 900, 0.22, 0.4), (697, 1035, 0.17, 0.26), (737, 1030, 0.17, 0.3), (650, 1100, 0.19, 0.55),
    (812, 1070, 0.25, 0.46), (890, 1040, 0.21, 0.34), (706, 1165, 0.12, 0.3), (757, 1190, 0.27, 0.55), (683, 1235, 0.15, 0.38),
    (832, 1205, 0.23, 0.5), (905, 1200, 0.27, 0.48), (960, 1110, 0.17, 0.42),
)]  # fmt: skip


def wall(a, w, out=0.0):
    """Point on the curtain. a: angle in radians, -pi / 2 looks at the viewer; w: height."""
    a, w = np.broadcast_arrays(np.asarray(a, float), np.asarray(w, float))
    half = [np.interp(w, WALL[:, 0], WALL[:, i]) + out for i in (1, 2)]
    return np.stack([half[0] * np.cos(a), half[1] * np.sin(a), w], -1)


def mask():
    """Brow, eye frames, long nose and the upper jaw, in one piece."""
    clay = r.Clay((-4.5, -5.5, 2.2), (4.5, -1.2, 8.3), 0.045)
    clay.add(r.slab((-0.15, -2.9, 7.5), (7.7, 2.6, 0.42), 0.08))
    for x, w, a, b in EYES:
        clay.add(r.slab((x, -3.5, w), (2 * a + 0.75, 1.6, 2 * b + 0.75), 0.3), 0.2)
    for side in (-1, 1):  # ledge below the eyes, from the temple to the nose
        x0, x1, x2 = side * 3.95 - 0.1, side * 1.9 - 0.15, side * 0.6 - 0.3
        clay.add(r.limb([(x0, -2.6, 6.45, 0.13), (0.55 * x0 + 0.45 * x1, -3.6, 6.12, 0.2), (x1, -4.1, 5.98, 0.24), (x2, -4.3, 6.3, 0.26)]), 0.18)  # fmt: skip
        clay.add(r.slab((side * 3.4 - 0.15, -2.2, 6.95), (1.0, 2.3, 0.9), 0.2), 0.15)
    nose = [(-0.3, -4.1, 7.1, 0.24), (-0.32, -4.45, 6.2, 0.42), (-0.38, -4.55, 5.2, 0.8), (-0.44, -4.4, 4.3, 0.88)]  # fmt: skip
    clay.add(r.limb(nose), 0.3)
    clay.add(r.limb([(-0.28, -4.4, 6.9, 0.1), (-0.32, -5.05, 6.0, 0.13), (-0.36, -5.27, 5.2, 0.16)]), 0.3)  # fmt: skip
    clay.add(r.ball((-0.42, -3.9, 3.7), (1.75, 1.1, 1.05)), 0.35)
    clay.add(r.slab((-0.4, -3.8, 2.95), (3.0, 1.5, 1.7), 0.3), 0.3)
    clay.carve(kamien.rough(2.2, 0.05, 1)).carve(kamien.rough(8, 0.02, 2))
    for x, w, a, b in EYES:
        clay.cut(r.ball((x, -4.1, w), (a, 1.5, b)), 0.08)
    for x, w, a, b in PITS:
        clay.cut(r.ball((x, -4.75, w), (a, 1.1, b)), 0.05)
    rng = np.random.default_rng(3)
    for _ in range(150):  # pores
        x, w = rng.uniform(-3.9, 3.7), rng.uniform(3.2, 7.4)
        clay.cut(r.ball((x, rng.uniform(-5.1, -4.0), w), rng.uniform(0.04, 0.1)), 0.02)
    return clay.shape()


def pebbles(rng, places, low, high, long=1.0):
    """Rough stones at the places. long: height of a stone, relative to its width."""
    out = []
    for i, q in enumerate(places):
        size = rng.uniform(low, high)
        form = f.ball((size, 0.8 * size, size * long * rng.uniform(0.7, 1.1)), steps=8, sides=9)  # fmt: skip
        form.verts *= 1 + 0.12 * np.sin(form.verts @ rng.normal(0, 5, (3, 1)) + i)
        out.append(m.moved(f.turned(form, rng.uniform(-25, 25), 1), q))
    return f.gather(out)


def branches(rng):
    """Bare branches round the head: a wide fan on both sides and thin stems behind the dome."""
    left, right = [], []
    for i in range(66):
        a = rng.uniform(-0.18, 1.0) * np.pi / 2  # 0 is the side, pi / 2 is the top
        side = rng.choice((-1, 1))
        w = 6.4 + 2.6 * np.sin(a) if a > 0 else 6.4 + 13 * a
        high = max(np.sin(a), 0)  # the highest ones grow behind the dome
        root = (
            side * 3.5 * np.cos(a) - 0.1,
            rng.uniform(-0.6, 1.8) * (1 - high) + 2.75 * high,
            w,
        )
        way = np.array((side * np.cos(a), rng.normal(-0.05, 0.3), np.sin(a) + 0.15))
        long = rng.uniform(0.8, 1.45) * (1.0 if a > -0.1 else 0.7)
        form, _ = las.crown(root, way, long, rng.uniform(0.04, 0.085), 4, 3, 0.42, 0.12, i, 0.14)  # fmt: skip
        (left if side < 0 else right).append(form)
    for i, (x, y, long) in enumerate(((740, 380, 0.42), (770, 370, 0.6), (800, 385, 0.4), (715, 385, 0.32), (862, 392, 0.34), (555, 375, 0.3),
                                      (600, 385, 0.25), (945, 415, 0.3), (985, 420, 0.25), (1060, 400, 0.34), (1010, 410, 0.3), (1120, 420, 0.4))):  # fmt: skip
        x, w = spot(x, y)
        q = np.array((x, 0, w)) - DOME
        q[1] = -DOME_HALF[1] * np.sqrt(max(1 - np.sum((q / DOME_HALF) ** 2), 0)) + 0.05
        form, _ = las.crown(q + DOME, (rng.normal(0, 0.2), -0.25, 1), long, 0.09, 4, 2, 0.35, 0.2, 80 + i, 0.15)  # fmt: skip
        (left if x < 0 else right).append(form)
    n = 520  # short thorns on the sides of the curtain
    a = rng.choice((-1, 1), n)
    turn = np.where(a < 0, np.pi, 0) + rng.normal(0, 0.45, n)
    roots = wall(turn, rng.uniform(1.6, 7.5, n))
    ways = f.unit(roots * (1, 1, 0) + (0, 0, 1.2)) + rng.normal(0, 0.25, (n, 3))
    for keep, out in ((a < 0, left), (a > 0, right)):
        c = int(keep.sum())
        out.append(czesci.hairs(roots[keep], ways[keep], rng.uniform(0.5, 1.8, c), np.full(c, 0.045), (0, 0, 0.1), 0.06, 6, 4, 9))  # fmt: skip
    return left, right


def figure():
    root = k.empty("czaszka")
    rng = np.random.default_rng(37)
    pale = kamien.pumice("czaszka_kopula", ["#4C5458", "#8C9898", "#C8D0CC"], pores=2.6, amount=0.22, bump=0.03)  # fmt: skip
    stone = kamien.pumice("czaszka_maska", ["#2E2620", "#7C6C5C", "#C0B4A4"], pores=5.0, amount=0.3, bump=0.05)  # fmt: skip
    grey = k.paint("czaszka_kamyki", ["#1C1814", "#4E443A", "#86786A"], scale=1.6, wrinkles=0.9, rough=0.95)  # fmt: skip
    rust = k.paint("czaszka_ruda", ["#24120C", "#683822", "#A87C58"], scale=1.4, wrinkles=0.9, rough=0.95)  # fmt: skip
    black = k.paint("czaszka_mrok", ["#0A0807", "#1C1511", "#382A20"], scale=0.8, wrinkles=1.0, rough=0.95)  # fmt: skip
    wax = k.paint("czaszka_zacieki", ["#3A2A1E", "#80664C", "#BCA88C"], scale=1.0, wrinkles=0.9, rough=0.8)  # fmt: skip
    twig = k.paint("czaszka_galazki", ["#140E0A", "#38281C", "#5C4630"], scale=2, rough=0.95)  # fmt: skip
    glow = k.paint("czaszka_zar", ["#24100C", "#7C2A14", "#B86A48"], scale=1.8, wrinkles=1.0, rough=0.6)  # fmt: skip
    dusk = k.paint("czaszka_popiol", ["#0E0C0C", "#2C2A28", "#5A5650"], scale=1.8, wrinkles=1.0, rough=0.6)  # fmt: skip

    folds = lambda w, a: (
        0.03 * np.abs(np.sin(17 * a + 1.1 * np.sin(0.9 * w + 3 * a)))
        + 0.01 * np.sin(41 * a + 2 * np.sin(1.3 * w))
    )
    rows = [(w, a, b, 2) for w, a, b in WALL]
    k.add("czaszka_zaslona", m.loft(rows, 260, 90, folds), black, root)
    lumps = kamien.rough(1.1, 0.03, 5)
    dome = f.ball(tuple(DOME_HALF), steps=90, sides=120)
    dome.verts *= (1 + lumps(dome.verts))[:, None]
    k.add("czaszka_dach", kamien.cold(m.moved(dome, tuple(DOME))), pale, root)
    k.add("czaszka_twarz", mask(), stone, root)
    k.add("czaszka_jamy", f.gather([f.ball((0.95 * a, 0.25, 0.95 * b), (x, -4.0, w)) for x, w, a, b in PITS]), black, root)  # fmt: skip

    # belt of pebbles between the mask and the dome
    a = rng.uniform(-np.pi, np.pi, 820)
    lift = rng.random(820) ** 1.2
    half = 1.04 + 0.1 * (1 - lift)
    places = np.stack([half * 3.2 * np.cos(a) - 0.2, half * 3.05 * np.sin(a), 7.65 + 1.0 * lift], -1)  # fmt: skip
    k.add("czaszka_pas", pebbles(rng, places, 0.09, 0.19), grey, root)
    # strings of stones on the left cheek
    places = []
    for a in np.linspace(-2.95, -2.05, 11):
        w = rng.uniform(5.6, 6.2)
        while w > rng.uniform(1.8, 3.0):
            places.append(wall(a + rng.normal(0, 0.02), w, 0.2))
            w -= rng.uniform(0.24, 0.42)
    k.add("czaszka_sznury", pebbles(rng, places, 0.13, 0.23, 1.25), rust, root)

    # drips: thin ones on the whole curtain, thick ones from the jaw and from the ledges
    thin, warm = [], []
    for i in range(230):
        a = rng.uniform(-np.pi, np.pi) if i < 90 else rng.uniform(-3.0, -0.15)
        top, end = rng.uniform(2.2, 6.3), max(0.0, rng.uniform(-3.0, 2.2))
        w = np.linspace(top, end, 9)
        path = wall(a + 0.02 * np.sin(1.7 * w + i), w, 0.12)
        thick = rng.uniform(0.03, 0.1) * (0.6 + 0.5 * np.sin(np.linspace(0.2, 2.8, 9)))
        form = f.tube(np.column_stack([path, thick]), 34, 7, relief=f.folds(2.5, 0.3, i))  # fmt: skip
        (warm if a < -1.9 else thin).append(form)
    k.add("czaszka_struzki", f.gather(thin), black, root)
    k.add("czaszka_struzki_rude", f.gather(warm), rust, root)
    thick = []
    for i, (x, y, low, d, q) in enumerate(((640, 1130, 1500, -4.1, 0.1), (664, 1190, 1500, -4.25, 0.08), (725, 1190, 1500, -4.45, 0.08), (700, 1215, 1500, -4.5, 0.05),
                                           (794, 1130, 1500, -4.65, 0.11), (868, 1130, 1430, -4.6, 0.1), (938, 1170, 1440, -4.35, 0.06), (858, 1230, 1390, -4.5, 0.05),
                                           (985, 1100, 1500, -4.15, 0.11), (600, 745, 990, -3.9, 0.06), (555, 745, 870, -3.8, 0.09), (505, 745, 830, -3.65, 0.06), (468, 740, 800, -3.5, 0.06),
                                           (1055, 745, 1330, -4.0, 0.1), (1085, 750, 1500, -3.95, 0.09), (1010, 740, 860, -4.05, 0.05), (1120, 745, 900, -3.9, 0.05), (1180, 735, 830, -3.7, 0.06))):  # fmt: skip
        (a, top), (b, end) = spot(x, y - 25), spot(x + rng.uniform(-8, 8), low)
        end = max(end, 0.0)
        t = np.linspace(0, 1, 8)
        path = np.stack([a + (b - a) * t + 0.025 * np.sin(9 * t + i), d + 0.12 * t**2, top + (end - top) * t, q * (1.5 * np.exp(-7 * t) + 0.75 - 0.2 * t)], -1)  # fmt: skip
        thick.append(f.tube(path, 50, 10, relief=f.folds(2.2, 0.25, i)))
    k.add("czaszka_wosk", f.gather(thick), wax, root)

    iris = k.paint("czaszka_teczowka", ["#8A7444", "#CDB47C", "#EEDDAE"], scale=3, wrinkles=0.5, rough=0.5)  # fmt: skip
    pupil = k.paint("czaszka_zrenica", ["#050404", "#0A0807", "#100C0A"], rough=0.3)
    for (x, w, a, b), name, look in zip(EYES, "lp", (glow, dusk), strict=True):
        eye = k.empty(f"czaszka_oko_{name}", root, (x, -3.2, w - 0.13))
        form = f.ball((0.84 * a, 0.45, 0.68 * b), steps=40, sides=50)
        form.verts *= (1 + kamien.rough(4, 0.05, 7)(form.verts))[:, None]
        k.add(f"czaszka_galka_{name}", form, look, eye)
        gaze = k.empty(f"czaszka_zrenica_{name}", eye, (0, GAZE - 0.45, 0))
        k.add(f"czaszka_teczowka_{name}", f.ball((0.27, 0.09, 0.27), (0, -GAZE, 0)), iris, gaze)  # fmt: skip
        k.add(f"czaszka_zrenica_{name}_dol", f.ball((0.16, 0.05, 0.16), (0, -GAZE - 0.06, 0)), pupil, gaze)  # fmt: skip

    crown = k.empty("czaszka_galezie", root)
    left, right = branches(rng)
    umber = k.paint("czaszka_umbra", ["#160E0A", "#40241A", "#6E4028"], scale=2, rough=0.95)  # fmt: skip
    k.add("czaszka_konary_l", f.gather(left), umber, crown)
    k.add("czaszka_konary_p", f.gather(right), twig, crown)

    # roots at the foot and hewn blocks round it
    feet = []
    for i, a in enumerate(rng.uniform(-3.2, 0.2, 34)):
        w = np.array((1.4, 0.55, 0.12, -0.05))
        path = wall(a + np.array((0, 0.02, 0.05, 0.08)), w, 0) * (1, 1, 1)
        path[2:, :2] *= np.array((1.04, rng.uniform(1.12, 1.24)))[:, None]
        feet.append(f.tube(np.column_stack([path, (0.13, 0.17, 0.15, 0.04)]), 20, 8, relief=f.folds(2, 0.3, i)))  # fmt: skip
    k.add("czaszka_korzenie", f.gather(feet), wax, root)
    blocks = []
    for i, (x, y, size) in enumerate(((-5.4, -2.6, 0.75), (-4.3, -4.6, 0.8), (-2.7, -5.1, 0.6), (3.1, -4.8, 0.6), (3.7, -3.2, 0.45), (5.0, -2.4, 0.65), (4.5, -1.0, 0.4), (-5.0, -1.0, 0.35))):  # fmt: skip
        form = m.block(2 * size, 1.3 * size, 0.85 * size, (0, 0, 0), 0.92, 0.12, 0.12, count=60)  # fmt: skip
        form.verts *= (1 + kamien.rough(2, 0.05, 20 + i)(form.verts))[:, None]
        form = f.turned(form, rng.uniform(-35, 35), 2)
        blocks.append(m.moved(form, (x, y, -0.02 - form.verts[:, 2].min())))
    k.add("czaszka_bloki", kamien.cold(f.gather(blocks)), stone, root)
    return root
