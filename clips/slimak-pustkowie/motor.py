# ABOUTME: Common parts of the motorcycles in the wasteland clip: wheels, frame, engine, rider.
# ABOUTME: Also their motion. A machine points to local +x and its viewer's side is -y.
import bpy
import numpy as np

import forma as f
import jazda
import kit as k
import ruch as r

WHEEL = 1.15
BACK, AHEAD = (-1.9, 0, WHEEL), (2.25, 0, WHEEL)


def stage(name, start=(0, 0, 0)):
    """name_frame follows the road; name_machine moves on the springs."""
    frame = k.empty(f"{name}_frame", loc=start, rot=(0, 0, jazda.HEADING))
    return frame, k.empty(f"{name}_machine", frame)


def wheel(name, parent, loc, rubber, metal, radius=WHEEL, wide=1.5, spokes=30):
    """Wire wheel. It turns round the local y axis of its empty."""
    root = k.empty(f"{name}_root", parent, loc)
    thick = radius * 0.15
    middle = radius - thick * 1.09
    knobs = 26

    def tread(s, t):
        block = np.sin(s * knobs / middle + 1.3 * np.sign(np.sin(t))) > -0.2
        return 0.09 * block * (np.cos(t) > 0.3)

    tyre = f.tube(
        f.ring(middle, middle, thick, n=61),
        steps=520,
        sides=32,
        wide=wide,
        relief=tread,
        hint=(1, 0, 0),
        closed=True,
    )
    k.add(name, tyre, rubber, root)
    inner = middle - thick
    wires = [
        f.tube(
            f.ring(inner, inner, 0.05, n=61),
            sides=12,
            wide=3,
            closed=True,
            hint=(1, 0, 0),
        )
    ]
    for i in range(spokes):
        a = r.TAU * i / spokes
        b = a + (0.35 if i % 2 else -0.35)
        side = 0.16 * (1 if i % 4 < 2 else -1)
        near = (0.17 * np.cos(b), side, 0.17 * np.sin(b), 0.013)
        far = (inner * np.cos(a), 0, inner * np.sin(a), 0.011)
        wires.append(f.tube([near, far], steps=2, sides=6))
    k.add(f"{name}_wires", f.gather(wires), metal, root)
    w = 0.3
    hub = [(-w, 0), (-w, 0.12), (-0.2, 0.2), (-0.14, 0.27), (0, 0.17), (0.14, 0.27)]
    hub += [(0.2, 0.2), (w, 0.12), (w, 0)]
    k.add(f"{name}_hub", f.lathe(hub, steps=70, sides=40), metal, root, rot=(0, 0, 90))
    return root


def roll(name, radius, way, last):
    """way(frame): distance on the road in metres. The wheel does not slip."""
    k.act(
        bpy.data.objects[f"{name}_root"],
        last,
        rot=lambda i: (0, 360 * way(i) / (r.TAU * radius), 0),
    )


def drum(name, parent, loc, radius, wide, metal, brass):
    """Round engine cover with a spiral, towards the viewer."""
    p = [
        (-1, 0),
        (-1, 0.8),
        (-0.7, 1),
        (-0.2, 1),
        (0, 0.86),
        (0.25, 1),
        (0.8, 1),
        (1, 0.7),
        (1, 0),
    ]
    form = f.lathe([(x * wide, q * radius) for x, q in p], steps=80)
    k.add(name, form, metal, parent, loc=loc, rot=(0, 0, 90))
    k.add(
        f"{name}_spiral",
        f.shell(radius * 0.72, turns=5, growth=1.7, spire=0.5),
        brass,
        parent,
        loc=np.add(loc, (0, -wide, 0)),
    )


def chassis(name, parent, metal, dark, pale, brass, bar=(1.15, 3.75)):
    """Frame tubes, a ribbed engine, the fork and the handlebar at (x, z)."""
    tubes = []
    for side in (-1, 1):
        y = 0.32 * side
        tubes += [
            f.tube([(1.55, y, 2.7, 0.08), (1.0, y, 1.0, 0.09), (0.3, y, 0.62, 0.1),
                    (-1.0, y, 0.68, 0.1), (-1.9, y, 1.15, 0.09)], sides=16),
            f.tube([(1.5, y, 2.6, 0.07), (0.2, y, 2.2, 0.07), (-1.0, y, 1.9, 0.07),
                    (-1.9, y, 1.15, 0.07)], sides=16),
        ]  # fmt: skip
    k.add(f"{name}_tubes", f.gather(tubes), metal, parent)
    block = [
        f.upright(
            f.lathe([(-0.65, 0), (-0.65, 0.5), (0.5, 0.56), (0.65, 0.4), (0.7, 0)],
                    relief=lambda s, t: 0.09 * np.sign(np.sin(s * 34)), steps=160),
            (0.15, 0, 1.6),
        ),
        f.ball((0.85, 0.42, 0.5), (-0.1, 0, 1.0)),
        f.ball((0.5, 0.36, 0.45), (0.65, 0, 1.15)),
    ]  # fmt: skip
    k.add(f"{name}_engine", f.gather(block), dark, parent)
    drum(f"{name}_drum", parent, (-0.35, -0.5, 1.05), 0.42, 0.16, metal, brass)
    drum(f"{name}_cap", parent, (0.55, -0.44, 1.0), 0.24, 0.12, metal, brass)
    bx, bz = bar
    wrap = f.folds(5, 0.09, seed=3)
    fork = []
    for side in (-1, 1):
        y = 0.3 * side
        fork += [
            f.tube([(bx + 0.2, y, bz - 0.1, 0.13), (1.75, y, 2.35, 0.17)], relief=wrap),
            f.tube([(1.72, y, 2.45, 0.13), (2.25, y, 1.15, 0.11)]),
            f.tube(
                [(2.25, y - 0.04, 1.15, 0.17), (2.25, y + 0.04, 1.15, 0.17)], steps=6
            ),
        ]
    k.add(f"{name}_fork", f.gather(fork), pale, parent)
    grip = [(bx - 0.25, 0.95, bz + 0.02, 0.08), (bx + 0.1, 0.6, bz + 0.05, 0.06),
            (bx + 0.2, 0, bz - 0.02, 0.07)]  # fmt: skip
    k.add(
        f"{name}_bar",
        f.tube([*grip, *f.mirrored(grip[:2])[::-1]], sides=16),
        metal,
        parent,
    )


def both(points):
    return points, f.mirrored(points)


def limbs(name, parent, arm, leg, boot, sleeve, trousers, leather, ripple):
    """Two arms with fingers, two legs, two boots. The points are for the viewer's side."""
    for i in range(2):
        hand = np.array(both(arm)[i][-1][:3])
        out = 1 if i else -1
        k.add(
            f"{name}_arm_{i}",
            f.tube(both(arm)[i], 200, 56, relief=ripple(10 + i)),
            sleeve,
            parent,
        )
        k.add(
            f"{name}_leg_{i}",
            f.tube(both(leg)[i], 200, 56, relief=ripple(20 + i)),
            trousers,
            parent,
        )
        k.add(
            f"{name}_boot_{i}",
            f.tube(both(boot)[i], 90, 40, relief=ripple(30 + i)),
            leather,
            parent,
        )
        fingers = []
        for j in range(4):
            root = hand + (0.02, out * (0.1 - 0.075 * j), 0.05)
            fingers.append(
                f.tube([(*root, 0.065), (*(root + (0.16, 0, 0.05)), 0.06),
                        (*(root + (0.24, 0, -0.1)), 0.045)], steps=16, sides=12)
            )  # fmt: skip
        k.add(f"{name}_hand_{i}", f.gather(fingers), leather, parent)


def ride(name, lag=0, strength=1.0):
    """The machine trembles on its springs."""
    k.sway(
        bpy.data.objects[f"{name}_machine"],
        loc=lambda i: (0, 0, strength * (r.heave(i, lag) + 0.005 * r.tremor(i + lag))),
        rot=lambda i: (
            0.8 * r.wave(i, 4, lag),
            strength * r.pitch(i, lag),
            0.4 * r.wave(i, 2, lag),
        ),
    )


def nod(o, lag=0, strength=1.0):
    k.sway(
        o,
        loc=lambda i: (0.5 * r.lean(i + 240 - lag), 0, -0.4 * r.heave(i, lag)),
        rot=lambda i: (
            1.5 * strength * r.wave(i, 3, lag),
            strength * (1.5 * r.wave(i, 2, lag) - r.pitch(i, lag)),
            2.5 * strength * r.wave(i, 1, lag),
        ),
    )
