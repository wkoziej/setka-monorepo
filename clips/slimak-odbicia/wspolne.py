# ABOUTME: Common parts of the clips "Nadajnik" and "Jezdziec": the hero on a road, mist, halos, stars.
# ABOUTME: The hero drives to +x here; his way(frame) also turns his wheels.
import numpy as np

import budowle
import czesci as p
import rzezba  # noqa: F401
import jazda
import jezdziec
import kit as k
import motor
import ruch as r


def rider(last, way, side=0.0, name="hero", tilt=None):
    """The hero at x = way(frame). side: his y, a number or a function."""
    root = k.empty(name)
    turn = k.empty(f"{name}_turn", root, rot=(0, 0, -jazda.HEADING))
    jezdziec.figure().parent = turn
    y = side if callable(side) else lambda i: side
    k.act(root, last, loc=lambda i: (way(i), y(i), 0), rot=tilt)
    for wheel, radius in (("wheel_rear", r.REAR), ("wheel_front", r.FRONT)):
        o = k.obj(f"{wheel}_root")
        o.animation_data_clear()
        k.act(o, last, rot=lambda i, q=radius: (0, 360 * way(i) / (r.TAU * q), 0))
    return root


def racer(module, last, way, side, wheels, *args):
    """One of the other riders at x = way(frame). wheels: names of his wheels."""
    frame = module.figure(*args)
    root = k.empty(f"{frame.name}_road")
    turn = k.empty(f"{frame.name}_turn", root, rot=(0, 0, -jazda.HEADING))
    frame.parent = turn
    k.act(root, last, loc=lambda i: (way(i), side, 0))
    for name in wheels:
        motor.roll(name, motor.WHEEL, way, last)
    return root


def cloud(name, last, puffs, color, strength=0.5):
    """Soft balls. puffs: [(place, size, drift in the whole shot)]."""
    air = k.haze(name, color)
    ball = jazda.f.ball(1.0, steps=24, sides=24)
    for i, (place, size, drift) in enumerate(puffs):
        o = k.add(f"{name}_{i}", ball, air, None, rot=(0, 0, 37 * i))
        o.scale, o.visible_shadow = np.ones(3) * size, False
        o.color = (1, 1, 1, strength)
        k.act(
            o, last, loc=lambda j, a=place, d=drift: np.add(a, np.multiply(d, j / last))
        )


def trail(last, way, side=0.0, color="#C9A27C", going=lambda i: 1.0, seed=1):
    """Dust that the wheels leave on the ground: each puff stays where it was born."""
    air = k.haze("trail", color)
    ball = jazda.f.ball(1.0, steps=20, sides=20)
    rng = np.random.default_rng(seed)
    n, life = 34, 68
    for j in range(n):
        o = k.add(f"trail_{j}", ball, air, None, rot=rng.uniform(0, 360, 3))
        o.visible_shadow = False
        chance = rng.normal(0, 0.3, 3)

        def state(i, j=j):
            age = ((i + 200) / life + j / n) % 1.0
            return age, i - age * life

        def place(i, state=state, c=chance):
            age, born = state(i)
            return (
                way(born) - 2.4 + c[0] - 1.2 * age,
                side - 0.9 + c[1],
                0.15 + 1.3 * age + 0.2 * c[2],
            )

        k.act(o, last, loc=place, size=lambda i, s=state: 0.2 + 1.5 * s(i)[0] ** 0.6)
        k.move(
            o,
            "color",
            lambda i, s=state: (1, 1, 1, 0.55 * r.puff_alpha(s(i)[0]) * going(s(i)[1])),
            None,
            last,
        )


def halo(
    name,
    last,
    centre,
    start,
    speed=0.5,
    color="#FF2A12",
    first=0.4,
    life=150,
    turn=(0, 0, 0),
    thick=0.011,
):
    """A thin red ring that grows away from a place: the message goes through the air."""
    n = k.shader(name)
    n.material.surface_render_method = "BLENDED"
    fade = n("ShaderNodeObjectInfo", out=2)
    glow = n("ShaderNodeEmission", {0: k.rgba(color), 1: 2.2})
    n(
        "ShaderNodeOutputMaterial",
        {
            0: n(
                "ShaderNodeMixShader",
                {0: fade, 1: n("ShaderNodeBsdfTransparent"), 2: glow},
            )
        },
    )
    ring = jazda.f.tube(
        jazda.f.ring(1, 1, thick, n=81), 160, 8, closed=True, hint=(0, 1, 0)
    )
    o = k.add(name, ring, n.material, None, loc=centre, rot=turn)
    o.visible_shadow = False
    age = lambda i: max(i - start, 0)
    k.act(o, last, size=lambda i: first + speed * age(i))
    k.move(
        o,
        "color",
        lambda i: (
            1,
            1,
            1,
            0.9 * r.ease(age(i), 0, 5) * (1 - r.ease(age(i), 0.3 * life, life)),
        ),
        None,
        last,
    )
    return o


def stars(
    count=300, seed=3, low=(-260, 380, 20), high=(260, 420, 200), size=(0.12, 0.5)
):
    return k.add(
        "stars",
        p.stones(count, low, high, size, seed, None, 5),
        budowle.fire("stars", ["#A8C4DC", "#E8F0EC", "#F6DCA8"], 0.01, 1.1),
    )


def beat(n):
    """The frame of beat n of a shot; the first one is beat 0."""
    return 1 + n * r.BEAT
