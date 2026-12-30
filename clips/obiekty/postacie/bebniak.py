# ABOUTME: Drum with a wet skin that walks on hairy root legs like a spider; long threads hang down to it from above.
# ABOUTME: Eight large legs turn in their hips and bend in their knees, the threads swing, the skin of the drum can beat.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import mechanika as m
import przegub

PATTERN = "itoito 66fe0dac84dfe754_1.jpg: bęben z lśniącą, mokrą taflą i ciemną kałużą, bordowy żebrowany bok, włochate korzenne nogi jak u pająka, długie nici z góry"
SIZE = (14.72, 11.54, 12.98)  # metres: x, y, z
PARTS = (
    *(f"bebniak_{part}_{i}" for part in ("noga", "biodro", "kolano") for i in range(8)),
    "bebniak_tafla",
    "bebniak_nici",
)
VIEW = 24
R, LOW, TOP = 2.75, 4.0, 5.75  # radius, lower and upper edge of the drum
# large legs: angle (-90 looks at the viewer), reach, height of the knee, height of the foot, radius
LEGS_AT = ((172, 3.4, 0.9, 1.6, 0.2), (204, 2.9, 0.4, 0.0, 0.24), (252, 2.6, -0.5, 0.0, 0.28), (-62, 3.0, 0.1, 0.3, 0.19),
        (-28, 3.1, 0.5, 0.0, 0.25), (-8, 3.4, 0.7, 0.4, 0.2), (42, 2.7, 1.1, 2.0, 0.17), (128, 2.7, 1.1, 1.8, 0.17))  # fmt: skip
SPREAD = (1.5, 1.2, 1.3, 1.1, 1.45, 1.25, 1.1, 1.5)  # longer reach of each large leg
# thin legs: angle, reach, rise of the tip, radius
THIN = ((160, 1.5, 0.5, 0.12), (188, 1.5, -0.4, 0.12), (222, 1.9, -1.4, 0.13), (238, 1.4, -1.8, 0.08), (-78, 1.3, -2.0, 0.1),
        (-48, 2.2, -2.2, 0.12), (8, 1.2, 0.3, 0.12), (22, 1.1, 0.7, 0.11), (66, 1.6, 1.3, 0.1), (92, 1.0, 1.0, 0.09), (108, 1.2, 1.2, 0.1))  # fmt: skip


def bones(i):
    """Knee and tip of the large leg i, from its hip: (out, up)."""
    _, reach, knee, foot, _ = LEGS_AT[i]
    reach *= SPREAD[i]
    return (0.61 * reach, knee - 0.25), (reach, foot - LOW - 0.5)


def leg_of(i):
    """The leg i for przegub.step(); along points away from the drum. Turn bebniak_biodro, not bebniak_noga."""
    knee, tip = bones(i)
    shin = (tip[0] - knee[0], tip[1] - knee[1])
    return przegub.Leg((f"bebniak_biodro_{i}", f"bebniak_kolano_{i}", None), knee, shin, 1, 1)  # fmt: skip


LEGS = [leg_of(i) for i in range(8)]


def root_limb(rng, points, seed, hair, floor):
    """Knotty root along (x, y, z, radius) with a fur of short fibres and drops below it, down to the floor."""
    path = f.curve(np.array(points, float), 60)
    path[:, :3] += np.cumsum(rng.normal(0, 0.012, (60, 3)), 0) * (np.arange(60) > 3)[:, None]  # fmt: skip
    path[:, 3] *= 1 + 0.2 * np.sin(1.1 * np.arange(60) + seed)
    out = [f.tube(path, 90, 10, relief=f.folds(2.2, 0.22, seed))]
    i = rng.integers(0, 60, hair)
    way = rng.normal(0, 1, (hair, 3)) - (0, 0, 0.5)
    long = rng.uniform(0.15, 0.6, hair) * (0.5 + 2.4 * path[i, 3])
    out.append(czesci.hairs(path[i, :3], way, long, np.full(hair, 0.022), (0, 0, -0.35), 0.05, 5, 4, seed))  # fmt: skip
    i = rng.integers(5, 58, 14)
    out.append(m.drips(path[i, :3], 0.2, 1.0, 0.022, seed, 0.02))
    limb = f.gather(out)
    limb.verts[:, 2] = np.maximum(limb.verts[:, 2], floor)
    return limb


def figure():
    root = k.empty("bebniak")
    rng = np.random.default_rng(32)
    wine = k.paint("bebniak_bordo", ["#12060A", "#380F16", "#6A2A2A"], scale=1.1, wrinkles=1.0, rough=0.7)  # fmt: skip
    fur = k.paint("bebniak_korzen", ["#14080A", "#3A1416", "#744440"], scale=1.6, wrinkles=1.0, rough=0.9)  # fmt: skip
    ash = k.paint("bebniak_popiol", ["#2C3034", "#5C666C", "#98A4A8"], scale=1.8, wrinkles=0.8, rough=0.9)  # fmt: skip
    brass = m.rust("bebniak_obrecz", ("#2A1C16", "#8A6C50", "#B8A084"), "#4A1C18", 0.4)
    skin = k.paint("bebniak_skora", ["#1E2A2C", "#3E5254", "#66807E"], scale=0.35, wrinkles=0.15, rough=0.16, coat=0.8, patches=("#2C3032", 0.2))  # fmt: skip
    gleam = k.paint("bebniak_blask", ["#8CBCB8", "#C0E0DC", "#ECFAF6"], scale=0.5, rough=0.12, coat=0.8)  # fmt: skip
    pool = k.paint("bebniak_kaluza", ["#1A0206", "#3A060E", "#5A0C16"], scale=0.6, rough=0.3, coat=0.3)  # fmt: skip

    # drum: ribbed wall, frames like stitches below the hoop, ragged lower edge
    ribs = lambda s, t: 0.03 * np.abs(np.sin(38 * t + 0.6 * np.sin(5 * s))) + 0.02 * np.sin(9 * t + 3 * s)  # fmt: skip
    side = [(LOW - 0.1, 0.02), (LOW, 0.75 * R), (LOW + 0.15, 0.93 * R), (LOW + 0.6, 0.97 * R), (TOP - 0.3, 0.98 * R), (TOP - 0.05, R), (TOP, 0.97 * R), (TOP - 0.02, 0.02)]  # fmt: skip
    k.add("bebniak_bok", f.upright(f.lathe(side, 90, 230, relief=ribs)), wine, root)
    hoops = []
    for r, w, q in ((R + 0.03, TOP + 0.02, 0.07), (R + 0.06, TOP - 0.16, 0.045), (R + 0.09, TOP - 0.42, 0.045)):  # fmt: skip
        a = np.linspace(0, f.TAU, 73)
        lift = 0.02 * np.sin(5 * a) + 0.015 * np.sin(11 * a)
        path = np.stack([r * np.cos(a), r * np.sin(a), w + lift, 0 * a + q], -1)
        hoops.append(f.tube(path, 150, 9, closed=True, relief=f.folds(3, 0.12, 3)))
    a = 0.0
    while a < f.TAU - 0.08:  # crooked frames, each one of another length
        b, low = a + rng.uniform(0.1, 0.2), rng.uniform(0.55, 1.3)
        q = R + 0.1
        path = [(q * np.cos(c), q * np.sin(c), w, 0.042) for c, w in ((a, TOP - low), (a, TOP - 0.5), (b, TOP - 0.48), (b, TOP - low * rng.uniform(0.6, 1)))]  # fmt: skip
        hoops.append(f.tube(path, 22, 6))
        a = b + rng.uniform(0.02, 0.07)
    k.add("bebniak_szwy", f.gather(hoops), brass, root)
    n = 900
    a, q = rng.uniform(0, f.TAU, n), rng.uniform(0.72, 0.98, n)
    roots = np.stack([R * q * np.cos(a), R * q * np.sin(a), LOW + 0.05 + 0.5 * (q > 0.93)], -1)  # fmt: skip
    way = np.stack([0.25 * np.cos(a), 0.25 * np.sin(a), np.full(n, -1.0)], -1)
    k.add("bebniak_fredzle", czesci.hairs(roots, way, 0.2 + 0.8 * rng.random(n) ** 2, np.full(n, 0.035), (0, 0, -0.1), 0.05, 5, 4, 4), wine, root)  # fmt: skip

    # wet skin: a shallow dome with a gleam, a dark pool and scraps
    top = k.empty("bebniak_tafla", root, (0, 0, TOP))
    skin_at = lambda x, y: 0.03 + 0.1 * (1 - (x * x + y * y) / R**2)
    dome = [(0.03, 0.02), (0.03, 0.97 * R), (0.055, 0.8 * R), (0.105, 0.5 * R), (0.13, 0.02)]  # fmt: skip
    k.add("bebniak_skora", f.upright(f.lathe(dome, 60, 120)), skin, top)

    def patch(line, lift):
        """Flat form on the skin with a wavy outline. line: (x, y) round it."""
        p = f.curve(np.array([*line, line[0]], float), 60)
        middle = p[:-1].mean(0)
        rows = [middle + t * (p[:-1] - middle) for t in np.linspace(0.02, 1, 6)]
        v = np.vstack(rows)
        z = skin_at(v[:, 0], v[:, 1]) + lift * np.repeat([1, 1, 1, 1, 0.8, -0.5], 59)
        faces = [[i * 59 + j, i * 59 + (j + 1) % 59, (i + 1) * 59 + (j + 1) % 59, (i + 1) * 59 + j] for i in range(5) for j in range(59)]  # fmt: skip
        return f.Shape(np.column_stack([v, z]), faces, np.zeros(len(v)), np.zeros(len(v)))  # fmt: skip

    haze = k.paint("bebniak_polcien", ["#4E6C6C", "#6E9290", "#94B4B0"], scale=0.5, rough=0.16, coat=0.8)  # fmt: skip
    k.add("bebniak_smuga", patch(((-2.0, 0.2), (-1.2, 0.8), (-0.3, 1.15), (0.5, 1.6), (0.75, 0.9), (0.3, 0.2), (-0.5, -0.25), (-1.4, -0.2)), 0.008), haze, top)  # fmt: skip
    k.add("bebniak_poblask", patch(((-1.7, 0.12), (-1.1, 0.4), (-0.75, 0.52), (-0.4, 0.8), (-0.1, 0.85), (0.3, 1.3), (0.45, 0.85), (0.3, 0.6), (0.2, 0.25), (-0.3, 0.12), (-0.55, -0.02), (-1.2, 0.0)), 0.018), gleam, top)  # fmt: skip
    k.add("bebniak_kaluza", patch(((0.2, 0.42), (0.75, 0.9), (1.5, 1.05), (2.2, 0.75), (2.45, 0.2), (1.9, 0.1), (1.35, 0.0), (1.05, -0.35), (0.85, 0.05)), 0.02), pool, top)  # fmt: skip
    scraps = []
    for i in range(46):
        a, q = rng.uniform(2.0, 5.4), R * rng.uniform(0.45, 0.93)
        x, y = q * np.cos(a), q * np.sin(a)
        size = rng.uniform(0.05, 0.2)
        form = f.ball((size, size * rng.uniform(0.3, 0.8), 0.025), steps=8, sides=12)
        form = f.turned(form, rng.uniform(0, 180), 2)
        scraps.append(m.moved(form, (x, y, skin_at(x, y) + 0.01)))
    k.add("bebniak_strzepy", f.gather(scraps), brass, top)

    for i, (a, reach, knee, foot, r) in enumerate(LEGS_AT):
        reach, r = SPREAD[i] * reach, 0.72 * r
        turn = a
        a = np.radians(a)
        out = np.array((np.cos(a), np.sin(a)))
        hip = np.array((*(0.94 * R * out), LOW + 0.55))
        # the local x of the hip and of the knee points away from the drum, so a turn round y lifts the leg
        side = k.empty(f"bebniak_biodro_{i}", root, tuple(hip), (0, 0, turn))
        leg = k.empty(f"bebniak_noga_{i}", side, (0, 0, 0), (0, 0, -turn))
        (x, z), _ = bones(i)
        bend = k.empty(f"bebniak_kolano_{i}", leg, (*(x * out), z), (0, 0, turn))
        far = lambda q, out=out: tuple(q * out)
        drop = foot - hip[2]
        path = [(0, 0, 0, 1.35 * r), (*far(0.3 * reach), 0.6 * knee, 1.1 * r), (*far(0.58 * reach), knee - 0.1, 1.0 * r), (*far(0.64 * reach), knee - 0.45, 0.85 * r),
                (*far(0.78 * reach), 0.42 * drop + 0.4 * knee, 0.55 * r), (*far(0.86 * reach), 0.62 * drop + 0.1 * knee, 0.42 * r), (*far(0.9 * reach), 0.75 * drop, 0.32 * r), (*far(reach), drop + 0.05, 0.22 * r)]  # fmt: skip
        limb = k.add(f"bebniak_korzen_{i}", root_limb(rng, path, i, 900, 0.02 - hip[2]), fur, leg)  # fmt: skip
        toes = [f.tube([(*far(0.9 * reach), 0.75 * drop, 0.26 * r), (*(far(0.93 * reach) + 0.1 * rng.normal(0, 1, 2)), 0.88 * drop, 0.2 * r), (*(far(reach) + 0.3 * rng.normal(0, 1, 2)), drop + 0.02, 0.06 * r)], 14, 6) for _ in range(3)]  # fmt: skip
        toes = k.add(f"bebniak_palce_{i}", f.gather(toes), ash, leg)
        for form in (limb, toes):
            away = k.places(form)[:, :2] @ out
            przegub.hook(
                form, bend, przegub.between(away, x - 0.12 * reach, x + 0.12 * reach)
            )
    thin = []
    for i, (a, reach, rise, r) in enumerate(THIN):
        a = np.radians(a)
        out = np.array((np.cos(a), np.sin(a)))
        z = LOW + 0.4
        path = [(*(0.92 * R * out), z, 1.2 * r), (*((R + 0.4 * reach) * out), z + 0.35 + 0.15 * rise, r), (*((R + 0.75 * reach) * out), z + 0.6 * rise, 0.7 * r), (*((R + reach) * out), z + rise, 0.2 * r)]  # fmt: skip
        thin.append(root_limb(rng, path, 20 + i, 420, 0.02))
    k.add("bebniak_korzonki", f.gather(thin[::2]), fur, root)
    k.add("bebniak_korzonki_szare", f.gather(thin[1::2]), ash, root)

    # threads from above; two of them are dark red and end on the drum
    net = k.empty("bebniak_nici", root, (0, 0, TOP))
    pale, dark = [], []
    for i, (x, y, w, r) in enumerate(((1.35, 0.45, 0.1, 0.035), (2.7, 0.4, 0.0, 0.03), (-1.2, 2.5, 0.0, 0.035), (-2.5, 1.1, 0.0, 0.025), (-1.65, 2.2, 0.0, 0.018),
                                      (0.75, 2.65, 0.0, 0.025), (1.15, 2.5, 0.0, 0.018), (-0.1, 2.75, 0.0, 0.014))):  # fmt: skip
        t = np.linspace(w, 7.2, 16)
        path = np.stack([x + 0.03 * np.sin(2.1 * t + i), y + 0.03 * np.cos(1.7 * t + i), t, r * (1 + 0.35 * np.sin(5 * t + i))], -1)  # fmt: skip
        (dark if i < 2 else pale).append(f.tube(path, 110, 7, relief=f.folds(7, 0.3, i)))  # fmt: skip
    k.add("bebniak_nici_ciemne", f.gather(dark), fur, net)
    k.add("bebniak_nici_jasne", f.gather(pale), ash, net)
    return root
