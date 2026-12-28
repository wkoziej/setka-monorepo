"""Build the 3D snail clip.

blender -b --factory-startup -P build.py -- [--grey] [--scale 100] [--samples 16]
Render: blender -b out/slimak3d.blend -s 1 -e 480 -a
"""

import argparse
import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kit  # noqa: E402
import story as s  # noqa: E402
from kit import (  # noqa: E402
    BLUE,
    CREAM,
    INK,
    RAINBOW,
    RED,
    add,
    bake,
    eased,
    empty,
    key,
    mat,
    mesh,
    put,
    rad,
    rgb,
    rgba,
    show,
    spot,
    spot_empty,
    tube,
)

F = s.frame
BEAT = s.BAR // 4
FOREVER = s.END + 2
LYRICS = """\
ślimak pędziwiatr mknie przez świat,
nie zatrzymuje się ani na chwilę,
nie zauważa, że mimo tego,
albo nawet przez to,
cały czas jest w tyle
"""


# --- characters: local x = ahead, -y = to the camera, z = up; the shell radius is 1 ---
class Snail:
    def __init__(self, name, color, road, scale, lid=0.0, shell=True, body=INK):
        self.root = empty(name, scale=scale)
        self.body = empty("body", self.root)
        self.shell = (
            kit.small_shell(self.body, color, road, (0, 0, 1.15), 1.0)
            if shell
            else None
        )
        kw = {"rough": 0.45, "clay": 0.05, "coat": 0.15}
        foot = [
            (-1.95, 0, 0.05, 0.03),
            (-1.5, 0, 0.1, 0.12),
            (-0.7, 0, 0.17, 0.26),
            (0.3, 0, 0.2, 0.32),
            (1.05, 0, 0.24, 0.33),
            (1.45, 0, 0.55, 0.3),
            (1.55, 0, 1.0, 0.27),
            (1.68, 0, 1.38, 0.29),
            (1.8, 0, 1.55, 0.12),
        ]
        tube("foot", foot, body, self.body, **kw)
        self.head = empty("head", self.body, (1.66, 0, 1.45))
        self.gaze, self.lids = [], []
        for y, dx, dz in ((-0.24, 0.02, 0.92), (0.24, 0.5, 0.74)):
            stalk = [
                (0, y * 0.5, -0.15, 0.1),
                (dx * 0.4, y * 0.8, dz * 0.45, 0.075),
                (dx, y * 1.35, dz, 0.07),
            ]
            tube("stalk", stalk, body, self.head, **kw)
            eye = empty("eye", self.head, (dx, y * 1.35, dz + 0.2))
            put("ball", "#FBF6EA", eye, size=0.33, rough=0.18, clay=0, coat=0.6)
            gaze = empty("gaze", eye, rot=(0, 0, rad(-40)))
            put(
                "ball",
                "#0E0E12",
                gaze,
                (0.245, 0, 0),
                (0.1, 0.165, 0.165),
                rough=0.12,
                clay=0,
                coat=0.8,
            )
            put(
                "ball",
                "#FFFFFF",
                gaze,
                (0.328, -0.05, 0.075),
                (0.02, 0.04, 0.04),
                emit=0.6,
                clay=0,
            )
            hood = empty("lid", eye, rot=(0, rad(-90 + 80 * lid), rad(-40)))
            add("lid", half_ball(), hood, scale=0.365, m=mat(body, **kw))
            self.gaze.append(gaze)
            self.lids.append(hood)

    def wobble(self, f0, f1, amount=1.0, phase=0, nod=lambda f: 0):
        """Whole beats only: the loop has no seam."""

        def body(f):
            w = math.sin(2 * math.pi * (f + phase) / BEAT)
            return {"scale": (1 + 0.035 * amount * w, 1, 1 - 0.03 * amount * w)}

        def head(f):
            a = 2 * math.pi * (f + phase) / (2 * BEAT)
            return {
                "rot": (
                    0.05 * amount * math.sin(a),
                    amount * (0.07 * math.sin(a * 2 - 0.9)) + nod(f),
                    0.05 * amount * math.cos(a),
                )
            }

        bake(self.body, f0, f1, body)
        bake(self.head, f0, f1, head)

    def look(self, keys):
        """[(frame, yaw, pitch)] in degrees. yaw 0 = ahead, -90 = to the camera."""
        for g, lid in zip(self.gaze, self.lids):
            eased(g, "rotation_euler", [(f, (0, rad(-p), rad(y))) for f, y, p in keys])
            eased(lid, "rotation_euler", [(f, rad(y)) for f, y, _ in keys], index=2)

    def blink(self, frames, rest=0.0):
        a, b = rad(-90 + 80 * rest), rad(38)
        ks = [(0, a)]
        for f in frames:
            ks += [(f - 3, a), (f, b), (f + 2, b), (f + 6, a)]
        for lid in self.lids:
            eased(lid, "rotation_euler", ks, index=1)


def half_ball():
    me = bpy.data.meshes.get("half_ball")
    if me:
        return me
    n, k = 24, 8
    vs = [
        (
            math.sin(j / k * math.pi / 2) * math.cos(i / n * 2 * math.pi),
            math.sin(j / k * math.pi / 2) * math.sin(i / n * 2 * math.pi),
            math.cos(j / k * math.pi / 2),
        )
        for j in range(k + 1)
        for i in range(n)
    ]
    fs = [
        (j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n)
        for j in range(k)
        for i in range(n)
    ]
    return mesh("half_ball", vs, fs)


def frog(scale=1.0):
    root = empty("FROG", scale=scale)
    g, d = "#6E9A3C", "#547A2C"
    put("lump", g, root, (0, 0, 0.27), (0.36, 0.27, 0.27))
    put("lump", g, root, (0.24, 0, 0.42), (0.24, 0.25, 0.17))
    for y in (-1, 1):
        put("ball", d, root, (-0.12, 0.25 * y, 0.15), (0.24, 0.1, 0.15))
        put("ball", d, root, (-0.05, 0.33 * y, 0.04), (0.2, 0.08, 0.04))
        put("rod", d, root, (0.26, 0.15 * y, 0.14), (0.045, 0.045, 0.28))
        put("ball", "#FBF6EA", root, (0.27, 0.13 * y, 0.6), 0.115, rough=0.2, clay=0)
        put("ball", g, root, (0.235, 0.13 * y, 0.6), 0.117)
        p = put(
            "ball",
            "#0E0E12",
            root,
            (0.34, 0.15 * y - 0.025, 0.61),
            (0.045, 0.055, 0.06),
            rough=0.1,
            clay=0,
        )
        p.name = "pupil"
    root["lids"] = 1
    for y in (-1, 1):
        lid = empty("froglid", root, (0.27, 0.13 * y, 0.6), (0, rad(-100), 0))
        add("lid", frog_lid(g), lid, scale=0.127)
    return root


def frog_lid(color):
    me = bpy.data.meshes.get("frog_lid")
    if not me:
        me = half_ball().copy()
        me.name = "frog_lid"
        me.materials.clear()
        me.materials.append(mat(color))
    return me


def frog_lids(root, keys):
    """[(frame, 0 open .. 1 closed)]"""
    for o in root.children:
        if o.name.startswith("froglid"):
            eased(
                o,
                "rotation_euler",
                [(f, rad(s.lerp(-100, 55, c))) for f, c in keys],
                index=1,
            )


# --- scenery ---
class World:
    """Everything here belongs to the small world. In the finale it becomes a shell."""

    def __init__(self):
        self.props = []

    def prop(self, o):
        self.props.append(o)
        return o


def tree(parent, rng, season, h=1.0):
    trunk = "#4A3A33" if season < 3 else "#3A3A42"
    put("cone", trunk, parent, (0, 0, 0.55 * h), (0.085, 0.085, 1.2 * h), bevel=0)
    if season == 3:
        for i in range(5):
            a = rng.uniform(0, 6.28)
            z = (0.45 + 0.13 * i) * h
            e = empty("branch", parent, (0, 0, z), (0, rad(48), a))
            put("cone", trunk, e, (0, 0, 0.2), (0.03, 0.03, 0.45), bevel=0)
        return
    leaf = [
        ["#7E9C55", "#93AD63"],
        ["#53753F", "#668747"],
        ["#C0561F", "#D9822B"],
    ][season]
    for i in range(4):
        a = i * 2.1 + rng.random()
        r = 0.0 if i == 0 else 0.24
        size = rng.uniform(0.3, 0.42) if i else 0.45
        put(
            "lump",
            leaf[i % 2],
            parent,
            (r * math.cos(a), r * math.sin(a), (1.15 + 0.12 * (i % 3)) * h),
            size * h,
            (a, a, 0),
        )


def house(parent, k=0):
    """Origin: the ground in front of the door. The body goes into the hill (+y)."""
    wall = ["#E8DCC2", "#E4D2B0", "#D9C4A2", "#CFCBC6"][k]
    roof = ["#7A5A6B", "#74536A", "#6A4A5E", "#F1F2F2"][k]
    put("box", wall, parent, (0, 0.7, 0.85), (1.9, 1.4, 1.75), bevel=0.03)
    put("roof", roof, parent, (0, 0.7, 1.68), (2.2, 1.9, 0.95), bevel=0.03)
    put("box", "#6B4A45", parent, (0.55, 0.9, 2.45), (0.26, 0.26, 0.7))
    put("box", "#8A4B34", parent, (-0.5, -0.02, 0.55), (0.55, 0.08, 1.1), bevel=0.04)
    put("ball", "#E8C25A", parent, (-0.32, -0.08, 0.55), 0.035)
    w = empty("window", parent, (0.42, -0.02, 0.98))
    put("box", "#6B4A45", w, (0, 0, 0), (0.74, 0.08, 0.74), bevel=0.05)
    glass = add(
        "glass",
        mesh(
            "glass",
            [(-0.3, 0, -0.3), (0.3, 0, -0.3), (0.3, 0, 0.3), (-0.3, 0, 0.3)],
            [(0, 1, 2, 3)],
        ),
        w,
        (0, -0.05, 0),
    )
    for sz in ((0.62, 0.03, 0.035), (0.035, 0.03, 0.62)):
        put("box", "#6B4A45", w, (0, -0.075, 0), sz, bevel=0.01)
    return w, glass


def lit(glass, name, color="#FFC65A", keys=None, strength=1.6):
    m = mat(color, 0.4, emit=strength, clay=0).copy()
    m.name = name
    glass.data.materials.append(m)
    if keys:
        n = m.node_tree
        i = kit.node_input(n.nodes["Principled BSDF"], "Emission Strength")
        path = i.path_from_id("default_value")
        key(n, path, [(f, strength * v) for f, v in keys])
        i = n.nodes["Principled BSDF"].inputs["Base Color"]
        dark = rgba("#2A2C38")
        key(
            n,
            i.path_from_id("default_value"),
            [
                (f, tuple(s.lerp(p, q, v) for p, q in zip(dark, rgba(color))))
                for f, v in keys
            ],
        )


def stairs(parent_fn, k):
    """Few steps along the wall from one terrace to the next one."""
    for i in range(8):
        loc, rot = spot(k, 0.55 + 0.27 * i, 1.02 + 0.07 * i, 0.0)
        root = parent_fn(empty("step", None, loc, rot))
        h = s.RISE * (i + 1) / 8
        put(
            "box",
            "#574650",
            root,
            (0, 0.1, h / 2 - 0.03),
            (0.3, 0.62, h - 0.06),
            bevel=0.02,
        )
        put("box", "#F3E6C8", root, (0, 0.07, h - 0.03), (0.27, 0.66, 0.08), bevel=0.02)


def hill(w):
    me = kit.shell_mesh("hill", 300)
    m = mat(None, 0.85, attr=True, clay=0.25)
    m = m.copy()
    m.use_backface_culling = True
    me.materials.append(m)
    o = add("HILL", me)
    # The seasons melt and the red shell appears.
    n, ln = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    mix = n.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.name = "melt"
    col = next(x for x in n if x.type == "VERTEX_COLOR")
    ln.new(col.outputs[0], mix.inputs[6])
    mix.inputs[7].default_value = rgba(RED)
    ln.new(mix.outputs[2], b.inputs["Base Color"])
    geo, sep = n.new("ShaderNodeNewGeometry"), n.new("ShaderNodeVectorMath")
    sep.operation = "LENGTH"
    nz, ad, mr = (
        n.new("ShaderNodeTexNoise"),
        n.new("ShaderNodeMath"),
        n.new("ShaderNodeMapRange"),
    )
    nz.inputs["Scale"].default_value = 0.25
    ad.operation = "MULTIPLY_ADD"
    flat = n.new("ShaderNodeVectorMath")
    flat.operation = "MULTIPLY"
    flat.inputs[1].default_value = (1, 1, 0)
    ln.new(geo.outputs["Position"], flat.inputs[0])
    ln.new(flat.outputs[0], sep.inputs[0])
    ln.new(geo.outputs["Position"], nz.inputs["Vector"])
    ln.new(nz.outputs[0], ad.inputs[0])
    ad.inputs[1].default_value = 8
    ln.new(sep.outputs["Value"], ad.inputs[2])
    front = n.new("ShaderNodeValue")
    a2 = n.new("ShaderNodeMath")
    a2.operation = "SUBTRACT"
    ln.new(front.outputs[0], a2.inputs[0])
    ln.new(ad.outputs[0], a2.inputs[1])
    ln.new(a2.outputs[0], mr.inputs["Value"])
    mr.inputs["From Max"].default_value = 2.5
    ln.new(mr.outputs[0], mix.inputs[0])
    key(
        m.node_tree,
        front.outputs[0].path_from_id("default_value"),
        [
            (1, 40),
            (F(3) - 1, 40),
            (F(3), 0),
            (F(28.3), 0),
            (F(30.2), 28),
            (F(30.6), 40),
        ],
    )
    cap = put("ball", RED, o, (0, 0, 10.4), (2.7, 2.7, 1.4), rough=0.42)
    show(cap, (1, F(3)), (F(28.4), FOREVER))

    # The road: sand in front of the runner, rainbow behind.
    road = add("ROAD", kit.road_mesh("road", 300, RAINBOW, u0=-0.5))
    rm = mat(None, 0.45, attr=True, clay=0.04, coat=0.25).copy()
    road.data.materials.append(rm)
    n, ln = rm.node_tree.nodes, rm.node_tree.links
    col = next(x for x in n if x.type == "VERTEX_COLOR")
    at, cmp, mix = (
        n.new("ShaderNodeAttribute"),
        n.new("ShaderNodeMath"),
        n.new("ShaderNodeMix"),
    )
    at.attribute_name = "u"
    cmp.operation = "LESS_THAN"
    mix.data_type = "RGBA"
    val = n.new("ShaderNodeValue")
    ln.new(at.outputs["Fac"], cmp.inputs[0])
    ln.new(val.outputs[0], cmp.inputs[1])
    ln.new(cmp.outputs[0], mix.inputs[0])
    mix.inputs[6].default_value = rgba("#CDBB98")
    ln.new(col.outputs[0], mix.inputs[7])
    ln.new(mix.outputs[2], n["Principled BSDF"].inputs["Base Color"])
    ks = [(f, 9) for f in (1, F(3) - 1)]
    gone = F(s.GONE)
    ks += [
        (f, s.runner_u(f) - 0.4 / s.radius(s.runner_u(f)) / 6.28)
        for f in range(F(3), gone)
    ]
    ks += [(F(30.5), 5.1), (FOREVER, 9)]
    key(rm.node_tree, val.outputs[0].path_from_id("default_value"), ks)
    return o


def scenery(w, rng):
    """Trees stand at the wall and leave space for the homes and the rail."""
    u = 0.04
    while u < 4.75:
        r = s.radius(u)
        near = abs(u - round(u)) * 6.28 * r
        season = min(int(u + 0.5), 3)
        busy = near < 4.3 or 0.5 < u < 1.1
        if not busy:
            e = w.prop(spot_empty("tree", u, 0, rng.uniform(0.86, 1.0)))
            e.rotation_euler[2] += rng.uniform(-0.6, 0.6)
            tree(e, rng, season, rng.uniform(0.75, 1.3))
        if rng.random() < 0.6 and near > 3:
            side = rng.choice([-0.8, -0.72])
            e = w.prop(spot_empty("stone", u, rng.uniform(0.4, 1), side))
            c = ["#A8A08C", "#B59B6C", "#8C6A54", "#DDE2E6"][season]
            put("lump", c, e, (0, 0, 0.05), (rng.uniform(0.1, 0.2), 0.12, 0.1))
        if rng.random() < 0.75 and season < 3:
            e = w.prop(
                spot_empty(
                    "grass",
                    u,
                    rng.uniform(0, 1),
                    rng.choice([-0.83, 0.62]) if not busy else -0.83,
                )
            )
            c = ["#5F7F3C", "#B08B2E", "#8A4A26"][season]
            for i in range(5):
                put(
                    "cone",
                    c,
                    e,
                    (0.06 * i - 0.12, 0, 0.11),
                    (0.022, 0.022, 0.28),
                    (rng.uniform(-0.3, 0.3), rng.uniform(-0.4, 0.4), 0),
                    bevel=0,
                )
        if season == 0 and rng.random() < 0.6:
            e = w.prop(spot_empty("flower", u, rng.uniform(0, 1), -0.78))
            put("rod", "#5F7F3C", e, (0, 0, 0.12), (0.012, 0.012, 0.24), bevel=0)
            put(
                "lump",
                rng.choice(["#F4EBD6", "#E8C25A", "#D98C8C"]),
                e,
                (0, 0, 0.26),
                0.06,
            )
        u += rng.uniform(1.2, 2.3) / (2 * math.pi * r)
    # posts of a fence make the edge of the world visible in summer
    for i in range(60):
        e = w.prop(spot_empty("post", 0.66 + i * 0.0062, 0, -0.86))
        put("box", "#8B6B4A", e, (0, 0, 0.16), (0.05, 0.05, 0.36), bevel=0.01)


HIDE = {0: (9, 13), 1: (17, 19), 2: (19, 23)}


def clouds(w, rng):
    for i in range(22):
        a = i * 2.4 + rng.uniform(-0.2, 0.2)
        r, z = rng.uniform(30, 40), rng.uniform(-3, 17)
        e = w.prop(
            empty(
                "cloud",
                None,
                (r * math.cos(a), r * math.sin(a), z),
                (0, 0, a + math.pi / 2),
                rng.uniform(0.9, 1.6),
            )
        )
        for j, (x, h) in enumerate([(-1.7, 0.6), (-0.7, 1.0), (0.5, 1.2), (1.6, 0.75)]):
            c = put(
                "lump", "#F3ECDD", e, (x, 0, h * 0.4), (1.05, 0.7, h), (0, 0, j), clay=0
            )
            c.visible_shadow = False


def homes(w):
    out = []
    for k in range(4):
        e = w.prop(spot_empty(f"HOME{k}", k, -1.35, 1.02))
        n0 = len(w.props) - 1
        out.append(house(e, k))
        stairs(w.prop, k)
        # the roof of the lower home would cover the picture
        for o in w.props[n0:]:
            if k in HIDE:
                o["hide"] = [HIDE[k]]
    stairs(w.prop, 4)
    lit(out[0][1], "win0")
    lit(out[1][1], "win1")
    lit(
        out[2][1],
        "win2",
        keys=[
            (1, 1),
            (F(18.35), 1),
            (F(18.35) + 6, 0.25),
            (F(18.35) + 9, 0.6),
            (F(18.35) + 22, 0),
        ],
    )
    lit(out[3][1], "win3", "#2A2C38", strength=0)
    return out


def melt_props(w):
    """The small world shrinks into the shell. In the first shot it is already a shell."""
    a, b = F(28.4), F(30.2)
    for o in w.props:
        d = math.hypot(o.location[0], o.location[1]) / 16
        t = s.lerp(a, b - 30, d)
        if o.name.startswith("cloud"):
            t = F(26.6)
        base = tuple(o.scale)
        eased(o, "scale", [(t, base), (t + 28, tuple(0.001 * c for c in base))])
        spans = [(F(3), F(30.4))]
        for a1, b1 in o.get("hide", []):
            x, y = spans.pop()
            spans += [(x, F(a1)), (F(b1), y)]
        if "only" in o:
            spans = [tuple(F(v) for v in o["only"])]
        show(o, *spans)


# --- the train ---
def train():
    cars = []
    for i in range(4):
        c = empty(f"CAR{i}")
        if i == 0:
            put(
                "rod",
                "#23313B",
                c,
                (0.25, 0, 0.52),
                (0.2, 0.2, 0.95),
                (0, rad(90), 0),
                bevel=0.03,
                rough=0.4,
            )
            put("box", "#A33B2A", c, (-0.42, 0, 0.62), (0.5, 0.48, 0.8), bevel=0.04)
            put("box", "#23313B", c, (-0.42, 0, 1.05), (0.62, 0.56, 0.08), bevel=0.03)
            put("rod", "#23313B", c, (0.52, 0, 0.85), (0.07, 0.07, 0.36), bevel=0.02)
            put("rod", "#23313B", c, (0.52, 0, 1.04), (0.12, 0.12, 0.1), bevel=0.02)
            put("ball", "#FFE3A0", c, (0.76, 0, 0.55), 0.09, emit=2.0, clay=0)
            wins = [-0.42]
        else:
            put("box", "#2F5D6B", c, (0, 0, 0.56), (1.42, 0.48, 0.66), bevel=0.05)
            put("box", CREAM, c, (0, 0, 0.93), (1.5, 0.54, 0.1), bevel=0.04)
            wins = [-0.45, 0, 0.45]
        put("box", "#23313B", c, (0, 0, 0.2), (1.35, 0.36, 0.1), bevel=0.03)
        for x in wins:
            for y in (-1, 1):
                put(
                    "box",
                    "#FFD27A",
                    c,
                    (x, 0.235 * y, 0.68),
                    (0.26, 0.05, 0.26),
                    bevel=0.03,
                    emit=1.0,
                    clay=0,
                )
        for x in (-0.45, 0.0, 0.45):
            for y in (-1, 1):
                put(
                    "rod",
                    "#1B2026",
                    c,
                    (x, 0.2 * y, 0.13),
                    (0.13, 0.13, 0.05),
                    (rad(90), 0, 0),
                    bevel=0.02,
                )
        cars.append(c)
    gap = 1.62

    def ground(i, arriving=None):
        def fn(f):
            x = s.train_s(f, arriving) - i * gap
            loc, rot = spot(s.lap(s.arc(1) + x), 0, 0.68, 0.06)
            return {"loc": loc, "rot": rot}

        return fn

    # The short cut: over the head of the runner, straight into the next terrace.
    u = VIADUCT_U
    base, rot = spot(u, 0, 0, 0)

    def bridge(i):
        def fn(f):
            y = -9.5 + 0.17 * (f - F(14.55)) - i * gap
            p = Matrix.Rotation(rot[2], 3, "Z") @ Vector((0, y, 2.5)) + Vector(base)
            return {"loc": p, "rot": (0, 0, rot[2] + rad(90))}

        return fn

    for i, c in enumerate(cars):
        g = [(f, ground(i)(f)) for f in range(F(6), F(10) + 1)]
        g += [(f, bridge(i)(f)) for f in range(F(14.4), F(17) + 1)]
        key(c, "location", [(f, tuple(v["loc"])) for f, v in g])
        # unwrap the heading
        key(c, "rotation_euler", [(f, tuple(v["rot"])) for f, v in g])
        show(c, (F(6), F(7.6)), (F(9), F(10)), (F(14.45), F(17)))
    # steam
    for j in range(16):
        p = put("lump", "#F3EEE4", None, size=0.1)

        def puff(f, j=j):
            per = 64
            age = (f + j * per // 16) % per
            fn = ground(0, f >= F(9)) if f < F(12) else bridge(0)
            v = fn(f - age)
            m = Matrix.Rotation(v["rot"][2], 3, "Z") @ Vector((0.52, 0, 1.1))
            k = 0.09 + 0.24 * (age / per) ** 0.7
            k *= 1 - s.smooth(age / per, 0.7, 1)
            up = Vector((0, 0, 0.018 * age))
            return {"loc": Vector(v["loc"]) + m + up, "scale": (max(k, 0.001),) * 3}

        rows = [
            (f, puff(f))
            for r in ((6, 7.6), (9, 10), (14.45, 17))
            for f in range(F(r[0]), F(r[1]))
        ]
        key(p, "location", [(f, tuple(v["loc"])) for f, v in rows])
        key(p, "scale", [(f, v["scale"]) for f, v in rows])
        show(p, (F(6), F(7.6)), (F(9), F(10)), (F(14.45), F(17)))
    return cars


VIADUCT_U = s.runner_u(F(15.55))


def rails(w):
    n = 110
    for i in range(n):
        e = w.prop(spot_empty("sleeper", 0.52 + 0.55 * i / n, 0, 0.68, 0.02))
        put("box", "#6A4E3B", e, (0, 0, 0.0), (0.1, 0.5, 0.05), bevel=0.01)
    for side in (0.53, 0.83):
        vs = [
            s.at(0.52 + 0.55 * i / 200, -side + o, h)
            for i in range(201)
            for o, h in ((-0.02, 0), (-0.02, 0.08), (0.02, 0.08), (0.02, 0))
        ]
        fs = [
            (4 * i + j, 4 * i + j + 1, 4 * i + j + 5, 4 * i + j + 4)
            for i in range(200)
            for j in range(3)
        ]
        o = add(
            "rail", mesh("rail", vs, fs, smooth=False), m=mat("#8C8F94", 0.3, clay=0)
        )
        show(o, (F(3), F(28.4)))
    v = w.prop(spot_empty("VIADUCT", VIADUCT_U))
    v["only"] = (13, 17)
    stone = "#B79C84"
    put("box", stone, v, (0, -4.2, 2.42), (0.75, 12.2, 0.2), bevel=0.03)
    for y in (-1.35, -4.2, -7.0, -9.8):
        deep = 2.35 if y == -1.35 else 9
        put("box", stone, v, (0, y, 2.35 - deep / 2), (0.55, 0.34, deep), bevel=0.04)
    for i in range(34):
        put(
            "box", "#6A4E3B", v, (0, 1.7 - 0.36 * i, 2.53), (0.5, 0.1, 0.05), bevel=0.01
        )
    put("box", stone, v, (0, 3.0, 3.4), (1.0, 0.7, 2.5), bevel=0.1)


# --- shots ---
def runner_everywhere():
    r = Snail("RUNNER", RED, RAINBOW, s.RUNNER, lid=0.74)
    gone = F(s.GONE)

    def fn(f):
        loc, rot = spot(s.runner_u(f))
        return {"loc": loc, "rot": rot}

    bake(r.root, F(3), gone, fn)
    r.wobble(F(3), gone)
    eased(r.root, "scale", [(gone - 25, (0.5,) * 3), (gone, (0.001,) * 3)])
    r.look(
        [
            (F(7.6) - 1, -38, 0),
            (F(7.6), 38, 0),
            (F(9) - 1, 38, 0),
            (F(9), -38, 0),
        ]
    )
    show(r.root, (F(3), gone))
    return r


def shot_frog():
    fr = frog(1.25)
    f1, f2 = F(3.9), F(4.75)
    u0 = s.lap(s.arc(s.runner_u(f1)) + 3.4)
    a = Vector(spot(u0, 0, 0.42)[0])
    b = Vector(spot(u0, 0.5, 0.5)[0])
    c = Vector(spot(u0, 1.0, 2.0, s.RISE)[0])
    yaw = spot(u0)[1][2]

    def fn(f):
        def hop(p, q, start, dur, h):
            t = min(max((f - start) / dur, 0), 1)
            return p.lerp(q, t) + Vector((0, 0, 4 * h * t * (1 - t))), t

        if f < f2 - 6:
            p, t = hop(a, b, f1, 30, 2.3)
            turn = math.pi + (math.pi) * s.smooth(t)
        else:
            p, t = hop(b, c, f2, 24, 1.3)
            turn = 2 * math.pi + s.lerp(0.9, -0.7, s.smooth(t))
        crouch = max(0, 1 - abs(f - f1 + 5) / 5) + max(0, 1 - abs(f - f2 + 5) / 5)
        air = 0.25 if 0 < t < 1 else 0
        return {
            "loc": p,
            "rot": (0, -0.5 * math.sin(2 * math.pi * t) * (0 < t < 1), yaw + turn),
            "scale": (
                1.25 * (1 + 0.15 * crouch),
                1.25,
                1.25 * (1 - 0.3 * crouch + air),
            ),
        }

    bake(fr, F(3), F(6), fn)
    frog_lids(fr, [(F(3), 0), (f2 + 34, 0), (f2 + 52, 0.95), (F(6), 0.95)])
    show(fr, (F(3), F(6)))
    return u0


def shot_window():
    """Inside a carriage. The runner falls behind the glass."""
    root = empty("COMPARTMENT")

    def fn(f):
        loc, rot = spot(s.lap(s.arc(1) + s.train_s(f) - 4.6), 0, 0.62, 0.2)
        jolt = 0.012 * math.sin(f * 2 * math.pi / 15)
        return {"loc": (loc[0], loc[1], loc[2] + jolt), "rot": rot}

    bake(root, F(7.6), F(9), fn)
    # seen from +y, so -x is on the right
    for x, z, w, h in [
        (0, 1.62, 3, 1.0),
        (0, -0.05, 3, 0.75),
        (-1.16, 0.72, 1.0, 0.82),
        (1.16, 0.72, 1.0, 0.82),
    ]:
        put("box", "#2F5D6B", root, (x, 0, z), (w, 0.06, h), bevel=0.0, emit=0.12)
    for x, z, w, h in [
        (0, 1.13, 1.4, 0.05),
        (0, 0.33, 1.5, 0.06),
        (-0.67, 0.72, 0.05, 0.84),
        (0.67, 0.72, 0.05, 0.84),
    ]:
        put("box", "#9A6A43", root, (x, 0.05, z), (w, 0.1, h), bevel=0.01, emit=0.12)
    for x in (-1, 1):
        for i in range(4):
            put(
                "rod",
                "#C0562F",
                root,
                (x * (0.64 - 0.05 * i), 0.1, 0.74),
                (0.04, 0.035, 0.8 - 0.03 * i),
                bevel=0.01,
                emit=0.15,
            )
    put(
        "rod",
        "#C9A25A",
        root,
        (0, 0.12, 1.17),
        (0.02, 0.02, 1.35),
        (0, rad(90), 0),
        bevel=0,
        emit=0.2,
    )
    fr = frog(0.62)
    fr.parent = root
    fr.location = (-0.28, 0.32, 0.27)
    turns = [(7.6, -15), (7.95, -25), (8.45, -140), (8.6, -150), (8.8, -232), (9, -236)]
    eased(fr, "rotation_euler", [(F(b), (0, 0, rad(y))) for b, y in turns])
    frog_lids(fr, [(F(7.6), 0.2), (F(8.84), 0.2), (F(8.87), 1), (F(8.92), 0.3)])
    lamp = bpy.data.lights.new("lamp", "POINT")
    lamp.color, lamp.shadow_soft_size = rgb("#FFD9A0"), 0.3
    key(lamp, "energy", [(0, 0), (F(7.6), 9), (F(9), 0)], "CONSTANT")
    add("lamp", lamp, root, (0.2, 1.0, 1.1))
    show(root, (F(7.6), F(9)))
    return root


def shot_child():
    a, b = F(10), F(13)
    mum = Snail("BLUE1", BLUE, ["#A9CDD0"], 0.46)
    loc, rot = spot(1, -0.95, 0.5)
    mum.root.location, mum.root.rotation_euler = loc, rot
    mum.wobble(a, b, 0.35)
    mum.look(
        [
            (a, -40, 5),
            (a + 45, -8, 5),
            (a + 90, -8, 0),
            (a + 120, -30, -12),
            (b, -30, -8),
        ]
    )
    mum.blink([a + 62, a + 128, a + 160])
    show(mum.root, (a, b))
    kid = Snail("KID1", "#7DB4B0", ["#E3F0EA"], 0.22)
    run, back, climb = a + 78, a + 104, a + 140

    def fn(f):
        x = 1.15 + 1.35 * s.smooth(f, a + 12, run) - 2.35 * s.smooth(f, back, climb)
        side = 0.12 + 0.62 * s.smooth(f, back + 10, climb)
        yaw = math.pi * s.smooth(f, back - 14, back)
        up = pitch = 0
        if f > climb - 10:
            yaw = math.pi * (1 - s.smooth(f, climb - 10, climb + 4))
            n = max(0, f - climb) / 11
            n = int(n) + s.smooth(n % 1)
            x += 0.3 * n
            side += 0.075 * n
            up = max(0, x - 0.2) * s.RISE / 8 / 0.27
            pitch = rad(34) * s.smooth(n, 0, 1.2)
        hop = 0.05 * abs(math.sin(f * math.pi / 7)) if f < run else 0
        loc, rot = spot(1, x, side, up + hop)
        return {"loc": loc, "rot": (0, -pitch, rot[2] - yaw)}

    bake(kid.root, a, b, fn)
    kid.wobble(a, b, 1.2, 4)
    kid.look(
        [
            (a, -25, 10),
            (run, -10, 10),
            (back - 12, -35, -25),
            (climb, -30, 20),
            (b, -30, 25),
        ]
    )
    kid.blink([a + 40, a + 92])
    show(kid.root, (a, b))


def shot_storm(w, rng):
    a, b = F(13), F(17)
    hit = F(14)
    u = s.lap(s.arc(s.runner_u(hit)) - 1.55)
    loc, rot = spot(u, 0, 0.92)
    t = empty("STRUCK", None, loc, rot)
    tree(t, rng, 2, 1.5)
    keys = [
        (hit + 4, 0),
        (hit + 12, rad(8)),
        (hit + 27, rad(84)),
        (hit + 31, rad(77)),
        (hit + 36, rad(83)),
    ]
    eased(t, "rotation_euler", [(f, (v, 0, rot[2])) for f, v in keys])
    show(t, (F(3), F(17)))
    pts, x, z = [], 0.6, 9.0
    while z > 1.0:
        pts.append((x, 0, z))
        x += rng.uniform(-0.55, 0.5)
        z -= rng.uniform(0.5, 1.0)
    pts.append((0, 0, 0.9))
    cu = bpy.data.curves.new("bolt", "CURVE")
    cu.dimensions, cu.bevel_depth = "3D", 0.055
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (*c, 1)
    bolt = add("bolt", cu, None, loc, rot, m=mat("#FFF6D0", emit=9, clay=0))
    show(bolt, (hit, hit + 3), (hit + 5, hit + 9))
    for i in range(5):
        fl = put(
            "lump",
            ["#F08A2C", "#F6C04A"][i % 2],
            t,
            (rng.uniform(-0.2, 0.2), 0, 1.0 + 0.22 * i),
            0.1,
            emit=2.5,
            clay=0,
        )
        ks = [
            (f, tuple(rng.uniform(0.1, 0.24) for _ in range(3)))
            for f in range(hit + 4, b, 4)
        ]
        key(fl, "scale", [(hit, (0.001,) * 3), *ks])
        show(fl, (hit + 4, b))
    # rain and leaves move with the runner
    air = empty("AIR")
    bake(air, a, b, lambda f: dict(zip(("loc", "rot"), spot(s.runner_u(f, "storm")))))
    for i in range(170):
        x, y, z0 = rng.uniform(-7, 7), rng.uniform(-6, 3.5), rng.uniform(0, 7)
        d = put(
            "rod",
            "#C9D4DC",
            air,
            (x, y, z0),
            (0.007, 0.007, 0.38),
            (0, rad(-14), 0),
            bevel=0,
            clay=0,
            emit=0.25,
        )

        def fall(f, x=x, y=y, z0=z0):
            z = (z0 - 0.42 * f) % 7
            return {"loc": (x + 0.25 * z, y, z - 0.8)}

        bake(d, a, b, fall)
        show(d, (F(13.6), F(15.6)))
    for i in range(36):
        x0, y, z0, p = (
            rng.uniform(-6, 6),
            rng.uniform(-3, 2),
            rng.uniform(0, 4),
            rng.uniform(0, 6),
        )
        d = put(
            "ball",
            rng.choice(["#D9822B", "#C0561F", "#E8B04A"]),
            air,
            (0, 0, 0),
            (0.07, 0.045, 0.008),
        )

        def fly(f, x0=x0, y=y, z0=z0, p=p):
            x = (x0 - 0.11 * f) % 12 - 6
            z = (z0 - 0.02 * f) % 4 + 0.35 * math.sin(f / 9 + p)
            return {"loc": (x, y, z), "rot": (f / 7 + p, f / 11, p)}

        bake(d, a, b, fly)
        show(d, (a, b))
    # the paper rocket of the child
    pr = empty("PAPER", air, scale=0.8)
    paper = "#F6EFE0"
    put("cone", paper, pr, (0.32, 0, 0), (0.12, 0.12, 0.3), (0, rad(90), 0), bevel=0)
    put("rod", paper, pr, (0, 0, 0), (0.12, 0.12, 0.42), (0, rad(90), 0), bevel=0)
    put("rod", BLUE, pr, (0.05, 0, 0), (0.125, 0.125, 0.07), (0, rad(90), 0), bevel=0)
    for r in range(3):
        put(
            "box",
            BLUE,
            pr,
            (-0.18, 0.15 * math.cos(r * 2.09), 0.15 * math.sin(r * 2.09)),
            (
                0.16,
                0.03 + 0.12 * abs(math.cos(r * 2.09)),
                0.03 + 0.12 * abs(math.sin(r * 2.09)),
            ),
            bevel=0,
        )
    c0 = F(15.7)

    def paper_path(f):
        t = (f - c0) / (F(17) - c0)
        p = (
            s.lerp(-5, 3.4, s.smooth(t, 0, 0.75)) + 3 * max(0, t - 0.7),
            -0.75 + 0.5 * t,
            1.0 + 0.45 * math.sin(t * 7) + 3.2 * max(0, t - 0.7),
        )
        return {
            "loc": p,
            "rot": (
                0.3 * math.sin(f / 6),
                -0.35 * math.cos(t * 7) - 0.6 * s.smooth(t, 0.65, 0.9),
                0,
            ),
        }

    bake(pr, c0, b, paper_path)
    show(pr, (c0, b))


def ride_frog():
    """The frog sits on the last carriage when the train takes the short cut."""
    fr = frog(1.45)
    fr.parent = bpy.data.objects["CAR2"]
    fr.location, fr.rotation_euler = (0, 0, 0.97), (0, 0, rad(-130))
    show(fr, (F(14.45), F(17)))


def shot_eye(runner, windows):
    a, b, out = F(17), F(19), F(18.35)
    win = windows[2][0]
    old = Snail("OLD", "#6F8C94", ["#93A9AD"], 0.2)
    old.root.parent = win
    old.root.location, old.root.rotation_euler = (-0.12, -0.13, -0.29), (0, 0, 0)
    old.look([(a, -60, -5), (out, -10, -5)])
    old.blink([out - 60, out - 22])
    show(old.root, (a, out + 14))
    # the home in the pupil, stuck to the round eye
    g = runner.gaze[0]
    n = 6
    vs, fs = [], []
    for i in range(n + 1):
        for j in range(n + 1):
            y, z = (i / n - 0.5) * 0.12, (j / n - 0.5) * 0.12
            x = (
                0.246
                + 0.1 * math.sqrt(max(0.0, 1 - (y / 0.165) ** 2 - (z / 0.165) ** 2))
                + 0.004
            )
            vs.append((x, y, z))
    for i in range(n):
        for j in range(n):
            if i in (3,) or j in (3,):
                continue
            k = i * (n + 1) + j
            fs.append((k, k + n + 1, k + n + 2, k + 1))
    gl = add("reflection", mesh("reflection", vs, fs), g, (0, 0, 0))
    lit(
        gl,
        "win_eye",
        keys=[(1, 1), (out, 1), (out + 6, 0.25), (out + 9, 0.6), (out + 22, 0)],
        strength=1.3,
    )
    swing = empty("swing", g)
    gl.parent = swing
    eased(
        swing, "rotation_euler", [(a, (0, rad(2), rad(-15))), (b, (0, rad(2), rad(13)))]
    )
    show(gl, (a, out + 20))


def shot_winter(rng):
    a, b = F(19), F(23)
    crash = F(21.55)
    ball = empty("SNOWBALL")
    put("lump", "#F2F4F5", ball)
    for i in range(14):
        v = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
        put(
            "lump",
            rng.choice(["#8C9AA6", "#6A5648", "#C7D0D6"]),
            ball,
            v * 0.93,
            rng.uniform(0.08, 0.17),
        )

    def fn(f):
        r = s.lerp(0.22, 0.98, s.smooth(f, a, crash - 10))
        gap = s.lerp(3.6, 2.3, s.smooth(f, a, crash))
        loc, rot = spot(s.runner_u(f, "winter"), -gap, 0.1, r * 0.95)
        return {"loc": loc, "rot": (0, (f - a) * 0.13, rot[2]), "scale": (r,) * 3}

    bake(ball, a, crash, fn)
    show(ball, (a, crash))
    c = fn(crash)["loc"]
    for i in range(46):
        p = put("lump", "#F2F4F5", None, c, 0.1)
        v = Vector(
            (rng.gauss(0, 0.045), rng.gauss(-0.01, 0.045), rng.uniform(0.02, 0.13))
        )
        r, floor = rng.uniform(0.07, 0.3), s.height(3)
        o = Vector(
            (rng.uniform(-0.6, 0.6), rng.uniform(-0.4, 0.4), rng.uniform(-0.5, 0.6))
        )

        def burst(f, v=v, r=r, o=o):
            t = min(f - crash, 60)
            q = Vector(c) + o + v * t + Vector((0, 0, -0.0055 * t * t))
            q.z = max(q.z, floor + r * 0.35)
            return {"loc": q}

        p.scale = (r, r, r * 0.8)
        bake(p, crash, b, burst)
        show(p, (crash, b))
    # the empty shell
    loc, rot = spot(3, 0.35, 0.66)
    e = empty("EMPTY_SHELL", None, loc, (rot[0], rad(9), rot[2]), 0.44)
    kit.small_shell(e, "#5E7E88", ["#9FB4BA"], (0, 0, 0.93), 1.0)
    put("lump", "#F4F6F7", e, (0, 0, 1.78), (0.62, 0.42, 0.2))
    put("lump", "#F4F6F7", e, (0.1, 0, -0.02), (1.5, 0.95, 0.24))
    show(e, (F(6), F(28.6)))
    snow = empty("SNOW")
    bake(
        snow,
        a,
        b,
        lambda f: dict(zip(("loc", "rot"), spot(min(s.runner_u(f, "winter"), 3.02)))),
    )
    for i in range(190):
        x, y, z0, p = (
            rng.uniform(-7, 7),
            rng.uniform(-6, 3),
            rng.uniform(0, 7),
            rng.uniform(0, 6),
        )
        d = put(
            "ball",
            "#FFFFFF",
            snow,
            (0, 0, 0),
            rng.uniform(0.018, 0.045),
            clay=0,
            emit=0.3,
        )

        def fall(f, x=x, y=y, z0=z0, p=p):
            return {
                "loc": (x + 0.3 * math.sin(f / 23 + p), y, (z0 - 0.035 * f) % 7 - 0.8)
            }

        bake(d, a, b, fall)
        show(d, (a, b))


ROCKET = (-0.45, 0.35, 11.95)


def shot_summit(w):
    a, b, go = F(23), F(26), F(26.2)
    pad = w.prop(empty("PAD", None, (0, 0, 11.45)))
    put("rod", "#9FA6B0", pad, (0, 0, 0), (2.35, 2.35, 0.7), bevel=0.05)
    put("rod", kit.WALL[3], pad, (0, 0, -1.6), (2.3, 2.3, 2.8), bevel=0.02)
    put("rod", "#E9EBEC", pad, (0, 0, 0.36), (2.25, 2.25, 0.08), bevel=0.02)
    rk = empty("ROCKET", None, ROCKET, scale=1.4)
    hull = "#F1E8D4"
    put(
        "rod",
        hull,
        rk,
        (0, 0, 0.95),
        (0.42, 0.42, 1.2),
        bevel=0.08,
        rough=0.4,
        coat=0.3,
    )
    put("ball", RED, rk, (0, 0, 1.52), (0.415, 0.415, 0.75), rough=0.4, coat=0.3)
    put("rod", BLUE, rk, (0, 0, 0.9), (0.43, 0.43, 0.14), bevel=0.04)
    put("rod", "#3A3F4A", rk, (0, 0, 0.26), (0.26, 0.26, 0.24), bevel=0.05)
    for i in range(3):
        f = empty("fin", rk, rot=(0, 0, rad(30 + 120 * i)))
        put(
            "box",
            BLUE,
            f,
            (0.5, 0, 0.32),
            (0.32, 0.07, 0.62),
            (0, rad(18), 0),
            bevel=0.1,
        )
    hatch = empty("hatch", rk, rot=(0, 0, rad(-12)))
    put("ball", "#C9A25A", hatch, (0.36, 0, 1.3), (0.12, 0.2, 0.2), rough=0.3)
    put(
        "ball",
        "#2A3350",
        hatch,
        (0.41, 0, 1.3),
        (0.1, 0.15, 0.15),
        rough=0.1,
        coat=0.8,
        clay=0,
    )
    put("box", "#C9A25A", hatch, (0.38, 0, 0.42), (0.14, 0.6, 0.76), bevel=0.05)
    put(
        "box",
        "#FFB54A",
        hatch,
        (0.41, 0, 0.42),
        (0.12, 0.48, 0.64),
        bevel=0.04,
        emit=1.3,
        clay=0,
    )
    door = put("box", "#E4D9C2", hatch, (0.45, 0, 0.42), (0.1, 0.5, 0.66), bevel=0.05)
    shut = F(25.72)
    eased(door, "location", [(shut, (0.45, 0.56, 0.42)), (shut + 11, (0.45, 0, 0.42))])
    fire = empty("fire", rk, (0, 0, 0.12))
    put(
        "cone",
        "#F6A63A",
        fire,
        (0, 0, -0.45),
        (0.2, 0.2, 0.9),
        (math.pi, 0, 0),
        bevel=0,
        emit=4,
        clay=0,
    )
    put(
        "cone",
        "#FFF0B8",
        fire,
        (0, 0, -0.25),
        (0.11, 0.11, 0.55),
        (math.pi, 0, 0),
        bevel=0,
        emit=7,
        clay=0,
    )
    key(
        fire,
        "scale",
        [(f, (1, 1, 1 + 0.35 * math.sin(f * 2.1))) for f in range(go, F(28.5))],
    )
    show(rk, (F(3), F(28.4)))
    show(fire, (go, F(28.4)))

    def fly(f):
        t = max(0, f - go - 6)
        shake = 0.012 * math.sin(f * 2.5) if go - 14 < f < go + 40 else 0
        z = 0.0042 * t * t
        return {
            "loc": (
                ROCKET[0] + shake + 0.00052 * t * t,
                ROCKET[1] - 0.00022 * t * t,
                ROCKET[2] + z,
            ),
            "rot": (
                0.05 * s.smooth(t, 0, 80),
                0.13 * s.smooth(t, 0, 80),
                0.6 * s.smooth(t, 0, 120),
            ),
        }

    bake(rk, b - 5, F(28.5), fly)
    rng = random.Random(5)
    for i in range(34):
        p = put("lump", "#EFEDEA", None, ROCKET, 0.1)
        t0 = go - 6 + i * 2
        ang, sp = rng.uniform(0, 6.28), rng.uniform(0.02, 0.045)

        def smoke(f, t0=t0, ang=ang, sp=sp):
            t = min(max(0, f - t0), 90)
            k = 0.05 + 0.4 * s.smooth(t, 0, 25) * (1 - s.smooth(t, 45, 90))
            z = fly(t0)["loc"][2]
            q = (
                ROCKET[0] + math.cos(ang) * sp * t,
                ROCKET[1] + math.sin(ang) * sp * t,
                z + 0.004 * t,
            )
            return {"loc": q, "scale": (k if f >= t0 and t < 90 else 0.001,) * 3}

        bake(p, go - 8, F(28.4), smoke)
        show(p, (go - 6, F(28.4)))

    kid = Snail("KID", BLUE, ["#CFE3E2"], 0.5)
    turn = F(25.0)

    def fn(f):
        # wait at the edge above the father, then to the rocket
        e, t = s.smooth(f, a - 20, a + 34), s.smooth(f, turn + 14, F(25.66))
        x, y = (
            s.lerp(s.lerp(0.95, 1.3, e), 0.12, t),
            s.lerp(s.lerp(-1.3, -0.35, e), 0.22, t),
        )
        yaw = rad(s.lerp(75, 38, e)) + rad(134) * s.smooth(f, turn - 10, turn + 24)
        k = 0.5 * (1 - s.smooth(f, F(25.5), F(25.7)))
        return {
            "loc": (x, y, 11.86 + 0.1 * t),
            "rot": (0, 0, yaw),
            "scale": (max(k, 0.001),) * 3,
        }

    bake(kid.root, a, b, fn)
    kid.wobble(
        a,
        b,
        0.6,
        nod=lambda f: rad(38)
        * (s.smooth(f, a + 18, a + 44) - s.smooth(f, turn - 22, turn + 2)),
    )
    kid.look(
        [
            (a, -25, 10),
            (a + 20, -25, 0),
            (a + 42, -42, -30),
            (turn - 34, 5, -30),
            (turn - 8, 0, 0),
            (b, 0, 10),
        ]
    )
    kid.blink([a + 30, a + 84, turn - 18])
    show(kid.root, (a, F(25.7)))


# --- the giant: the small world is its shell ---
GIANT_ROOT = Vector((0, -1.15 * s.SHELL_R, 0))


def set_x(f):
    return -s.GIANT * s.giant_x(f)


def giant_world(rng):
    g = Snail("GIANT", RED, RAINBOW, s.SHELL_R, lid=0.74, shell=False)
    g.root.rotation_euler = (rad(-90), 0, 0)
    g.root.location = GIANT_ROOT
    g.look([(1, -38, 0)])
    g.wobble(1, F(3), 1)
    # In the finale the body grows from under the shell.
    ks = dict()
    for f in range(F(28.8), FOREVER + 1):
        ks[f] = f
    b0, b1 = F(29.0), F(30.9)

    def body(f):
        w = math.sin(2 * math.pi * f / BEAT)
        k = s.lerp(0.34, 1, s.smooth(f, b0, b1)) if f > F(3) else 1
        c = Vector((0, 0, 1.15)) * (1 - k)
        return {"loc": c, "scale": (k * (1 + 0.035 * w), k, k * (1 - 0.03 * w))}

    def head(f):
        a = 2 * math.pi * f / (2 * BEAT)
        return {
            "rot": (
                0.05 * math.sin(a),
                0.07 * math.sin(a * 2 - 0.9),
                0.05 * math.cos(a),
            )
        }

    for o, fn in ((g.body, body), (g.head, head)):
        rows = [(f, fn(f)) for f in [*range(1, F(3) + 1), *ks]]
        for n, path in (
            ("loc", "location"),
            ("rot", "rotation_euler"),
            ("scale", "scale"),
        ):
            if n in rows[0][1]:
                key(o, path, [(f, tuple(v[n])) for f, v in rows])
    show(g.root, (1, F(3)), (F(28.8), FOREVER))

    st = empty("GIANT_HOME", rot=(rad(-90), 0, 0), scale=s.GIANT)
    rows = [*range(1, F(3) + 1), *range(F(28.5), FOREVER + 1)]

    def ground_y(f):
        """In the finale the ground rises into the picture."""
        hidden = 1 - s.smooth(f, F(28.5), F(29.5)) if f > F(3) else 0
        return GIANT_ROOT.y - 26 * hidden

    key(st, "location", [(f, (set_x(f), ground_y(f), 0)) for f in rows])
    vs, fs, nx, ny = [], [], 120, 60
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = -40 + 80 * i / nx, -10 + 45 * j / ny
            z = -0.02 - max(0, abs(y) - 1.3) ** 2 / 60
            z += 0.5 * s.smooth(y, 3, 9) * kit.noise.noise(Vector((x, y, 0)) * 0.22)
            vs.append((x, y, z))
    for i in range(nx):
        for j in range(ny):
            k = i * (ny + 1) + j
            fs.append((k, k + ny + 1, k + ny + 2, k + 1))
    add("meadow", mesh("meadow", vs, fs), st, m=mat(kit.GROUND[0], 0.85, clay=0.2))
    # road with bands; behind the giant it is a rainbow
    vs, fs, cols = [], [], []
    for j, c in enumerate(RAINBOW):
        y0, y1 = -0.45 + 0.9 * j / 7, -0.45 + 0.9 * (j + 1) / 7
        k = len(vs)
        vs += [(-40, y0, 0.012), (40, y0, 0.012), (40, y1, 0.012), (-40, y1, 0.012)]
        fs.append((k, k + 1, k + 2, k + 3))
        cols += [rgb(c)] * 4
    me = mesh("giant_road", vs, fs, cols, smooth=False)
    m = mat(None, 0.45, attr=True, clay=0.04, coat=0.25).copy()
    me.materials.append(m)
    n, ln = m.node_tree.nodes, m.node_tree.links
    geo, sep, cmp, mix = (
        n.new(t)
        for t in (
            "ShaderNodeNewGeometry",
            "ShaderNodeSeparateXYZ",
            "ShaderNodeMath",
            "ShaderNodeMix",
        )
    )
    cmp.operation, mix.data_type = "LESS_THAN", "RGBA"
    cmp.inputs[1].default_value = -4
    ln.new(geo.outputs["Position"], sep.inputs[0])
    ln.new(sep.outputs[0], cmp.inputs[0])
    ln.new(cmp.outputs[0], mix.inputs[0])
    mix.inputs[6].default_value = rgba("#CDBB98")
    col = next(x for x in n if x.type == "VERTEX_COLOR")
    ln.new(col.outputs[0], mix.inputs[7])
    ln.new(mix.outputs[2], n["Principled BSDF"].inputs["Base Color"])
    add("giant_road", me, st)
    h = empty("house", st, (0.0, 2.3, 0))
    _, gl = house(h, 0)
    lit(gl, "win_g")
    for i in range(8):
        k = s.RISE * (i + 1) / 8
        put(
            "box",
            "#574650",
            st,
            (1.75 + 0.27 * i, 2.7, k / 2 - 0.03),
            (0.3, 0.7, k - 0.06),
            bevel=0.02,
        )
        put(
            "box",
            "#F3E6C8",
            st,
            (1.75 + 0.27 * i, 2.67, k - 0.03),
            (0.27, 0.74, 0.08),
            bevel=0.02,
        )
    put("lump", kit.WALL[0], st, (5.1, 4.2, 0.4), (3.2, 1.9, 2.0))
    for x, y, k in [
        (-3.4, 2.6, 1.2),
        (-5.6, 3.6, 1.5),
        (4.4, 1.9, 1.05),
        (7.6, 2.6, 1.3),
        (-8.6, 2.4, 1.1),
        (10.5, 3.4, 1.4),
        (-12, 3.5, 1.4),
        (-15.5, 2.5, 1.2),
        (14, 2.4, 1.1),
    ]:
        tree(empty("tree", st, (x, y, 0)), rng, 0, k)
    for i in range(46):
        x, y = rng.uniform(-16, 14), rng.choice([-0.8, -1.1, 1.5, 1.7])
        put("rod", "#5F7F3C", st, (x, y, 0.1), (0.012, 0.012, 0.22), bevel=0)
        put(
            "lump",
            rng.choice(["#F4EBD6", "#E8C25A", "#D98C8C"]),
            st,
            (x, y, 0.23),
            0.055,
        )
    blue = Snail("BLUE0", BLUE, ["#A9CDD0"], 0.46)
    blue.root.parent = st
    blue.root.location = (1.2, 1.12, 0)
    blue.wobble(1, F(3), 0.35)
    rows = [*range(1, F(3) + 1), *range(F(29), FOREVER + 1)]
    key(
        blue.body,
        "scale",
        [
            (
                f,
                (
                    1 + 0.012 * math.sin(2 * math.pi * f / BEAT),
                    1,
                    1 - 0.01 * math.sin(2 * math.pi * f / BEAT),
                ),
            )
            for f in rows
        ],
    )
    look = [
        (-40, -160, 5),
        (0, -150, 8),
        (34, -80, 12),
        (75, -18, 6),
        (130, -12, 2),
        (158, -60, -14),
        (180, -60, -14),
    ]
    blue.look(
        [
            (F(29), -160, 5),
            *((f + s.END, y, p) for f, y, p in look if f <= 40),
            *((f, y, p) for f, y, p in look if f >= -1),
        ]
    )
    blue.blink([105, 150])
    show(st, (1, F(3)), (F(28.5), FOREVER))
    return st


# --- cameras ---
def look_at(pos, target):
    return (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_matrix()


def near_runner(name, ahead, out, up, aim=(0.2, 0.0, 0.75)):
    """Camera next to the runner. Each value is a number or [(bar, value)]."""

    def val(v, bar):
        return s.track(v, bar) if isinstance(v, list) else v

    def fn(f):
        bar = (f - 1) / s.BAR
        u = s.runner_u(f, name)
        p = spot(u, val(ahead, bar), -val(out, bar), val(up, bar))[0]
        t = spot(u, val(aim[0], bar), -val(aim[1], bar), val(aim[2], bar))[0]
        return p, look_at(p, t), (Vector(t) - Vector(p)).length

    return fn


def finale_pose(f):
    """One move from the summit to the giant. The end is the first picture of the clip."""
    bar = (f - 1) / s.BAR
    d = math.exp(
        s.track(
            [
                (26, math.log(11)),
                (28, math.log(64)),
                (28.7, math.log(66)),
                (31.4, math.log(GIANT_D)),
            ],
            bar,
        )
    )
    tgt = s.track(
        [(26, (0.2, 0, 12.6)), (28, (0, 0, 4)), (28.7, (0, 0, 4)), (31.4, GIANT_T)], bar
    )
    a = s.track([(26, 66.0), (27.3, 36.0), (28.2, 0.0), (29, 0.0), (31.4, -7.0)], bar)
    y = s.track([(26, 0.0), (29.2, 0.0), (31.4, 16.0)], bar)
    m = Matrix.Rotation(rad(y), 3, "Y") @ Matrix.Rotation(rad(a), 3, "X")
    return Vector(tgt) + m @ Vector((0, 0, d)), m, d


GIANT_D = 6.8 * s.GIANT
GIANT_T = (1.95 * s.GIANT, GIANT_ROOT.y + 1.15 * s.GIANT, 0.0)


def terrace_pose(f):
    """Starts as the end of the finale, then stays with the one who waits."""
    k = s.GIANT
    x0, v = GIANT_T[0] / k + s.giant_x(1), s.SPEED
    n, x1 = 78, 1.35
    t = min((f - 1) / n, 1)
    h = (
        (2 * t**3 - 3 * t * t + 1) * x0
        + (t**3 - 2 * t * t + t) * v * n
        + (3 * t * t - 2 * t**3) * x1
    )
    e = s.smooth(f, 1, 120)
    e2 = s.smooth(f, 60, 180)
    local = Vector((h, s.lerp(0, 1.0, e), s.lerp(1.15, 0.72, e)))
    m = Matrix.Rotation(rad(s.lerp(16, 24, e)), 3, "Y") @ Matrix.Rotation(
        rad(-7), 3, "X"
    )
    d = s.lerp(6.8, 4.0, e) - 0.5 * e2
    tgt = Vector((local.x * k + set_x(f), GIANT_ROOT.y + local.z * k, -local.y * k))
    return tgt + m @ Vector((0, 0, d * k)), m, d * k


def cameras(sc):
    def fixed(u, pos, aim, push=(0, 0, 0)):
        def fn(f, a=None):
            t = s.smooth((f - fn.span[0]) / (fn.span[1] - fn.span[0]))
            p = spot(u, *(q + t * r for q, r in zip(pos, push)))[0]
            t = spot(u, *aim)[0]
            return p, look_at(p, t), (Vector(t) - Vector(p)).length

        return fn

    def window(f):
        car = s.lap(s.arc(1) + s.train_s(f) - 4.6)
        jolt = 0.006 * math.sin(f * 2 * math.pi / 15 + 1)
        p, t = spot(car, 0.12, 2.0, 1.0 + jolt)[0], spot(car, 0.0, 0.0, 0.9)[0]
        return p, look_at(p, t), 1.7

    def winter(f):
        bar = (f - 1) / s.BAR
        u = s.runner_u(f, "winter")
        t = s.smooth(bar, 21.2, 22.3)
        out = s.lerp(4.6, 5.0, s.smooth(bar, 19, 21))
        p = Vector(spot(u, 2.6, -out, 1.6)[0])
        p = p.lerp(
            Vector(spot(3, 1.3, -s.lerp(4.6, 3.4, s.smooth(bar, 21.8, 23)), 1.2)[0]), t
        )
        q = Vector(spot(u, -0.7, 0.1, 0.85)[0]).lerp(
            Vector(spot(3, 0.3, 0.6, 0.6)[0]), t
        )
        return p, look_at(p, q), (q - p).length

    def summit(f):
        bar = (f - 1) / s.BAR
        p = Vector(
            s.track(
                [
                    (23, (9.5, 0.6, 13.6)),
                    (23.55, (15.0, 3.2, 13.0)),
                    (24.75, (15.0, 4.2, 13.0)),
                    (25.5, (8.6, 1.0, 13.4)),
                ],
                bar,
            )
        )
        q = Vector(
            s.track(
                [
                    (23, (0.6, -0.2, 12.7)),
                    (23.55, (3.0, 0.8, 9.75)),
                    (24.75, (3.0, 1.5, 9.75)),
                    (25.5, (0.0, 0.2, 13.1)),
                ],
                bar,
            )
        )
        return p, look_at(p, q), (Vector((1.4, -0.4, 12.3)) - p).length

    shots = {
        "terrace": (terrace_pose, 35, 0),
        "frog": (
            near_runner(
                "frog",
                [(3, 4.6), (6, 2.6)],
                [(3, 3.4), (6, 4.2)],
                [(3, 1.0), (6, 1.7)],
                (
                    [(3, 0.4), (4.4, 0.2), (6, -0.7)],
                    0,
                    [(3, 0.8), (4.6, 1.2), (6, 1.0)],
                ),
            ),
            30,
            2.8,
        ),
        "train": (
            near_runner(
                "train",
                [(6, 5.2), (7.6, 3.4)],
                [(6, 3.2), (7.6, 4.4)],
                [(6, 1.1), (7.6, 1.7)],
                (0, 0.1, 0.8),
            ),
            30,
            2.8,
        ),
        "window": (window, 33, 0),
        "station": (fixed(1, (1.6, -5.6, 1.9), (-0.1, 0.2, 1.0), (0.3, 0.3, 0)), 30, 4),
        "child": (
            fixed(1, (2.4, -4.9, 1.4), (0.75, 0.4, 0.75), (0.2, 0.7, -0.1)),
            34,
            2.8,
        ),
        "storm": (
            near_runner(
                "storm",
                [(13, 4.4), (14.4, 3.0), (15.6, 4.4), (17, 2.2)],
                [(13, 4.0), (14.4, 5.2), (15.6, 5.4), (17, 4.2)],
                [(13, 1.1), (14.4, 1.7), (15.6, 0.9), (17, 1.3)],
                (
                    -0.1,
                    0,
                    [(13, 0.8), (14.4, 1.0), (15.5, 1.95), (16.1, 1.9), (17, 0.95)],
                ),
            ),
            28,
            4,
        ),
        "eye": (
            near_runner(
                "eye",
                [(17, 2.7), (19, 2.35)],
                [(17, 2.0), (19, 1.65)],
                [(17, 1.45), (19, 1.4)],
                (0.92, 0.05, 1.25),
            ),
            58,
            8,
        ),
        "winter": (winter, 32, 4),
        "summit": (summit, 35, 9),
        "finale": (finale_pose, 35, 0),
    }
    for name, (fn, lens, stop) in shots.items():
        a, b = F(s.SHOTS[name][0]), F(s.SHOTS[name][1])
        fn.span = (a, b)
        cd = bpy.data.cameras.new(name)
        cd.lens, cd.clip_start, cd.clip_end = lens, 0.05, 6000
        cam = add("cam_" + name, cd)
        cam.rotation_mode = "QUATERNION"
        rows, prev = [], None
        for f in range(a, b + (2 if name == "finale" else 1)):
            p, m, dist = fn(f)
            q = m.to_quaternion()
            if prev and prev.dot(q) < 0:
                q.negate()
            prev = q
            rows.append((f, tuple(p), tuple(q), dist))
        key(cam, "location", [(f, p) for f, p, _, _ in rows])
        key(cam, "rotation_quaternion", [(f, q) for f, _, q, _ in rows])
        if stop:
            cd.dof.use_dof = True
            cd.dof.aperture_fstop = stop / 10
            key(cd, "dof.focus_distance", [(f, d) for f, _, _, d in rows])
        sc.timeline_markers.new(name, frame=a).camera = cam
        if a == 1:
            sc.camera = cam


# --- light and air ---
SKY = {
    "terrace": "#DDD6C3",
    "frog": "#DDD6C3",
    "train": "#E6C98F",
    "window": "#E6C98F",
    "station": "#E6C98F",
    "child": "#E9C487",
    "storm": "#8B7F86",
    "eye": "#C08F6E",
    "winter": "#93A3B2",
    "summit": "#5E6E8C",
}
SUN = {  # colour, energy
    "terrace": ("#FFF1D6", 3.0),
    "frog": ("#FFF1D6", 3.0),
    "train": ("#FFE2A8", 3.4),
    "window": ("#FFE2A8", 3.2),
    "station": ("#FFE2A8", 3.4),
    "child": ("#FFD690", 3.4),
    "storm": ("#D5CBD8", 1.6),
    "eye": ("#FFC08A", 2.8),
    "winter": ("#DCE8FF", 2.3),
    "summit": ("#D4DFFF", 2.4),
}


def light(sc):
    world = bpy.data.worlds.new("sky")
    sc.world = world
    world.use_nodes = True
    bgn = world.node_tree.nodes["Background"]
    fog = bpy.data.node_groups["fog"]
    sky, sun_c, energy, near, far, amb = [], [], [], [], [], []
    sun = bpy.data.lights.new("sun", "SUN")
    sun.angle = rad(5)
    so = add("SUN", sun)
    so.rotation_mode = "QUATERNION"
    dirs = []

    def aim(d):
        return Vector(d).normalized().to_track_quat("Z", "Y")

    for name, (a, b) in s.SHOTS.items():
        if name == "finale":
            continue
        for f in (F(a), F(b) - 1):
            sky.append((f, rgba(SKY[name])))
            sun_c.append((f, rgb(SUN[name][0])))
            energy.append((f, SUN[name][1]))
            near.append((f, 270 if name == "terrace" else 9))
            far.append((f, 900 if name == "terrace" else 48))
            amb.append((f, 0.85))
            if name == "terrace":
                d = (-0.35, 0.75, 0.62)
            else:
                u = (
                    5 - 0.02
                    if name == "summit"
                    else s.runner_u((F(a) + F(b)) // 2, name)
                )
                m = Matrix.Rotation(s.angle(u) + math.pi / 2, 3, "Z")
                side = -1 if name in ("storm", "winter") else 1
                d = m @ Vector((0.55 * side, -0.6, 0.75))
            dirs.append((f, aim(d)))
    # lightning
    hit = F(14)
    base = SKY["storm"]
    sky += [
        (hit - 1, rgba(base)),
        (hit, rgba("#EFEAF6")),
        (hit + 2, rgba("#C9C2D2")),
        (hit + 5, rgba("#EFEAF6")),
        (hit + 14, rgba(base)),
    ]
    energy += [(hit - 1, 1.6), (hit, 6), (hit + 2, 2), (hit + 5, 5), (hit + 14, 1.6)]
    # finale: the dusk of the small world is the spring morning of the large one
    f0 = F(26)
    sky += [
        (f0, rgba(SKY["summit"])),
        (F(28.2), rgba("#7E8AA0")),
        (F(30.6), rgba(SKY["terrace"])),
        (FOREVER, rgba(SKY["terrace"])),
    ]
    sun_c += [
        (f0, rgb("#D4DFFF")),
        (F(28.2), rgb("#EAE8F0")),
        (F(30.6), rgb("#FFF1D6")),
        (FOREVER, rgb("#FFF1D6")),
    ]
    energy += [(f0, 2.4), (F(30), 3.0), (FOREVER, 3.0)]
    near += [
        (f0, 30),
        (F(28), 80),
        (F(29), 90),
        (F(30.3), 170),
        (F(31.3), 270),
        (FOREVER, 270),
    ]
    far += [
        (f0, 90),
        (F(28), 118),
        (F(29), 135),
        (F(30.3), 340),
        (F(31.3), 900),
        (FOREVER, 900),
    ]
    amb += [(FOREVER, 0.85)]
    d0, d1 = dirs[-1][1], aim((-0.35, 0.75, 0.62))
    dirs += [
        (f, d0.slerp(d1, s.smooth(f, F(26.4), F(28.6)))) for f in range(f0, F(28.7), 4)
    ]
    dirs.append((FOREVER, d1))
    key(world.node_tree, bgn.inputs[0].path_from_id("default_value"), sky)
    key(world.node_tree, bgn.inputs[1].path_from_id("default_value"), [(1, 1.0)])
    em, rg = fog.nodes["sky"], fog.nodes["range"]
    key(fog, em.inputs[0].path_from_id("default_value"), sky)
    key(fog, rg.inputs["From Min"].path_from_id("default_value"), near)
    key(fog, rg.inputs["From Max"].path_from_id("default_value"), far)
    key(sun, "color", sun_c)
    key(sun, "energy", energy)
    prev, rows = None, []
    for f, q in sorted(dirs, key=lambda r: r[0]):
        if prev and prev.dot(q) < 0:
            q = -q
        prev = q
        rows.append((f, tuple(q)))
    key(so, "rotation_quaternion", rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grey", action="store_true", help="animatic in plain clay")
    ap.add_argument("--scale", type=int, default=100)
    ap.add_argument("--samples", type=int, default=16)
    a = ap.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.frame_start, sc.frame_end = 1, s.END
    sc.render.fps = s.FPS
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = a.scale
    sc.view_settings.view_transform = "Standard"
    sc.eevee.taa_render_samples = a.samples
    rng = random.Random(7)
    kit.make_fog()
    w = World()
    hill(w)
    scenery(w, rng)
    clouds(w, rng)
    windows = homes(w)
    rails(w)
    runner = runner_everywhere()
    shot_frog()
    train()
    shot_window()
    shot_child()
    shot_storm(w, rng)
    ride_frog()
    shot_winter(rng)
    shot_summit(w)
    melt_props(w)
    shot_eye(runner, windows)
    giant_world(rng)
    cameras(sc)
    light(sc)
    if a.grey:
        sc.view_layers[0].material_override = bpy.data.materials.new("grey")
    text = bpy.data.texts.new("tekst")
    text.write(LYRICS)
    out = HERE / "out"
    sc.render.filepath = str(out / "frames" / "f_####")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "slimak3d.blend"))
    print("OBJECTS", len(bpy.data.objects))


main()
