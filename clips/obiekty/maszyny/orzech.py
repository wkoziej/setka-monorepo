# ABOUTME: Giant nut on four small wheels: bare cracked wood on one side, scales of bark on the other, a dark hatch with branches.
# ABOUTME: The nut rocks on its frame, the wheels turn round y, the branch and the steel handle can move.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import forma as f
import kit as k
import mechanika as m
import zielnik as z

PATTERN = "itoito 32b7e943b302684c_3.jpg: kula-orzech z gładkim spękanym drewnem i łuskami kory, ciemny otwór z gałęziami, srebrny uchwyt, cztery małe koła z plastrów"
SIZE = (8.36, 6.27, 10.28)  # metres: x, y, z
PARTS = (
    "orzech_kula",
    "orzech_galaz",
    "orzech_uchwyt",
    *(f"orzech_kolo_{i}" for i in range(4)),
)
VIEW = 12
MIDDLE = 3.8  # height of the middle of the nut
HALF = np.array((3.15, 3.0, 2.95))
WHEEL, WIDE = 0.78, 0.75
WOOD = f.unit(np.array((-0.42, -0.9, 0.02)))  # middle of the bare side
HATCH = f.unit(np.array((0.62, -0.42, 0.72)))
OPEN = 0.36  # half angle of the hatch, in radians


def angle(n, way):
    return np.arccos(np.clip(np.asarray(n) @ way, -1, 1))


def bare(n):
    """More than 0 where the wood has no bark. n: unit vectors."""
    a = np.arctan2(n[..., 2], n[..., 0])
    return 0.98 + 0.07 * np.sin(5 * a) + 0.04 * np.sin(13 * a + 1) - angle(n, WOOD)


def radius(n):
    """Height of the skin, relative: long cracks in the wood, lumps in the bark, a well in the hatch."""
    q = 34 * (n[..., 0] - 0.42 * n[..., 2])
    along = n[..., 2] + 0.42 * n[..., 0]
    wave = q + 1.3 * np.sin(5 * along + 0.35 * q) + 0.5 * np.sin(17 * along + q)
    crack = np.clip(1 - 4.5 * np.abs(np.sin(wave / 2)), 0, 1)
    crack *= np.clip(0.4 + np.sin(6 * along + 2.1 * np.floor(wave / f.TAU)), 0, 1)
    fine = 0.004 * np.sin(4.3 * wave)
    lumps = (
        0.014
        * np.sin(23 * n[..., 0] + 5 * n[..., 1])
        * np.sin(21 * n[..., 2] + 3 * n[..., 1])
    )
    on = np.clip(bare(n) / 0.05, 0, 1)
    well = np.clip((OPEN - angle(n, HATCH)) / 0.05, 0, 1)
    return 1 + on * (fine - 0.028 * crack) + (1 - on) * (lumps + 0.012) - 0.45 * well


def on_skin(n, out=0.0):
    n = f.unit(np.asarray(n, float))
    return HALF * n * radius(n) + out * f.unit(n / HALF)


def shell():
    """The skin in three forms: wood, bark and the dark well of the hatch."""
    form = f.ball((1, 1, 1), steps=240, sides=340)
    n = form.verts / np.linalg.norm(form.verts, axis=1, keepdims=True)
    verts = HALF * n * radius(n)[:, None]
    middle = np.array([n[list(q)].mean(0) for q in form.faces])
    middle /= np.linalg.norm(middle, axis=1, keepdims=True)
    kind = np.where(angle(middle, HATCH) < OPEN, 2, np.where(bare(middle) > 0, 0, 1))
    out = []
    for i in range(3):
        faces = [q for q, w in zip(form.faces, kind, strict=True) if w == i]
        used = np.unique(np.concatenate(faces))
        place = np.zeros(len(verts), int)
        place[used] = np.arange(len(used))
        faces = [[int(place[p]) for p in q] for q in faces]
        out.append(f.Shape(verts[used], faces, form.s[used], form.c[used]))
    return out


def scales(rng):
    """Bark scales and small cups on the skin, away from the wood and from the hatch."""
    flat, cups = ([], [], []), []
    while sum(map(len, flat)) < 1500:
        n = f.unit(rng.normal(0, 1, 3))
        edge = bare(n)
        if edge > rng.uniform(-0.05, 0.12) or angle(n, HATCH) < OPEN + 0.05:
            continue
        if n[2] < -0.8:
            continue
        normal = f.unit(n / HALF)
        r = 0.07 + 0.16 * rng.random() ** 2
        way = np.cross(normal, f.unit(rng.normal(0, 1, 3)))
        lean = f.unit(normal + rng.normal(0, 0.22, 3))
        form = f.ball((r, r * rng.uniform(0.6, 1), 0.035), steps=6, sides=9)
        kind = rng.choice(3, p=(0.62, 0.32, 0.06))
        flat[kind].append(z.aim(form, on_skin(n, 0.03), way, lean))
        if rng.random() < 0.045:
            ring = f.tube(f.ring(r, 0.85 * r, 0.03, 0, 360, 16), 20, 7)
            ring = f.turned(ring, 90, 0)
            cups.append(z.aim(ring, on_skin(n, 0.08), way, normal))
    return flat, cups


def cracks(rng):
    """Dark splits that follow the grain of the bare wood."""
    out = []
    while len(out) < 330:
        across, low = rng.uniform(-1, 0.75), rng.uniform(-0.9, 0.8)
        t = np.linspace(low, low + rng.uniform(0.08, 0.42), 8)
        x = across + 0.42 * t + 0.012 * np.sin(14 * t + 30 * across)
        deep = 1 - x**2 - t**2
        if deep.min() < 0.02:
            continue
        n = np.stack([x, -np.sqrt(deep), t], -1)
        if bare(n).min() < 0.03 or angle(n, HATCH).min() < OPEN + 0.08:
            continue
        r = rng.uniform(0.006, 0.018) * np.sin(np.linspace(0.12, np.pi - 0.12, 8))
        out.append(
            f.tube([(*on_skin(q, -0.004), w) for q, w in zip(n, r, strict=True)], 22, 6)
        )
    return f.gather(out)


def slice_face(out, rng):
    """Orange slices between pale ribs on one side of a wheel. out: 1 or -1, the side."""
    gills, ribs = [], []
    y = out * WIDE / 2
    for i in range(12):
        a = f.TAU * (i + 0.5) / 12 + rng.normal(0, 0.08)

        way = np.array((np.cos(a), 0, np.sin(a)))
        gill = f.ball(
            (0.27 * rng.uniform(0.8, 1.05), 0.15 * rng.uniform(0.7, 1.15), 0.07),
            steps=8,
            sides=12,
        )
        gills.append(z.aim(gill, 0.43 * way + (0, y, 0), way, (0, out, 0)))
        a, far = f.TAU * i / 12 + rng.normal(0, 0.1), rng.uniform(0.8, 1.05)

        rib = [(q * np.cos(a + b), y + out * w, q * np.sin(a + b), r) for q, b, w, r in (
            (0.17, 0, 0.07, 0.03), (0.45, 0.05, 0.1, 0.022), (0.74 * far, -0.03, 0.03, 0.014))]  # fmt: skip
        ribs.append(f.tube(rib, 9, 7))
    return gills, ribs


def figure():
    root = k.empty("orzech")
    rng = np.random.default_rng(28)
    wood = k.paint(
        "orzech_drewno", ["#3A2412", "#74502A", "#9A7444"], scale=0.8, wrinkles=0.8, rough=0.85,
    )  # fmt: skip
    bark = k.paint(
        "orzech_kora", ["#14120C", "#2C281C", "#4A4630"], scale=1.5, rough=0.95
    )
    moss = k.paint(
        "orzech_luski", ["#2C2C1C", "#55563A", "#7C7C58"], scale=2.5, rough=0.9
    )
    red = k.paint(
        "orzech_rude", ["#3C2014", "#74452C", "#9A6A48"], scale=2.5, rough=0.8
    )
    pale = k.paint("orzech_jasne", ["#847C68", "#B0A890", "#D0C8B0"], rough=0.7)
    pit = k.paint("orzech_otwor", ["#04060A", "#0A0E12", "#12181C"], rough=0.9)
    twig = k.paint(
        "orzech_galazki", ["#2A1A12", "#543624", "#7A5438"], scale=3, rough=0.9
    )
    split = k.paint("orzech_szczeliny", ["#1E1208", "#2C1A0C", "#3A2412"], rough=0.95)
    rib = k.paint("orzech_zebro", ["#5C4E38", "#8C7C5C", "#AC9C78"], rough=0.85)
    steel = k.paint(
        "orzech_stal", ["#5C6C74", "#94A4AA", "#D0DCDC"], rough=0.3, metal=0.4
    )
    slices = k.paint(
        "orzech_plaster", ["#3E1A10", "#74351F", "#9A5534"], scale=3, rough=0.8
    )

    nut = k.empty("orzech_kula", root, (0, 0, MIDDLE))
    for name, form, look in zip(
        ("drewno", "kora", "otwor"), shell(), (wood, bark, pit), strict=True
    ):
        k.add(f"orzech_powierzchnia_{name}", form, look, nut)
    k.add("orzech_pekniecia", cracks(rng), split, nut)
    flat, cups = scales(rng)
    for name, forms, look in zip(
        ("mech", "rude", "jasne"), flat, (moss, red, pale), strict=True
    ):
        k.add(f"orzech_luski_{name}", f.gather(forms), look, nut)
    k.add("orzech_kubki", f.gather(cups), red, nut)
    n = f.unit(rng.normal(0, 1, (9000, 3)))
    n = n[(bare(n) < 0) & (angle(n, HATCH) > OPEN + 0.04)][:4200]
    ways = f.unit(n + rng.normal(0, 0.5, n.shape) + (0, 0, -0.3))
    fur = czesci.hairs(HALF * n * radius(n)[:, None], ways, rng.uniform(0.08, 0.3, len(n)), np.full(len(n), 0.022), (0, 0, -0.03), 0.02, 4, 4, 5)  # fmt: skip
    k.add("orzech_strzepy", fur, bark, nut)

    # rim of the hatch, small window low on the right
    side = f.unit(np.cross(HATCH, (0, 0, 1)))
    up = np.cross(side, HATCH)

    def rim(a, out=0.02, wide=OPEN):
        way = np.cos(wide) * HATCH + np.sin(wide) * (np.cos(a) * side + np.sin(a) * up)
        return on_skin(way * 1.0, out)

    ring = [(*rim(a, 0.0, OPEN + 0.03), 0.1 + 0.03 * np.sin(5 * a)) for a in np.linspace(0, f.TAU, 48)]  # fmt: skip
    k.add("orzech_brzeg", f.tube(ring, 90, 10, closed=True), twig, nut)
    low = f.unit(np.array((0.5, -0.78, -0.5)))
    window = [on_skin(low + np.array((x, 0, w)), 0.1) for x, w in ((-0.11, -0.13), (-0.11, 0.08), (-0.06, 0.14), (0.06, 0.14), (0.11, 0.08), (0.11, -0.13), (-0.11, -0.13))]  # fmt: skip
    bars = [f.tube([(*q, 0.05) for q in window], 40, 8)]
    bars += [f.tube([(*window[a], 0.035), (*window[b], 0.035)], 6, 6) for a, b in ((2, 0), (3, 5))]  # fmt: skip
    middle = np.mean(window[:-1], axis=0)
    k.add(
        "orzech_wneka",
        z.aim(f.ball((0.4, 0.34, 0.06)), middle, (0, 0, 1), f.unit(low / HALF)),
        pit,
        nut,
    )
    k.add("orzech_okno", f.gather(bars), red, nut)

    # branches over the hatch, a root down the bark, thin stems on the top
    base = rim(np.pi, 0.0)
    limb = k.empty("orzech_galaz", nut, tuple(base))
    knot = np.array((2.75, -0.95, 4.0))
    arms = [
        [(*base, 0.12), (1.0, -0.9, 3.1, 0.12), (1.7, -0.95, 3.75, 0.11), (*knot, 0.1),
         (3.7, -0.9, 4.15, 0.075), (4.85, -0.85, 4.4, 0.025)],
        [(*rim(1.6), 0.08), (1.9, -0.75, 3.1, 0.07), (2.2, -0.9, 3.6, 0.065), (*knot, 0.06)],
        [(*rim(0.1), 0.13), (2.7, -1.0, 2.9, 0.1), (*knot, 0.085), (2.7, -0.95, 5.0, 0.06), (2.78, -0.95, 6.3, 0.03)],
    ]  # fmt: skip
    form = f.gather(
        [f.tube(q, 60, 10, relief=f.folds(3, 0.22, i)) for i, q in enumerate(arms)]
    )
    spots = np.concatenate([f.curve(np.array(q)[:, :3], 40) for q in arms])
    spurs = czesci.hairs(spots, f.unit(rng.normal(0, 1, spots.shape)), rng.uniform(0.1, 0.32, len(spots)), np.full(len(spots), 0.025), (0, 0, 0), 0.03, 4, 5, 6)  # fmt: skip
    form = f.gather([form, spurs])
    form.verts = form.verts - base
    k.add("orzech_konary", form, twig, limb)
    path = [f.unit(np.array(q)) for q in ((0.85, -0.42, 0.5), (0.88, -0.5, 0.25), (0.86, -0.6, 0.0), (0.84, -0.62, -0.25))]  # fmt: skip
    roots = [f.tube([(*on_skin(q, 0.05), r) for q, r in zip(path, (0.13, 0.1, 0.08, 0.04), strict=True)], 50, 9)]  # fmt: skip
    for x, y, high in ((-0.95, -0.7, 1.7), (0.0, -0.8, 1.0), (0.75, -0.2, 0.5)):
        a = on_skin(np.array((x, y, 2.8)), -0.05)
        roots.append(f.tube([(*a, 0.04), (*(a + (0.05, 0, high / 2)), 0.03), (*(a + (0, 0, high)), 0.015)], 16, 7))  # fmt: skip
    k.add("orzech_korzenie", f.gather(roots), twig, nut)

    grip = f.unit(np.array((-0.72, -0.62, 0.3)))
    handle = k.empty("orzech_uchwyt", nut, tuple(on_skin(grip)))
    out = f.unit(grip / HALF)
    bend = [(*(-0.15 * out), 0.16), (*(0.3 * out), 0.16), (*(0.42 * out + (-0.12, 0, 0.08)), 0.16), (*(0.42 * out + (-0.36, 0, 0.2)), 0.17)]  # fmt: skip
    k.add("orzech_rura", f.tube(bend, 40, 20), steel, handle)
    cuff = z.aim(f.turned(f.tube(f.ring(0.2, 0.2, 0.05, 0, 360, 24), 30, 8), 90, 0), 0.02 * out, (0, 0, 1), out)  # fmt: skip
    k.add("orzech_mankiet", cuff, bark, handle)

    # frame and wheels
    frame = [f.ball((1.8, 1.2, 0.35), (0, 0, 1.0))]
    frame += [f.tube([(x, -1.75, WHEEL, 0.1), (x, 1.75, WHEEL, 0.1)], 8, 10) for x in (-2.3, 2.3)]  # fmt: skip
    frame += [f.tube([(x, y, WHEEL, 0.14), (0.7 * x, y, 1.5, 0.2)], 8, 10) for x in (-2.3, 2.3) for y in (-0.7, 0.7)]  # fmt: skip
    k.add("orzech_rama", f.gather(frame), bark, root)
    for i, (x, y) in enumerate(
        ((-2.3, -2.05), (2.3, -2.05), (-2.3, 2.05), (2.3, 2.05))
    ):
        wheel = k.empty(f"orzech_kolo_{i}", root, (x, y, WHEEL))
        h = WIDE / 2
        lump = lambda s, t: 0.03 * np.sin(9 * t + 4 * s) + 0.02 * np.sin(17 * t - 6 * s)
        drum = f.lathe([(-h, 0.02), (-h, 0.66), (-0.8 * h, 0.72), (0.8 * h, 0.72), (h, 0.66), (h, 0.02)], 40, 60, relief=lump)  # fmt: skip
        k.add(f"orzech_walek_{i}", f.turned(drum, 90, 2), bark, wheel)
        a, w = rng.uniform(0, f.TAU, 900), rng.uniform(-h, h, 900)
        normal = np.stack([np.cos(a), 0 * a, np.sin(a)], -1)
        way = f.unit(normal + rng.normal(0, 0.6, normal.shape))
        length = np.minimum(rng.uniform(0.05, 0.2, 900), 0.16)
        k.add(f"orzech_mech_{i}", czesci.hairs(0.66 * normal + w[:, None] * (0, 1, 0), way, length, np.full(900, 0.022), (0, 0, 0), 0.02, 4, 4, i), moss, wheel)  # fmt: skip
        sides = [slice_face(q, rng) for q in (-1, 1)]
        k.add(f"orzech_plastry_{i}", f.gather(sides[0][0] + sides[1][0]), slices, wheel)
        k.add(f"orzech_zebra_{i}", f.gather(sides[0][1] + sides[1][1]), rib, wheel)
        k.add(f"orzech_piasta_{i}", m.disc(0.17, WIDE + 0.25, 2), steel, wheel)
        k.add(f"orzech_srodek_{i}", f.ball((0.09, WIDE / 2 + 0.17, 0.09)), pit, wheel)
    return root
