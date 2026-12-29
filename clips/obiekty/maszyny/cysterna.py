# ABOUTME: Low rusty tanker with a blue helmet cabin that hangs over its tail, a tall bent mast and bristly wheels.
# ABOUTME: Wheels turn round y; the cabin turns round z and carries the mast; the boom hinges at the top of the mast.
import zaplecze  # noqa: F401
import numpy as np

import czesci
import deska as d
import forma as f
import kamien
import kit as k
import kola
import mechanika as m
import zielnik as z

PATTERN = "itoito 322534dbe20af15b_6.jpg: niebieska kabina-hełm z rdzawym dołem, wysoki zgięty maszt z wysięgnikiem, czerwony daszek, przód z ciemnym obiektywem, kosmate koła pod błękitnymi błotnikami"
SIZE = (8.60, 6.98, 9.28)  # metres: x, y, z
PARTS = (
    "cysterna_kabina",
    "cysterna_maszt",
    "cysterna_ramie",
    *(f"cysterna_kolo_{i}" for i in range(4)),
)
VIEW = 10
BASE = np.array((0.6, 0.0, 2.75))  # the axis of the cabin
FOOT = np.array((0.35, 0.0, 5.3))  # the foot of the mast
ELBOW = np.array((-0.6, 0.0, 9.1))  # the joint of the boom
WHEELS = ((1.75, 1.36), (-1.2, 1.26))  # x and radius: front, rear
SIDE = 2.2  # y of the wheels
HELMET = np.array(  # x, lowest and highest point, half width
    [(-4.02, 3.4, 3.6, 0.12), (-3.95, 3.05, 3.92, 0.6), (-3.5, 2.86, 4.2, 1.05), (-2.2, 2.92, 4.66, 1.45), (-0.8, 2.8, 5.08, 1.75), (0.5, 2.72, 5.38, 1.92),
     (1.3, 2.7, 5.2, 1.92), (2.0, 2.7, 4.5, 1.82), (2.6, 2.7, 3.5, 1.62), (2.9, 2.7, 2.95, 1.4), (2.93, 2.72, 2.8, 0.9)]
)  # fmt: skip


def helmet(rows=300, count=320):
    """The cabin: sections across x, a little square below."""
    p = f.curve(HELMET, rows)
    t = np.arange(count) * f.TAU / count
    sn, cs = np.sin(t), np.cos(t)
    power = np.where(cs < 0, 3.2, 2.1)
    q = (np.abs(sn) ** power + np.abs(cs) ** power) ** (-1 / power)
    x = np.repeat(p[:, :1], count, 1)
    y = np.maximum(p[:, 3:4], 0.02) * q * sn
    w = (p[:, 1:2] + p[:, 2:3]) / 2 + (p[:, 2:3] - p[:, 1:2]) / 2 * q * cs
    v = np.stack([x, y, w], -1).reshape(-1, 3)
    v += (kamien.rough(1.4, 0.022, 4)(v) + kamien.rough(6, 0.008, 5)(v))[:, None] * f.unit(v - (0, 0, 3.8))  # fmt: skip
    return f.Shape(v, f.flipped(f.skin(rows, count)), x.ravel(), np.tile(cs, rows))


def parted(form, chosen):
    """Two forms from one skin: the faces with chosen[i] false, then true, each with its own vertices only."""
    faces = [np.asarray(q) for q in form.faces]
    out = []
    for side in (False, True):
        mine = [q for q in faces if (chosen[q].mean() > 0.5) == side]
        used = np.unique(np.concatenate(mine))
        place = np.zeros(len(form.verts), int)
        place[used] = np.arange(len(used))
        out.append(f.Shape(form.verts[used], [tuple(place[q].tolist()) for q in mine], form.s[used], form.c[used]))  # fmt: skip
    return out


def on_side(x, w):
    """Point on the viewer's side of the helmet at x and height w, and the direction out of it."""

    def y(x, w):
        low, high, half = (np.interp(x, HELMET[:, 0], HELMET[:, i]) for i in (1, 2, 3))
        h = np.clip((2 * w - low - high) / (high - low), -0.999, 0.999)
        power = 3.2 if h < 0 else 2.1
        return -half * (1 - abs(h) ** power) ** (1 / power)

    e = 0.03
    slope = ((y(x + e, w) - y(x - e, w)) / (2 * e), (y(x, w + e) - y(x, w - e)) / (2 * e))  # fmt: skip
    return np.array((x, y(x, w), w)), f.unit(np.array((slope[0], -1.0, slope[1])))


def arch(x, height, r, thick, y0, y1, start, stop, steps=60):
    """Band round a wheel, with a square section."""
    a = np.radians(np.linspace(start, stop, steps))
    e = 0.3 * thick
    section = [(0, y0 + e), (0, y1 - e), (e, y1), (thick - e, y1), (thick, y1 - e), (thick, y0 + e), (thick - e, y0), (e, y0)]  # fmt: skip
    v = [(x + (r + q) * np.cos(b), y, height + (r + q) * np.sin(b)) for b in a for q, y in section]  # fmt: skip
    n = len(section)
    return f.Shape(np.array(v), f.skin(steps, n), np.repeat(a, n), np.zeros(n * steps))


def along_y(x, w, y0, y1, r, steps=8, sides=10, **more):
    return f.tube([(x, y0, w, r), (x, y1, w, r)], steps, sides, **more)


def wheel_forms(r, wide, seed):
    """Tyre, pale bristles, ringed hub and its red nose."""
    rng = np.random.default_rng(seed)
    tyre = kola.tyre(r, wide, 40, 0.07, 0.5, 0.62, 60, 240)
    out = []
    for s in (-1, 1):
        for far, count, long in (
            (0.73, 170, 0.08),
            (0.84, 190, 0.07),
            (0.93, 200, 0.06),
        ):
            a = np.arange(count) * f.TAU / count + rng.normal(0, 0.02, count)
            way = np.stack([np.cos(a), 0 * a, np.sin(a)], -1)
            roots = far * r * way + (0, s * wide * (0.49 if far < 0.9 else 0.46), 0)
            lean = way + (0, s * 0.35, 0) + rng.normal(0, 0.2, way.shape)
            out.append(czesci.hairs(roots, lean, r * long * rng.uniform(0.6, 1.25, count), np.full(count, 0.016), (0, 0, 0), 0.02, 4, 5, seed))  # fmt: skip
    n = 1100  # shaggy tread
    a, y = rng.uniform(0, f.TAU, n), rng.uniform(-0.42, 0.42, n) * wide
    way = np.stack([np.cos(a), 0 * a, np.sin(a)], -1)
    shag = czesci.hairs(0.93 * r * way + y[:, None] * (0, 1, 0), way + rng.normal(0, 0.35, way.shape), rng.uniform(0.05, 0.11, n), np.full(n, 0.016), (0, 0, 0), 0.02, 4, 5, seed + 1)  # fmt: skip
    hub = kola.hub(0.68 * r, 1.0 * wide, 4, 0.2, 72)
    nose = [f.ball((0.13 * r, 0.12, 0.13 * r), (0, s * (0.5 * wide + 0.14 * r), 0), 14, 18) for s in (-1, 1)]  # fmt: skip
    return f.gather([tyre, shag]), f.gather(out), hub, f.gather(nose)


def figure():
    root = k.empty("cysterna")
    rng = np.random.default_rng(44)
    blue = k.paint("cysterna_blekit", ["#1C6C94", "#2E9CC4", "#7CCCDC"], scale=0.55, wrinkles=0.35, rough=0.42, coat=0.2, patches=("#3C4A3C", 0.2))  # fmt: skip
    teal = m.rust("cysterna_morski", ("#1C3E48", "#3C7888", "#7CB4BC"), "#6A3218", 0.34, 1.2)  # fmt: skip
    rust = m.rust("cysterna_rdza", ("#24100C", "#5C2616", "#94482A"), "#26383A", 0.32, 1.1)  # fmt: skip
    red = m.rust("cysterna_czerwien", ("#5E140E", "#A42C1C", "#CC5034"), "#2C100C", 0.3, 1.3)  # fmt: skip
    orange = m.rust("cysterna_ruda", ("#6A2410", "#A8441C", "#D07434"), "#2A1610", 0.4, 1.2)  # fmt: skip
    scale = m.rust("cysterna_luska", ("#4A4A22", "#8A5424", "#B8742C"), "#3E5040", 0.42, 2.2)  # fmt: skip
    dark = k.paint("cysterna_czern", ["#070809", "#141619", "#2C3034"], scale=1.0, wrinkles=0.7, rough=0.75)  # fmt: skip
    tread = k.paint("cysterna_guma", ["#0A1014", "#1C282C", "#3A4C50"], scale=1.2, wrinkles=0.8, rough=0.9)  # fmt: skip
    pale = k.paint("cysterna_szczecina", ["#1C282A", "#4A6262", "#8CA09A"], scale=2, rough=0.8)  # fmt: skip
    ochre = m.rust("cysterna_zolty", ("#6A5420", "#A88C3C", "#CCB870"), "#5A2C14", 0.3, 2)  # fmt: skip
    olive = k.paint("cysterna_oliwka", ["#3A3C1C", "#6C6C34", "#9A9450"], scale=2, rough=0.85)  # fmt: skip

    # hull between the wheels, and the ribbed roll that closes its lower front
    line = d.outline([(-2.5, 1.0), (-2.6, 2.0), (-1.6, 2.45), (1.6, 2.5), (3.25, 2.42), (3.55, 2.0), (3.85, 1.6), (3.8, 1.2), (3.3, 0.7), (2.4, 0.55), (-1.8, 0.6)], 200)  # fmt: skip
    hull = d.board(line, -1.72, 1.72, 0.12, (0.6, 1.6))
    hull.verts[:, 2] += kamien.rough(1.6, 0.02, 2)(hull.verts)
    k.add("cysterna_kadlub", hull, rust, root)
    roll = m.ribbed([(3.3, -1.9, 1.08, 0.56), (3.3, -1.6, 1.08, 0.7), (3.3, 0, 1.08, 0.73), (3.3, 1.6, 1.08, 0.7), (3.3, 1.9, 1.08, 0.56)], 2.6, 0.045, 48, 150)  # fmt: skip
    k.add("cysterna_wal", roll, rust, root)
    k.add("cysterna_osie", f.gather([along_y(x, r, -SIDE, SIDE, 0.24, 6, 14) for x, r in WHEELS]), dark, root)  # fmt: skip
    neck = m.loft([(2.2, 2.2, 1.35, 4), (2.6, 1.9, 1.3, 3), (2.95, 1.75, 1.35, 3)], 80, 24, lambda w, a: 0.03 * np.sin(24 * a))  # fmt: skip
    k.add("cysterna_szyja", m.moved(neck, (0.4, 0, 0)), dark, root)

    # visor: a dark step and a red plate that runs round the front
    step = m.loft([(2.36, 2.35, 1.85, 5), (2.42, 2.5, 1.98, 5), (2.66, 2.48, 1.96, 5), (2.7, 2.4, 1.9, 5)], 160, 26)  # fmt: skip
    k.add("cysterna_stopien", m.moved(step, (0.95, 0, 0)), rust, root)
    plate = m.loft([(2.66, 2.56, 2.03, 5), (2.7, 2.62, 2.09, 5), (2.8, 2.58, 2.05, 5), (2.9, 2.3, 1.85, 4.5), (2.94, 1.9, 1.6, 4)], 160, 30)  # fmt: skip
    k.add("cysterna_daszek", m.moved(plate, (0.95, 0, 0)), red, root)
    a = np.linspace(-0.5 * np.pi, 0.5 * np.pi, 40)
    q = (np.abs(np.cos(a)) ** 5 + np.abs(np.sin(a)) ** 5) ** (-1 / 5)
    lip = [np.stack([0.95 + b * q * np.cos(a), c * q * np.sin(a), 0 * a + w, 0 * a + 0.045], -1) for b, c, w in ((2.52, 2.0, 2.4), (2.6, 2.07, 2.68))]  # fmt: skip
    k.add("cysterna_listwy", f.gather([f.tube(p, 90, 8) for p in lip]), teal, root)

    # sloping front: orange panels, slats, the lens in its hood
    slope = lambda t, out=0.0: (3.34 + 0.5 * t + 0.8 * out, 2.3 - 0.7 * t + 0.6 * out)
    panels, slats, gaps = [], [], []
    for y0, y1 in ((-1.62, -0.24), (0.68, 1.62)):
        middle, wide = (y0 + y1) / 2, y1 - y0
        for t, high in ((0.12, 0.2), (0.86, 0.3)):
            form = f.turned(m.block(wide, 0.08, high, (0, 0, -high / 2), 0.96, 0.03, 0.05, count=64), 90, 2)  # fmt: skip
            x, w = slope(t, 0.03)
            panels.append(m.moved(f.turned(form, -35, 1), (x, middle, w)))
        for t in (0.28, 0.4, 0.52, 0.64):
            x, w = slope(t, 0.05)
            slats.append(along_y(x, w, y0, y1, 0.035, wide=1.6))
        x, w = slope(0.46, 0.02)
        gaps.append(f.ball((0.12, wide / 2, 0.2), (x, middle, w), 14, 24))
    k.add("cysterna_plyty", f.gather(panels), orange, root)
    k.add("cysterna_zebra", f.gather(slats), teal, root)
    k.add("cysterna_szczeliny", f.gather(gaps), dark, root)
    hood = [m.moved(f.turned(m.block(0.95, 0.5, 0.75, (0, 0, -0.32), 0.8, 0.06, 0.18), 90, 2), (3.5, 0.22, 2.06))]  # fmt: skip
    ring = f.tube([(3.86, 0.22 + 0.43 * np.cos(b), 1.98 + 0.43 * np.sin(b), 0.05) for b in np.linspace(0, f.TAU, 33)], 60, 10, closed=True, hint=(1, 0, 0))  # fmt: skip
    k.add("cysterna_oprawa", f.gather(hood), teal, root)
    k.add("cysterna_obrecz", ring, dark, root)
    pipe = f.lathe([(3.4, 0.4), (3.92, 0.42), (3.99, 0.4), (3.95, 0.34), (3.62, 0.3), (3.6, 0.01)], 40, 40)  # fmt: skip
    k.add("cysterna_obiektyw", m.moved(pipe, (0, 0.22, 1.98)), dark, root)

    # on the roll: hoops with hoses, a hatch plate, bolts
    hoops, hoses = [], []
    for y in (-0.15, 0.62):
        hoops.append(f.tube([(3.95, y - 0.2, 1.3, 0.035), (4.12, y - 0.15, 1.36, 0.04), (4.14, y + 0.15, 1.36, 0.04), (3.95, y + 0.2, 1.3, 0.035)], 24, 8))  # fmt: skip
        hoops.append(f.ball((0.08, 0.1, 0.08), (4.12, y, 1.34), 8, 12))
        hoses.append(m.ribbed([(4.12, y, 1.32, 0.05), (4.16, y - 0.03, 1.05, 0.055), (4.08, y - 0.12, 0.75, 0.055), (3.78, y - 0.28, 0.5, 0.045), (3.5, y - 0.4, 0.46, 0.03)], 12, 0.16, 10, 70))  # fmt: skip
    k.add("cysterna_zaczepy", f.gather(hoops), ochre, root)
    k.add("cysterna_weze", f.gather(hoses), orange, root)
    k.add("cysterna_klapka", m.moved(f.turned(m.block(0.5, 0.14, 0.5, (0, 0, -0.25), 1.0, 0.03, 0.05, count=64), 90, 2), (3.98, -1.05, 1.12)), teal, root)  # fmt: skip
    knobs = []
    for y in np.linspace(-1.7, 1.7, 13):
        b = rng.uniform(-0.5, 0.6)
        knobs.append((3.3 + 0.74 * np.cos(b), y, 1.08 + 0.74 * np.sin(b)))
    k.add("cysterna_sruby", m.bolts(knobs, 0.06, "x"), orange, root)

    # mudguards over the front wheels: blue band outside, rusty ring towards the front
    guards, rims = [], []
    for s in (-1, 1):
        x, r = WHEELS[0]
        y0, y1 = sorted((s * 1.68, s * 2.62))
        guards.append(arch(x, r, r + 0.13, 0.1, y0, y1, -24, 172))
        y0, y1 = sorted((s * 2.56, s * 2.68))
        guards.append(arch(x, r, r + 0.08, 0.22, y0, y1, -24, 172))
        y0, y1 = sorted((s * 1.66, s * 2.3))
        rims.append(arch(x + 0.28, r - 0.02, r + 0.16, 0.12, y0, y1, -16, 80, 40))
        rims.append(arch(x + 0.5, r - 0.06, r + 0.13, 0.12, y0, y1 - 0.12 * s, -14, 70, 40))  # fmt: skip
        x, r = WHEELS[1]
        y0, y1 = sorted((s * 1.68, s * 1.9))
        rims.append(arch(x, r, r + 0.06, 0.1, y0, y1, 30, 170, 40))
    k.add("cysterna_blotniki", f.gather(guards), teal, root)
    k.add("cysterna_pierscienie", f.gather(rims), rust, root)

    for i, (n, s) in enumerate(((0, -1), (1, -1), (0, 1), (1, 1))):
        x, r = WHEELS[n]
        wheel = k.empty(f"cysterna_kolo_{i}", root, (x, s * SIDE, r))
        tyre, bristles, hub, nose = wheel_forms(r, 0.82, 10 * i + 5)
        k.add(f"cysterna_opona_{i}", tyre, tread, wheel)
        k.add(f"cysterna_wlosie_{i}", bristles, pale, wheel)
        k.add(f"cysterna_piasta_{i}", hub, teal, wheel)
        k.add(f"cysterna_nos_{i}", nose, red, wheel)
        if n:  # spear on the rear axle
            spear = [f.tube([(0, s * 0.5, 0, 0.11), (0, s * 0.85, 0, 0.08), (0, s * 1.25, 0, 0.04)], 20, 10, relief=f.folds(6, 0.2, i))]  # fmt: skip
            spear += [f.tube([(0, s * 0.8, 0, 0.03), (0.13 * np.cos(b), s * 0.93, 0.13 * np.sin(b), 0.008)], 5, 6) for b in np.arange(5) * f.TAU / 5]  # fmt: skip
            k.add(f"cysterna_wlocznia_{i}", f.gather(spear), red, wheel)

    # cabin
    cabin = k.empty("cysterna_kabina", root, tuple(BASE))

    def fit(name, form, look):
        k.add(f"cysterna_{name}", m.moved(form, -BASE), look, cabin)

    # the paint has gone from the lower part, with a ragged edge
    shell = helmet()
    v = shell.verts
    edge = 3.4 + 0.12 * np.clip(v[:, 0] + 2, -3, 3)
    edge += kamien.rough(1.6, 0.35, 11)(v) + kamien.rough(6, 0.3, 12)(v) + kamien.rough(17, 0.2, 13)(v)  # fmt: skip
    paint, bare = parted(shell, v[:, 2] < edge)
    fit("helm", paint, blue)
    fit("helm_rdza", bare, scale)
    scabs = {"rude": [], "oliwkowe": [], "ciemne": [], "czerwone": []}
    names = list(scabs)
    for _ in range(1700):  # scabs of rust and lichen on the lower part, on both sides
        x = rng.uniform(-3.2, 2.8)
        w = 2.85 + 1.6 * rng.random() ** 1.7 * (0.5 + 0.5 * np.clip((x + 3) / 3, 0, 1))
        if w > np.interp(x, HELMET[:, 0], HELMET[:, 2]) - 0.04:
            continue
        place, out = on_side(x, w)
        if rng.random() < 0.5:
            place, out = place * (1, -1, 1), out * (1, -1, 1)
        size = 0.02 + 0.055 * rng.random() ** 2
        form = f.ball((size, size * rng.uniform(0.5, 1), 0.014), steps=6, sides=9)
        way = np.cross(out, f.unit(rng.normal(0, 1, 3)))
        scabs[names[rng.choice(4, p=(0.38, 0.32, 0.25, 0.05))]].append(z.aim(form, place, way, out))  # fmt: skip
    pits = []
    for _ in range(170):  # chips on the crown
        x, w = rng.uniform(-1.6, 2.1), rng.uniform(4.3, 5.3)
        if w > np.interp(x, HELMET[:, 0], HELMET[:, 2]) - 0.04:
            continue
        place, out = on_side(x, w)
        side = np.array((1, rng.choice((-1, 1)), 1))
        size = rng.uniform(0.012, 0.035)
        pits.append(z.aim(f.ball((size, size, 0.012), steps=5, sides=7), place * side, np.cross(out * side, (0.3, 0.2, 0.9)), out * side))  # fmt: skip
    for (name, forms), look in zip(scabs.items(), (orange, olive, dark, red), strict=True):  # fmt: skip
        fit(f"luski_{name}", f.gather(forms), look)
    fit("odpryski", f.gather(pits), dark)
    # lance along the side, and an oval badge without a sign
    lance = [(-4.35, -0.95, 3.5, 0.025), (-3.4, -1.22, 3.78, 0.035), (-2.2, -1.52, 4.0, 0.05), (-1.75, -1.62, 4.02, 0.06), (-1.3, -1.7, 4.16, 0.05), (-0.5, -1.84, 4.34, 0.05), (-0.3, -1.84, 4.42, 0.035)]  # fmt: skip
    lance[1:] = [
        (x, on_side(x, w)[0][1] - 0.03, w, r) for x, _, w, r in lance[1:]
    ]  # it lies on the skin
    fit("lanca", f.tube(lance, 70, 9, relief=f.folds(3, 0.15, 2)), teal)
    place, out = on_side(1.5, 4.5)
    badge = [f.tube([(0.2 * np.cos(b), 0.27 * np.sin(b), 0.02, 0.035) for b in np.linspace(0, f.TAU, 25)], 40, 8, closed=True)]  # fmt: skip
    badge += [f.tube([(q, -0.17, 0.02, 0.018), (q, 0.17, 0.02, 0.018)], 6, 6) for q in (-0.08, 0, 0.08)]  # fmt: skip
    fit("znak", z.aim(f.gather(badge), place, np.cross((0, 0, 1), out), out), teal)

    # mast and boom
    mast = k.empty("cysterna_maszt", cabin, tuple(FOOT - BASE))
    pole = m.ribbed([(0, 0, -0.15, 0.13), (0, 0, 1.0, 0.115), (0, 0, 3.0, 0.1), (-0.02, 0, 3.45, 0.095), (-0.16, 0, 3.72, 0.085), (-0.42, 0, 3.82, 0.07), (-0.95, 0, 3.8, 0.055)], 7, 0.06, 20, 330)  # fmt: skip
    cuffs = [f.tube([(0, 0, w - 0.05, 0.15), (0, 0, w + 0.05, 0.15)], 6, 20) for w in (0.05, 1.05, 2.1)]  # fmt: skip
    k.add("cysterna_slup", f.gather([pole, *cuffs]), teal, mast)
    boom = k.empty("cysterna_ramie", mast, tuple(ELBOW - FOOT))
    knot = f.ball((0.26, 0.15, 0.16), steps=26, sides=30)
    knot.verts *= (1 + kamien.rough(9, 0.12, 3)(knot.verts))[:, None]
    k.add("cysterna_wezel", knot, dark, boom)
    arm = [(-0.1, 0, -0.04, 0.09), (-1.0, 0, -0.72, 0.085), (-1.85, 0, -1.28, 0.1), (-2.1, 0, -1.55, 0.07), (-2.9, 0, -2.1, 0.06), (-3.75, 0, -2.85, 0.025)]  # fmt: skip
    forms = [f.tube(arm, 110, 12, relief=f.folds(3, 0.25, 7))]
    barbs = [((-1.6, 0, -1.12, 0.05), (-1.9, 0, -1.4, 0.07), (-2.2, 0, -1.85, 0.012)), ((-1.95, 0, -1.4, 0.05), (-1.85, 0, -1.15, 0.05), (-1.72, 0, -0.95, 0.01)),
             ((-2.75, 0, -1.98, 0.04), (-2.95, 0, -2.02, 0.06), (-2.6, 0, -1.78, 0.012)), ((-3.2, 0, -2.38, 0.04), (-3.0, 0, -2.42, 0.06), (-2.7, 0, -2.3, 0.012))]  # fmt: skip
    forms += [f.tube(q, 18, 8) for q in barbs]
    k.add("cysterna_wysiegnik", f.gather(forms), tread, boom)
    return root
