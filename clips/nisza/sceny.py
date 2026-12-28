"""The five sets of the clip "Nisza". `pose(t, camera)` puts everything in place for bar t."""

import math
import random

import bmesh
from mathutils import Matrix, Vector, noise

from czas import hop, mix, pulse, ramp, track, twos
from glina import BONE, Drop, Set, clay, finger, lamp_glass, move, tea, window
from paleta import CITY, DARK, HEX, oklch

rot = Matrix.Rotation
rad = math.radians
MARK = oklch(0.78, 0.03, 88)  # shallow craters
UP = Vector((0, 0, 1))


def sway(t, bars, phase=0.0):
    return math.sin(math.tau * (t / bars + phase))


def bead(p, k=1.0, q=1.0):
    """The drop at rest on p. k is its size. q is its height: < 1 is squashed."""
    x, y, z = p
    w = 1 / math.sqrt(q)
    return (
        ((x, y, z + 0.8 * k * q), (0.5 * k * w, 0.47 * k * w, 0.5 * k * q)),
        ((x, y, z + 0.33 * k * q), (0.62 * k * w, 0.57 * k * w, 0.35 * k * q)),
    )


def head(p, k=1.0, q=1.0):
    return (p[0], p[1], p[2] + 0.82 * k * q)


def comet(p, back, k=1.0):
    """The drop in the air: a head and a thin tail in the direction `back`."""
    p, back = Vector(p), Vector(back)
    return (
        (tuple(p), (0.55 * k,) * 3),
        (tuple(p + back * 0.3 * k), tuple(p + back * 1.5 * k), 0.42 * k, 0.1 * k),
    )


def beat_lamps(t, power):
    """Three groups of windows blink one after another."""
    for i in range(3):
        on = pulse(t + i / 3 * 0.75, 0.75)
        bsdf = window(i).node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Emission Strength"].default_value = (
            0.6 + power * 4.0 * on + 0.5 * (power > 0.9)
        )


class City:
    """The street, the crowd, the hand and the moon."""

    EYE = Vector((0.4, -18, 1.3))  # the camera of both choruses
    MOON = Vector((5.7, 14, 15.1))
    LEAN = 35

    def __init__(self):
        self.s = s = Set("city", HEX["NIGHT"], 0.55)
        rnd = random.Random(11)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=6, radius=2.0)
        s.mesh("moon", bm, clay(BONE, 1.4, 0.55), Matrix.Translation(self.MOON))
        to_cam = (Vector((0, -17, 2)) - self.MOON).normalized()
        dark, pale = HEX["NIGHT"], MARK
        for x, z, r, col in (
            (-0.52, -0.42, 0.5, dark),
            (0.4, 0.45, 0.42, pale),
            (0.55, -0.35, 0.26, pale),
            (-0.2, 0.62, 0.2, pale),
            (0.08, -0.05, 0.16, pale),
            (0.15, -0.75, 0.2, pale),
        ):
            n = to_cam * math.sqrt(1 - x * x - z * z) + Vector((x, 0, z))
            n.normalize()
            at = Matrix.Translation(self.MOON + n * 1.97)
            at = at @ n.to_track_quat("Z", "Y").to_matrix().to_4x4()
            s.lump(
                "pit",
                [((0, 0, 0), (r, r * 0.92, 0.07))],
                clay(col, 0.6, 0.25),
                at,
                0.03,
                3,
            )
            if col == dark:
                self.pit, self.pit_at = self.MOON + n * 2.0, at

        # Seen from the camera, the finger points exactly at the empty crater.
        k = -self.EYE.y / (self.pit.y - self.EYE.y)
        target = self.EYE.lerp(self.pit, k)
        way = Vector((math.sin(rad(self.LEAN)), 0, math.cos(rad(self.LEAN))))
        foot = Matrix.Translation(target - way * 7.2)
        self.HAND = foot @ rot(rad(self.LEAN), 4, "Y") @ Matrix.Scale(0.6, 4)
        with s.group("hand") as self.hand:
            finger(s, self.HAND, 1.2)

        self.houses = []
        for row in range(6):
            for i in range(17):
                x = (i - 8) * 1.55 + rnd.uniform(-0.3, 0.3) + row % 2 * 0.7
                y = -1.8 + row * 1.9
                if abs(x + 1.0) < 3.0 and -2.4 < y < 2.2:
                    continue
                at = move(x, y, -1.2)
                h = rnd.uniform(1.6, 3.2) + row * 0.25
                self.houses.append(
                    (s.house(rnd, at, rnd.uniform(1.0, 1.5), h), at, rnd.random())
                )
        self.people = []
        for i in range(38):
            x = (i % 19 - 9) * 0.95 + rnd.uniform(-0.25, 0.25)
            y = -4.3 - (i // 19) * 1.3
            z = 0.75 - (i // 19) * 0.5 + rnd.uniform(-0.2, 0.2)
            col = rnd.choice(CITY)
            body = clay(col)
            with s.group("person") as g:
                balls = [((0, 0, 0), 0.4), ((0, 0, -1.0), (0.48, 0.4, 0.85))]
                s.lump("body", balls, body, voxel=0.05, soft=5)
                s.lump(
                    "nose",
                    [((0, 0.42, 0.02), 0.14)],
                    clay(HEX["BRASS"]),
                    voxel=0.03,
                    soft=2,
                )
                for k in (-1, 1):
                    s.lump(
                        "ear",
                        [((k * 0.4, 0, 0), (0.09, 0.09, 0.14))],
                        body,
                        voxel=0.025,
                        soft=2,
                    )
                if i % 3 == 0:
                    balls = [
                        ((0, 0, 0), (0.55, 0.55, 0.06)),
                        ((0, 0, 0.2), (0.32, 0.32, 0.26)),
                    ]
                    hat = clay(rnd.choice([c for c in CITY if c != col]))
                    s.lump(
                        "hat",
                        balls,
                        hat,
                        move(0, -0.08, 0.28) @ rot(0.25, 4, "X"),
                        0.03,
                        3,
                    )
            self.people.append(
                (g, Vector((x, y, z)), rnd.uniform(-2.8, 2.8), rnd.random())
            )
        bm = bmesh.new()
        bmesh.ops.create_grid(
            bm, x_segments=1, y_segments=1, size=60, matrix=move(0, 20, -1.2)
        )
        s.mesh("ground", bm, clay(HEX["INDIGO"]))
        s.light("AREA", (9, -4, 13), (-1, 0, 6), 1500, BONE, 3)
        s.light("AREA", (-10, -5, 3), (-1, 0, 4), 800, HEX["MAUVE"], 3)
        s.light("AREA", (6, -10, 1), (0, -2, 1), 300, HEX["MIST"], 3)
        s.bake()
        self.drop = Drop(s)
        self.lodger = Drop(s, 3.0, 1.0, 0.02, 8, 15.0)

    def on_finger(self, z, x=-0.5, y=-0.85):
        return self.HAND @ Vector((x, y, z))

    def pose(self, t, camera):
        tt = twos(t)
        gaze = max(ramp(tt, 17.0, 18.0) * (t < 28), float(t >= 42))
        noisy = 1 - 0.75 * gaze
        beat_lamps(tt, noisy)
        for o, at, phase in self.houses:
            up = 1 + 0.09 * noisy * pulse(tt + phase * 0.12)
            side = 0.05 * noisy * sway(tt, 0.5, phase)
            o.matrix_basis = at @ rot(side, 4, "Y") @ Matrix.Diagonal((1, 1, up, 1))
        for g, p, turn, phase in self.people:
            jump = 0.28 * noisy * abs(sway(tt, 0.5, phase * 0.3))
            face = turn + 0.5 * sway(tt, 1.0, phase)
            to = self.MOON - p
            face = mix(face, math.atan2(-to.x, to.y), gaze)
            tilt = mix(0.12 * sway(tt, 0.5, phase), 0.5, gaze)
            g.matrix_basis = (
                Matrix.Translation(p + UP * jump)
                @ rot(face, 4, "Z")
                @ rot(tilt, 4, "X")
            )
        rise = track([(15.9, -11.0), (16.6, 0.5), (16.9, 0.0)], tt) if t < 28 else 0.0
        poke = 0.0  # in the second chorus the finger insists
        if 42 <= t < 45:
            poke = 0.35 * abs(sway(tt, 1)) * (tt % 1.5 < 1)
        way = self.HAND.to_3x3() @ UP
        self.hand.matrix_basis = Matrix.Translation(
            way * poke + UP * (rise + 0.05 * sway(tt, 2))
        )

        if t < 4:
            self.on_hats(t)
        elif t < 16:
            self.fly(t)
        elif t < 28:
            self.climb(t)
        else:
            self.drop.hide()
        self.lodger.hide()
        if t >= 42:
            self.live(t)
        self.shoot(t, camera)

    def on_hats(self, t):
        """It looks for a place on every hat. Each person throws it off."""
        if t < 1.8:
            return self.drop.hide()
        step = 0.4
        n = math.floor((t - 1.8) / step)
        spot = [(-7.5 + 1.75 * i, -4.7, 1.3 + 0.25 * (i % 2)) for i in range(9)]
        p = hop(t, 1.8 + n * step, 1.8 + (n + 1) * step, spot[n], spot[n + 1], 0.8)
        k = ((t - 1.8) / step) % 1
        q = 0.62 + 0.6 * math.sin(math.pi * k)
        self.drop.pose(bead(p, 0.85, q), head(p, 0.85, q), (0.5, -1, 0.1), 0.1, 0.19)

    def fly(self, t):
        k = (t - 14.6) / 1.4
        p = Vector((-9 + 17 * k, -2.2, 4.6 + 1.6 * math.sin(math.pi * k)))
        back = Vector((-1, 0, -0.35 * math.cos(math.pi * k)))
        self.at = p
        self.drop.pose(comet(p, back, 1.1), p, (0.35, -1, 0.05), 0.15, 0.24)

    def climb(self, t):
        if t < 16.9:
            return self.drop.hide()
        rest, tip = self.on_finger(5.7), self.HAND @ Vector((0.1, 0, 8.85))
        if t < 17.4:
            p = Vector(hop(t, 16.9, 17.4, (-11, -1, 9.5), tuple(rest + UP * 0.6), 0.8))
            return self.drop.pose(comet(p, (-0.9, 0, 0.3)), p, (0.5, -1, 0), 0.13, 0.21)
        z = track(
            [
                (17.4, 5.7),
                (17.7, 5.35),
                (18.3, 5.7),
                (19, 6.2),
                (22.6, 6.2),
                (24.2, 8.1),
            ],
            t,
        )
        p = self.on_finger(z)
        crawl = ramp(t, 22.6, 22.9) * (1 - ramp(t, 24.1, 24.4))
        near = Vector((0, 0, 0))
        q = 1 + 0.25 * crawl * sway(t, 0.5) + 0.35 * (ramp(t, 17.4, 17.5) - 1)
        eye = Vector((0.55, -0.75, 0.3))
        if 18.8 < t < 22.6:  # the eyes run around the labyrinth of the finger print
            k = math.tau * (t - 18.8) * 0.9
            q += 0.12 * ramp(t, 19.2, 20) * (1 + 0.3 * sway(t, 1))
            near = (
                Vector((0.16 + 0.1 * math.cos(k), 0, 0.1 * math.sin(k)))
                * ramp(t, 19, 19.4)
                * (1 - ramp(t, 22.2, 22.6))
            )
            eye = Vector((0.85 + 0.15 * math.cos(k), -0.62, -0.35 + 0.22 * math.sin(k)))
        k = ramp(t, 24.2, 24.7)
        p = mix(tuple(p), tuple(tip), k)
        p = (p[0], p[1], p[2] + 0.35 * math.sin(math.pi * k))
        q *= 1 - 0.45 * ramp(t, 24.75, 25.1)
        if t > 25.15:
            k = min(1, (t - 25.15) / 0.85)
            goal = tuple(self.pit)
            # The cut comes on the way. The arrival belongs to the crater scene.
            p = Vector(hop(t, 25.15, 27.2, tuple(tip + UP * 0.5), goal, 2.2))
            way = (Vector(goal) - tip).normalized()
            way.z += 1.2 * (1 - 2 * k)
            return self.drop.pose(
                comet(p, -way.normalized(), 1 - 0.35 * k), p, (0.4, -1, 0.3), 0.12, 0.2
            )
        balls = bead(p, 0.9, q)
        foot = Vector(balls[1][0]) + Vector((0.08, 0, 0.05))
        balls = (
            (tuple(Vector(balls[0][0]) + near), balls[0][1]),
            (tuple(foot), (0.42, 0.4, 0.36 * q)),
        )
        self.drop.pose(balls, Vector(head(p, 0.9, q)) + near, eye, 0.105, 0.19)

    def live(self, t):
        wave = 0.02 * sway(t, 2)
        back = (
            self.pit_at.inverted().to_3x3()
        )  # the pit has its own axes: z goes out of the moon
        up = back @ UP
        c = up * (0.06 + wave) + Vector((0, 0, 0.24))
        balls = (((0, 0, 0.05), (0.57, 0.53, 0.1)), (tuple(c), (0.25, 0.25, 0.25)))
        blink = max(0.0, 1 - abs((t % 1.7) - 0.8) * 20)
        face = back @ Vector((-0.45, -1, -0.12))
        self.lodger.pose(balls, c, face, 0.055, 0.1, blink, self.pit_at, up)

    def shoot(self, t, camera):
        look = self.s.look
        eye, wide = tuple(self.EYE), (0.9, 0, 5.35)
        moon, pit = tuple(self.MOON), tuple(self.pit)
        if camera == "intro":
            to = track([(0.9, moon), (2.6, (0.9, 0, 4.2))], t)
            look(eye, to, track([(0, 135.0), (0.9, 120.0), (2.6, 34.0)], t), to, 4.0)
        elif camera == "flight":
            x = self.at.x
            look((x - 1.0, -12, 5.4), (x + 0.6, 0, 4.7), 36, tuple(self.at), 1.6)
        elif camera == "print":  # from below, so that the moon stays behind the finger
            k = ramp(t, 19, 22.5)
            tip = self.HAND @ Vector((0.1, -0.8, 7.75))
            at = tip + Vector((0.5, mix(-5.6, -4.7, k), -2.6))
            look(tuple(at), tuple(tip + Vector((0.5, 0, 0.05))), 45, tuple(tip), 0.9)
        elif camera == "back":
            k = ramp(t, 49.3, 53.6)
            zoom = 300 * (34 / 300) ** k
            look(eye, mix(pit, wide, ramp(t, 50.4, 53.6)), zoom, pit, 6.0)
        else:
            look(eye, wide, 34, (-1.5, -1, 7), 4.0)


class Door:
    """The first niche: a key hole. It belongs to a key."""

    def __init__(self):
        self.s = s = Set("door", HEX["NIGHT"], 0.6)
        colours = [clay(HEX["INDIGO"]), clay(HEX["BLUE"])]
        rnd = random.Random(8)
        for row in range(9):
            for i in range(-7, 8):
                x, z = i * 1.75 + row % 2 * 0.87, row * 0.95 + 0.4
                turn = rot(rnd.uniform(-0.04, 0.04), 4, "Y")
                size = Matrix.Diagonal((1.62, 1.0, 0.84, 1))
                bm = bmesh.new()
                bmesh.ops.create_cube(bm, size=1, matrix=turn @ size)
                y = 0.75 + rnd.uniform(-0.06, 0.06)
                brick = s.mesh("brick", bm, rnd.choice(colours), move(x, y, z))
                be = brick.modifiers.new("round", "BEVEL")
                be.width, be.segments = 0.2, 4
        bm = bmesh.new()
        bmesh.ops.create_cube(
            bm, size=1, matrix=move(0.3, 0.2, 3.2) @ Matrix.Diagonal((4.6, 0.7, 8.0, 1))
        )
        door = s.mesh("door", bm, clay(HEX["PLUM"]))
        be = door.modifiers.new("round", "BEVEL")
        be.width, be.segments = 0.18, 5
        for x in (-1.25, 0.3, 1.85):
            s.lump(
                "board",
                [((x, -0.16, -0.5), (x, -0.16, 6.8), 0.09, 0.09)],
                clay(HEX["MAUVE"]),
                voxel=0.04,
                soft=3,
            )
        s.lump(
            "plate",
            [((0.0, -0.22, 1.3), (0.0, -0.22, 2.9), 0.88, 0.88)],
            clay(HEX["BRASS"]),
            Matrix.Diagonal((1, 0.25, 1, 1)) @ move(0, -0.75, 0),
            0.04,
            4,
        )
        hole = [
            ((0, -0.46, 2.4), (0.5, 0.05, 0.5)),
            ((0, -0.46, 1.95), (0.27, 0.05, 0.5)),
            ((0, -0.46, 1.6), (0.36, 0.05, 0.3)),
        ]
        s.lump("hole", hole, clay(DARK), voxel=0.02, soft=2)
        bm = bmesh.new()
        bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30)
        s.mesh("ground", bm, clay(HEX["MIST"]))
        brass = clay(HEX["WINDOW"])
        with s.group(
            "key"
        ) as self.key:  # its tip is at zero, the ring is towards the camera
            s.lump(
                "shaft",
                [
                    ((0, 0, 0), (0, -3.4, 0), 0.2, 0.2),
                    ((0, -0.35, -0.2), (0, -0.35, -0.7), 0.14, 0.14),
                    ((0, -0.85, -0.2), (0, -0.85, -0.6), 0.14, 0.14),
                ],
                brass,
                voxel=0.04,
                soft=3,
            )
            ring = [
                (0.8 * math.cos(k), -4.1 + 0.8 * math.sin(k), 0)
                for k in (math.tau * i / 16 for i in range(16))
            ]
            s.wire("ring", ring, 0.2, brass, closed=True)
        s.light("AREA", (-5, -6, 7), (0, 0, 2), 700, BONE, 2.5)
        s.light("AREA", (6, -4, 3), (0, 0, 2), 350, HEX["MAUVE"], 2)
        s.bake()
        self.drop = Drop(s)

    def pose(self, t, camera):
        t -= 4
        tt = twos(t)
        rest = (-2.3, -1.6, 0)
        home = (
            ((0, -0.55, 2.4), (0.52, 0.24, 0.52)),
            ((0, -0.55, 1.75), (0.36, 0.22, 0.5)),
        )
        look, r, gap, shut = Vector((0.5, -0.8, 0.45)), 0.11, 0.2, 0.0
        if t < 0.6:
            n = min(1, int(t / 0.3))
            a, b = [((-7, -1.6, 0), (-4.6, -1.6, 0)), ((-4.6, -1.6, 0), rest)][n]
            p = hop(t, n * 0.3, n * 0.3 + 0.3, a, b, 0.9)
            q = 0.7 + 0.5 * math.sin(math.pi * ((t / 0.3) % 1))
            balls, c = bead(p, 1, q), head(p, 1, q)
        elif t < 1.0:
            q = 1 - 0.35 * ramp(t, 0.8, 1.0)
            balls, c = bead(rest, 1, q), head(rest, 1, q)
        elif t < 2.3:
            k = ramp(t, 1.25, 1.6)
            p = hop(t, 1.0, 1.25, rest, (0, -0.9, 1.5), 0.8)
            balls = mix(bead(p), home, k)
            c = mix(head(p), (0, -0.55, 2.42), k)
            fear = ramp(t, 2.0, 2.15)
            look = Vector((0.0 + 0.3 * fear, -1, 0.0))
            shut = ramp(t, 1.65, 1.8) * (1 - ramp(t, 1.95, 2.0))
            r = 0.11 + 0.04 * fear
        else:
            p = Vector(hop(t, 2.3, 2.75, (0, -1.2, 2.2), (-7.5, -3.5, 1.5), 1.4))
            balls, c = comet(p, (0.9, 0.3, 0.1), 1.0), p
            look, r, gap = Vector((-0.3, -1, 0.1)), 0.14, 0.21
        self.drop.pose(balls, c, look, r, gap, shut)
        y = track([(1.75, -7.0), (2.15, -1.6), (2.24, -1.7), (2.32, 0.45)], tt)
        x = track([(1.75, 3.0), (2.15, 0.0)], tt)
        spin = 1.57 * ramp(tt, 2.5, 2.75)
        self.key.matrix_basis = move(x, y, 2.2) @ rot(spin, 4, "Y")
        self.s.look(
            mix((-0.6, -10, 2.4), (-3.6, -8.6, 2.6), ramp(t, 1.4, 2.0)),
            (-0.4, 0, 2.0),
            40,
            (0, -0.8, 2),
            2.0,
        )


class Ear:
    """The second niche: an ear. It wants no guests."""

    def __init__(self):
        self.s = s = Set("ear", HEX["NIGHT"], 0.6)
        rnd = random.Random(5)
        skin, inside = clay(HEX["BLUE"], 1.6), clay(HEX["INDIGO"])
        with s.group("man") as self.man:
            s.lump(
                "face",
                [
                    ((0, 0, 0), (3.0, 2.7, 3.1)),
                    ((-1.2, 0, -1.5), (2.0, 2.0, 1.6)),
                    ((0.3, 0, -4.5), (2.0, 1.8, 2.4)),
                ],
                skin,
                voxel=0.1,
                soft=8,
            )
            s.lump(
                "nose",
                [((-3.3, -0.2, -0.3), (0.75, 0.65, 0.6))],
                clay(HEX["BRASS"]),
                voxel=0.05,
                soft=4,
            )
            s.lump(
                "eye",
                [((-1.95, -2.0, 0.75), (0.24, 0.16, 0.34))],
                clay(DARK),
                voxel=0.03,
                soft=2,
            )
            s.wire(
                "brow",
                [(-2.6, -1.9, 1.35), (-2.0, -2.2, 1.6), (-1.4, -2.35, 1.4)],
                0.09,
                clay(DARK),
            )
            s.wire(
                "mouth",
                [(-2.75, -1.35, -1.6), (-2.3, -1.8, -1.75), (-1.8, -2.05, -1.6)],
                0.09,
                clay(DARK),
            )
            s.lump(
                "hat",
                [((0, 0, 2.2), (3.7, 3.4, 0.28)), ((0.1, 0, 3.2), (2.3, 2.1, 1.5))],
                clay(HEX["PLUM"]),
                voxel=0.09,
                soft=6,
            )
            s.lump(
                "hollow",
                [((0.45, -2.75, -0.1), (0.95, 0.22, 1.2))],
                inside,
                voxel=0.04,
                soft=4,
            )
            rim = [
                (-0.35, -2.75, -0.85),
                (-0.5, -2.85, 0.4),
                (0.1, -3.0, 1.35),
                (1.1, -2.9, 1.3),
                (1.65, -2.7, 0.3),
                (1.3, -2.75, -0.8),
                (0.55, -2.85, -1.5),
                (0.0, -2.8, -1.45),
            ]
            s.wire("rim", rim, 0.33, skin)
        self.houses = []
        for row in range(3):
            for i in range(12):
                at = move((i - 5.5) * 2.1 + row % 2, 6 + row * 2.6, -6)
                self.houses.append(
                    (
                        s.house(rnd, at, 1.7, rnd.uniform(5, 8.5) + row, 1.4),
                        at,
                        rnd.random(),
                    )
                )
        s.light("AREA", (-6, -8, 6), (0, 0, 0), 1100, BONE, 3)
        s.light("AREA", (8, -5, 2), (0, 0, 0), 600, HEX["MAUVE"], 3)
        s.light("AREA", (0, 0, 9), (0, 10, 0), 900, HEX["MIST"], 5)
        s.bake()
        self.drop = Drop(s)

    def pose(self, t, camera):
        t -= 7
        tt = twos(t)
        beat_lamps(tt, 0.55)
        for o, at, phase in self.houses:
            o.matrix_basis = at @ Matrix.Diagonal(
                (1, 1, 1 + 0.06 * pulse(tt + phase * 0.1), 1)
            )
        angry = ramp(tt, 1.75, 1.95) * (1 - ramp(tt, 2.55, 2.8))
        turn = 0.03 * sway(tt, 1) + 0.42 * angry * sway(tt, 0.22)
        man = (
            move(0, 0, 0.1 * pulse(tt))
            @ rot(turn, 4, "Z")
            @ rot(0.05 * sway(tt, 0.5), 4, "Y")
        )
        self.man.matrix_basis = man
        home = (
            ((0.5, -3.0, 0.2), (0.82, 0.36, 0.85)),
            ((0.45, -2.95, -0.6), (0.62, 0.3, 0.6)),
        )
        look, shut, r, at = Vector((-0.1, -1, 0.05)), 0.0, 0.12, None
        if t < 0.5:
            p = Vector(hop(t, 0, 0.5, (7.5, -4, 2.0), (0.6, -3.6, 0.3), 2.0))
            balls, c = comet(p, (0.8, 0, 0.5), 1.1), p
        elif t < 2.3:
            k = ramp(t, 0.5, 0.85)
            balls = mix(bead((0.6, -3.5, -0.6), 1.1), home, k)
            c = mix(head((0.6, -3.5, -0.6), 1.1), (0.5, -3.0, 0.25), k)
            shut = ramp(t, 1.0, 1.2) * (1 - ramp(t, 1.75, 1.8))
            r += 0.05 * ramp(t, 1.75, 1.85)
            at = man
        else:
            p = Vector(hop(t, 2.3, 2.85, (0.9, -3.6, 0.2), (8.5, -4.5, 1.0), 2.0))
            balls, c, r = comet(p, (-0.9, 0, -0.2), 1.1), p, 0.16
        self.drop.pose(balls, c, look, r, 0.25, shut, at)
        self.s.look(
            (0.3, -14.5, 0.5),
            (0.2, 0, 0.1),
            track([(0.4, 38.0), (1.5, 46.0), (1.8, 46.0), (2.2, 38.0)], t),
            (0.3, -3, 0),
            1.4,
        )


class Trumpet:
    """The third niche: a trumpet. The drop is a guest until the first note."""

    TURN = rot(rad(-38), 4, "Z") @ rot(rad(-6), 4, "Y")

    def __init__(self):
        self.s = s = Set("trumpet", HEX["NIGHT"], 0.6)
        rnd = random.Random(4)
        brass, at = clay(HEX["BRASS"]), self.TURN

        def bell(x):
            k = max(0.0, (x + 2.7) / 4.2)
            return 0.17 + 0.3 * k**3 + 0.85 * k**9

        with s.group("trumpet") as self.horn:
            xs = [-2.7 + 4.2 * i / 60 for i in range(61)]
            shape = (
                [(x, bell(x)) for x in xs]
                + [(1.55, 1.3)]
                + [(x, bell(x) - 0.06) for x in reversed(xs)]
            )
            s.lathe("bell", shape, brass, at)
            ring = [
                (1.5, 1.3 * math.cos(k), 1.3 * math.sin(k))
                for k in (math.tau * i / 24 for i in range(24))
            ]
            s.wire("rim", ring, 0.075, brass, at, closed=True)
            loop = [
                (-1.9, 0),
                (-2.35, -0.35),
                (-1.9, -0.95),
                (-0.6, -0.95),
                (0.35, -0.95),
                (0.8, -0.5),
                (0.35, -0.05),
            ]
            s.wire(
                "tube", [(x, 0.12, z) for x, z in loop], 0.15, brass, at, closed=True
            )
            self.valves = []
            for x in (-1.2, -0.75, -0.3):
                s.lump(
                    "valve",
                    [((x, 0, -1.15), (x, 0, 0.42), 0.19, 0.19)],
                    brass,
                    at,
                    0.03,
                    3,
                )
                with s.group("cap") as cap:
                    s.lump(
                        "cap",
                        [
                            ((x, 0, 0.4), (x, 0, 0.72), 0.07, 0.07),
                            ((x, 0, 0.76), (0.2, 0.2, 0.08)),
                        ],
                        clay(BONE),
                        at,
                        0.02,
                        2,
                    )
                self.valves.append(cap)
        man = clay(HEX["BLUE"])
        with s.group("musician") as self.man:
            s.lump(
                "body",
                [
                    ((-3.95, 0, 0.35), (1.0, 1.0, 1.15)),
                    ((-3.2, 0, 0.0), (-2.9, 0, 0), 0.45, 0.28),
                    ((-4.3, 0, -2.6), (1.3, 1.6, 1.8)),
                    ((-3.9, -1.3, -1.7), (-1.5, -0.55, -0.75), 0.42, 0.3),
                    ((-1.25, -0.3, -0.5), 0.36),
                ],
                man,
                at,
                0.05,
                10,
            )
            s.lump("nose", [((-2.95, 0, 0.55), 0.27)], clay(HEX["BRASS"]), at, 0.03, 3)
            for y in (-0.42, 0.42):
                s.wire(
                    "squint",
                    [(-3.12, y - 0.22, 0.72), (-2.97, y, 0.9), (-3.12, y + 0.22, 0.72)],
                    0.04,
                    clay(DARK),
                    at,
                )
            s.lump(
                "hat",
                [
                    ((-4.1, 0, 1.35), (1.25, 1.25, 0.12)),
                    ((-4.15, 0, 1.7), (0.75, 0.75, 0.5)),
                ],
                clay(HEX["PLUM"]),
                at,
                0.05,
                6,
            )
            self.cheeks = [
                s.lump("cheek", [((0, 0, 0), 0.6)], man, None, 0.05, 6) for _ in "ab"
            ]
        self.houses = []
        for row in range(5):
            for i in range(11):
                at = move(
                    (i - 5) * 1.75 + rnd.uniform(-0.3, 0.3) + row % 2 * 0.8,
                    4.5 + row * 2.4,
                    -3.4,
                )
                self.houses.append(
                    (
                        s.house(
                            rnd,
                            at,
                            rnd.uniform(1.2, 1.8),
                            rnd.uniform(2.4, 4.2) + row * 0.7,
                        ),
                        at,
                        rnd.random(),
                    )
                )
        s.light("AREA", (-6, -5, 6), (-2, 0, 0), 520, BONE, 2.5)
        s.light("AREA", (6, 1, 5), (0, 0, 0), 420, HEX["MAUVE"], 2)
        s.light("AREA", (0, 1, 8), (0, 9, 0), 900, HEX["MIST"], 5)
        s.bake()
        self.drop = Drop(s, voxel=0.04, soft=20)

    def pose(self, t, camera):
        t -= 10
        tt = twos(t)
        beat_lamps(tt, 0.55)
        for o, at, phase in self.houses:
            o.matrix_basis = at @ Matrix.Diagonal(
                (1, 1, 1 + 0.07 * pulse(tt + phase * 0.1), 1)
            )
        blow = ramp(tt, 2.5, 3.6)
        gone = ramp(tt, 4.3, 4.4)
        shake = 0.03 * blow * (1 - gone) * sway(tt, 0.09)
        self.horn.matrix_basis = move(0, 0, shake) @ rot(0.02 * sway(tt, 1), 4, "Y")
        self.man.matrix_basis = move(0, 0, shake + 0.04 * sway(tt, 1))
        for i, cap in enumerate(self.valves):
            cap.matrix_basis = (
                self.TURN
                @ move(0, 0, -0.2 * (tt * 4 % 3 // 1 == i))
                @ self.TURN.inverted()
            )
        puff = 0.5 + 0.65 * blow - 0.45 * gone
        for y, cheek in zip((-0.55, 0.55), self.cheeks, strict=True):
            cheek.matrix_basis = (
                self.TURN
                @ move(-3.3, y * (0.8 + 0.3 * puff), -0.1)
                @ Matrix.Scale(puff + 0.2, 4)
            )

        inside = (
            ((1.0, 0, 0), (0.35, 0.5, 0.5)),
            ((1.3, 0, 0), (0.28, 0.86, 0.86)),
            ((1.42, 0, 0.05), (0.42, 0.8, 0.8)),
            ((1.45, 0, -0.5), (1.5, 0, -0.8), 0.25, 0.2),
        )
        out = (
            ((1.15, 0, 0), (0.5, 0.62, 0.62)),
            ((1.55, 0, 0), (0.42, 1.12, 1.12)),
            ((2.1, 0, 0.05), (0.85, 0.92, 0.95)),
            ((1.75, 0, -0.95), (1.88, 0, -1.75), 0.28, 0.14),
        )
        at, shut, r, gap, look = self.TURN, 0.0, 0.12, 0.27, Vector((0.68, -0.72, 0.1))
        if t < 0.9:
            p = hop(t, 0.35, 0.8, (6.5, 0.2, -0.6), (2.4, 0, 0.1), 0.9)
            back = (0.9, 0, 0.1)
            balls, c = comet(p, back, 1.2), p
            look = Vector((0.2, -1, 0.1))
        elif t < 4.35:
            k = ramp(t, 0.9, 1.25)
            press = track(
                [(2.5, 0.0), (3.2, 0.25), (3.7, 0.8), (4.0, 1.0), (4.3, 1.12)], t
            )
            p = (2.4, 0, 0.1)
            start = (
                (p, (0.6,) * 3),
                (p, (0.6,) * 3),
                (p, (0.62,) * 3),
                ((2.4, 0, -0.2), (2.4, 0, -0.4), 0.2, 0.2),
            )
            balls = mix(mix(start, inside, k), out, press)
            c = mix(mix(p, (1.45, 0, 0.15), k), (2.12, 0, 0.3), press)
            look = mix((0.68, -0.72, 0.1), (0.4, -0.95, 0.12), min(1, press))
            shut = ramp(t, 1.5, 1.7) * (1 - ramp(t, 2.6, 2.7))
            r = 0.12 + 0.03 * min(1, press)
        else:
            k = (t - 4.35) / 0.25
            p = (2.6 + 7 * k, 0, 0.1 + 1.2 * k)
            balls, c, r = comet(p, (-1, 0, -0.1), 1.5), p, 0.17
            look = Vector((0.2, -1, 0.1))
        self.drop.pose(balls, c, look, r, gap, shut, at)
        self.s.look(
            (1.0, -11, 0.9),
            (mix(0.1, -0.35, ramp(t, 1, 2.5)), 0, -0.1),
            track([(0, 44.0), (3.8, 53.0), (4.3, 53.0), (4.45, 40.0)], t),
            tuple(self.TURN @ Vector((2.2, -0.5, 0.2))),
            0.9,
        )


CRATER = (-2.2, 3.2, 3.3)  # x, y, radius
CX, CY, R = CRATER
DEEP = 1.3


def ground(x, y):
    """The height of the moon: a round horizon, craters and dust."""
    z = -(x * x + (y - 2) ** 2) / 46
    pits = [
        (*CRATER, DEEP),
        (6.2, 1.0, 1.3, 0.4),
        (4.4, 6.5, 1.8, 0.5),
        (-8, 7, 1.7, 0.5),
    ]
    pits += [(3.0, -2.6, 0.7, 0.25), (-6.6, -1.3, 0.8, 0.25), (9, 7, 1.2, 0.4)]
    for cx, cy, r, deep in pits:
        d = math.hypot(x - cx, y - cy) / r
        z += (
            deep * (d**4 * 1.28 - 1)
            if d < 1
            else deep * 0.28 * math.exp(-((d - 1) * 3.2))
        )
    rough = min(1, abs(math.hypot(x - CX, y - CY) / R - 1) * 2)
    z += 0.1 * rough * noise.noise((x * 0.5, y * 0.5, 0))
    return z + 0.025 * rough * noise.noise((x * 2.3, y * 2.3, 5))


class Crater:
    """The niche. Here the drop makes the rules."""

    BALL = Vector((6.3, 12, 5.5))
    CUP = (2.5, 0.6)

    def __init__(self):
        self.s = s = Set("crater", "#05050A", 0.5)
        rnd = random.Random(3)
        bm = bmesh.new()
        bmesh.ops.create_grid(
            bm, x_segments=640, y_segments=640, size=17, matrix=move(0, 7, 0)
        )
        for v in bm.verts:
            v.co.z = ground(v.co.x, v.co.y)
        s.mesh("moon", bm, clay(HEX["MOON"]))
        self.level = ground(CX, CY - R) - 0.12
        self.bottom = ground(CX, CY)

        with s.group("ball") as self.ball:
            bm = bmesh.new()
            bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1.25)
            s.mesh("city", bm, clay(HEX["INDIGO"], 0.5))
            aim = (Vector((CX, CY, self.level + 1)) - self.BALL).normalized()
            count = 90
            for i in range(count):
                z = 1 - 2 * (i + 0.5) / count
                q = math.sqrt(1 - z * z)
                n = Vector((q * math.cos(i * 2.39996), q * math.sin(i * 2.39996), z))
                if n.dot(aim) > 0.72:
                    continue
                at = (
                    Matrix.Translation(n * 1.2)
                    @ n.to_track_quat("Z", "Y").to_matrix().to_4x4()
                )
                s.house(rnd, at, 0.26, rnd.uniform(0.25, 0.5), 0.22)
            with s.group("hand") as self.hand:
                finger(s, Matrix.Scale(0.3, 4), sleeve=0.5)
            # The same crowd as in the street, around the same hand.
            side = aim.cross(UP).normalized()
            for i in range(26):
                a, wide = i * 2.39996, 0.55 + 0.1 * (i % 3)
                n = side * math.cos(a) + side.cross(aim) * math.sin(a)
                n = aim * math.cos(wide) + n * math.sin(wide)
                at = (
                    Matrix.Translation(n * 1.3)
                    @ n.to_track_quat("Z", "Y").to_matrix().to_4x4()
                )
                balls = [((0, 0, 0.12), 0.1), ((0, 0, 0), (0.11, 0.11, 0.12))]
                s.lump("person", balls, clay(rnd.choice(CITY), 0.3), at, 0.02, 2)
                if i % 2:
                    balls = [
                        ((0, 0, 0.19), (0.15, 0.15, 0.02)),
                        ((0, 0, 0.23), (0.09, 0.09, 0.07)),
                    ]
                    s.lump("hat", balls, clay(HEX["PLUM"], 0.3), at, 0.015, 2)
            self.hand_at = (
                Matrix.Translation(aim * 1.25)
                @ aim.to_track_quat("Z", "Y").to_matrix().to_4x4()
            )
            self.ball_lamp = s.light("AREA", (-3, -4, 3), (0, 0, 0), 200, BONE, 1.5)

        x, y = self.CUP
        self.cup_at = Vector((x, y, ground(x, y)))
        self.tea_at = Vector((x + 1.55, y - 0.35, ground(x + 1.55, y - 0.35)))
        upright = rot(-math.pi / 2, 4, "Y")
        bone = clay(BONE, 0.3)
        with s.group("cup") as self.cup:
            shape = [
                (0.02, 0.001),
                (0.0, 0.26),
                (0.1, 0.4),
                (0.35, 0.52),
                (0.66, 0.56),
                (0.66, 0.5),
                (0.36, 0.45),
                (0.12, 0.3),
                (0.1, 0.001),
            ]
            s.lathe("cup", shape, bone, upright)
            s.wire(
                "ear",
                [(0.5, 0, 0.52), (0.82, 0, 0.55), (0.86, 0, 0.25), (0.42, 0, 0.16)],
                0.05,
                bone,
            )
        with s.group("tea") as self.tea:
            shape = [
                (0.0, 0.001),
                (0.0, 0.28),
                (0.24, 0.43),
                (0.46, 0.47),
                (0.5, 0.43),
                (0.5, 0.001),
            ]
            s.lathe("tea", shape, tea(HEX["TEA"]), upright)
        with s.group("spoon") as self.spoon:
            s.lump(
                "spoon",
                [
                    ((0, 0, -0.45), (0, 0, 0.4), 0.045, 0.045),
                    ((0, 0, 0.62), (0.17, 0.07, 0.25)),
                ],
                bone,
                voxel=0.02,
                soft=3,
            )
        for _ in range(170):
            k = move(rnd.uniform(-34, 34), 48, rnd.uniform(-8, 34))
            bm = bmesh.new()
            bmesh.ops.create_icosphere(
                bm, subdivisions=1, radius=rnd.uniform(0.02, 0.06), matrix=k
            )
            s.mesh("star", bm, lamp_glass(BONE, 2.0))
        s.light("SUN", (-10, 4, 4), (0, 3, 0), 4.0, HEX["MIST"], 0.03)
        s.light("AREA", (9, -7, 8), (2, 2, 0), 1100, BONE, 5)
        with s.group("grooves") as self.grooves:  # on the finger of the drop
            for x, wide in (
                (-0.95, 0.7),
                (-0.8, 0.6),
                (0.0, 0.5),
                (0.11, 0.42),
                (0.21, 0.3),
            ):
                arc = [
                    (
                        x - 0.05 * math.cos(3 * a),
                        -0.375 * math.cos(a),
                        0.375 * math.sin(a),
                    )
                    for a in (wide * (k / 4 - 1) for k in range(9))
                ]
                s.wire("groove", arc, 0.016, clay("#A88455"))
        s.bake()
        self.drop = Drop(s, 3.5, 0.75, 0.05, 30, 220.0)
        self.heir = Drop(s, 1.6, 0.75, 0.025, 10, 25.0)

    def pool(self, f, t):
        """The liquid in the crater. f = 1 is full."""
        z = mix(self.bottom, self.level, f)
        r = R * 1.06 * max(0.05, f) ** 0.32
        w = 0.03 * sway(t, 1.5)
        return (
            (CX, CY, z - 0.35 * f),
            (r * (1 + w * 0.3), r * (1 - w * 0.3), 0.12 + 0.38 * f),
        )

    def pose(self, t, camera):
        beat_lamps(twos(t), 0.6)
        self.heir.hide()
        self.grooves.matrix_basis = move(0, 0, -300)
        self.table(t)
        self.city(t)
        if t < 28.55:
            self.fall(t)
        elif t < 54:
            self.rest(t)
        else:
            self.answer(t)
        self.s.sc.view_settings.exposure = -9 * ramp(t, 62.0, 62.5) if t > 61 else 0.0
        self.shoot(t, camera)

    def table(self, t):
        """Own laws: tea lives outside the cup, a spoon falls up."""
        inside = self.cup_at + UP * 0.1
        p = hop(t, 32.0, 32.4, tuple(inside), tuple(self.tea_at), 1.1)
        # Liquid: long in the air, flat on landing, then it trembles and stands up again.
        since = max(0.0, t - 32.4)
        tall = 1 + 0.45 * math.sin(math.pi * min(1, max(0, (t - 32.0) / 0.4)))
        if since > 0:
            tall = 1 - 0.6 * math.exp(-3.2 * since) * math.cos(since * 22)
        tall *= mix(1.0, 0.6, min(1, since * 4))  # in the end a round, low puddle
        tall += 0.02 * sway(t, 0.5) * (since > 0)
        w = 1 / math.sqrt(tall)
        self.tea.matrix_basis = Matrix.Translation(p) @ Matrix.Diagonal((w, w, tall, 1))
        k = ramp(t, 33.0, 33.9)
        low = self.cup_at + Vector((0.12, 0, 0.62))
        high = self.cup_at + Vector((0.15, 0, 1.85 + 0.12 * sway(t, 2)))
        spin = max(0.0, min(t, 41.0) - 33.2) * 0.9
        away = Vector((7.5, 0, 1.5)) * ramp(
            t, 45.2, 47.0
        )  # it must not compete with the finger
        tilt = rot(mix(0.45, 0.42 + 0.15 * sway(t, 3), k), 4, "Y")
        self.spoon.matrix_basis = (
            Matrix.Translation(low.lerp(high, k) + away) @ rot(spin, 4, "Z") @ tilt
        )
        k = ramp(t, 34.0, 34.8)
        lift = 0.55 * math.sin(math.pi * k)
        self.cup.matrix_basis = Matrix.Translation(self.cup_at + UP * lift) @ rot(
            math.tau * k, 4, "Z"
        )

    def city(self, t):
        far = (
            0 if t >= 45 else -200
        )  # it is not in the sky before the drop looks for it
        self.ball.matrix_basis = Matrix.Translation(self.BALL + UP * far) @ rot(
            0.03 * sway(t, 4), 4, "Y"
        )
        poke = 0.1 * abs(sway(twos(t), 1)) if t < 54 else 0
        self.hand.matrix_basis = self.hand_at @ move(0, 0, poke)

    def fall(self, t):
        if t < 28:
            k = (t - 26) / 2
            p = Vector((-5.5 + 9.5 * k, 8, 16.6 - 4.2 * k))
            back = Vector((-0.9, 0, 0.42 + 0.15 * sway(t, 1)))
            return self.drop.pose(
                comet(p, back, 1.2),
                p,
                (0.3, -1, -0.1),
                0.15,
                0.27,
                ramp(t, 27.2, 27.6) * 0.85,
            )
        k = (t - 28.15) / 0.4
        if k < 0:
            return self.drop.hide()
        p = Vector((CX, CY, mix(12.0, self.bottom + 0.4, min(1, k))))
        self.drop.pose(comet(p, (0, 0, 1), 1.3), p, (0.2, -1, 0), 0.16, 0.29)

    def rest(self, t):
        full = track([(28.55, 0.03), (28.8, 0.1), (30.6, 1.0)], t)
        z = mix(self.bottom, self.level, full)
        # tall: height of the head above the liquid, big: its size
        tall = track(
            [
                (28.55, 0.1),
                (28.8, 0.5),
                (30.6, 0.9),
                (38.2, 0.9),
                (39, 0.35),
                (45.3, 0.35),
                (46, 1.5),
            ],
            t,
        )
        nods = sum(math.exp(-(((t - a) / 0.09) ** 2)) for a in (31.9, 32.9, 33.95))
        tall += 0.04 * sway(t, 2) - 0.35 * nods
        x, y = CX - 0.4, CY + 0.3
        wide = 0.95
        parts = [
            self.pool(full, t),
            ((x, y, z + 0.1), (1.5 * full**0.3, 1.4 * full**0.3, 0.7 * full**0.3)),
            ((x, y, z + tall), (wide, 0.9, 1.05)),
        ]
        c = Vector((x, y, z + tall + 0.35))
        look, shut = Vector((0.7, -0.7, 0.12)), 0.0
        if 31 <= t < 35:
            look, shut = Vector((0.85, -0.6, 0.05)), min(1, nods * 1.2) * 0.5
        # It does what it does: it tries on all the shapes that nobody let it keep.
        # The same order as in the city: the key hole, the ear, the trumpet.
        slot = ramp(t, 35.4, 35.6) * (1 - ramp(t, 36.2, 36.4))
        ears = ramp(t, 36.4, 36.6) * (1 - ramp(t, 37.2, 37.4))
        horn = ramp(t, 37.4, 37.6) * (1 - ramp(t, 38.1, 38.3))
        if 35 <= t < 39:
            look = Vector((0.45 + 0.25 * sway(t, 1), -1, 0.05))
        if ears > 0:  # one big ear with a hollow
            q = 0.2 + 0.8 * ears
            for k in range(25):
                a = -0.7 + math.pi * 1.45 * k / 24
                spot = (
                    x + 0.95 * q + 0.62 * q * math.sin(a),
                    y - 0.1,
                    c.z + 0.1 + 0.85 * q * math.cos(a),
                )
                parts.append((spot, 0.3 * q))
            parts.append(
                ((x + 1.0 * q, y + 0.12, c.z + 0.1), (0.7 * q, 0.16 * q, 0.85 * q))
            )
        if slot > 0:  # the key hole: a round head, a thin neck, a wide foot
            c.z += 1.25 * slot
            parts[2] = ((x, y, c.z - 0.3), (wide, 0.9, 0.95))
            parts.append(((x, y, z + 0.4), (x, y, c.z - 0.6), 0.85, 0.36))
        if horn > 0:
            end = Vector((x + 2.3 * horn, y - 0.7 * horn, c.z + 0.2))
            mid = c.lerp(end, 0.62)
            parts.append((tuple(c), tuple(mid), 0.26, 0.26))
            parts.append((tuple(mid), tuple(end), 0.26, 0.26 + 0.6 * horn))
            parts.append(
                (
                    tuple(end + Vector((0.42, -0.12, 0))),
                    (0.3, 1.0 * horn + 0.1, 1.0 * horn + 0.1),
                )
            )
        doze = ramp(t, 38.5, 39) * (1 - ramp(t, 45.3, 45.5))
        shut = max(shut, doze)
        if 40 < t < 45.6:  # one eye opens, after the cut the other one
            shut = (
                1 - ramp(t, 45.3, 45.45),
                1 - 0.8 * ramp(t, 41.0, 41.15) - 0.2 * ramp(t, 45.3, 45.45),
            )
        if t >= 45.3:
            look = Vector(track([(45.5, (0.3, -1, 0.0)), (46.1, (0.8, -0.66, 0.4))], t))
        self.drop.pose(parts, c, look, 0.12 + 0.03 * ramp(t, 45.5, 46), 0.27, shut)

    def answer(self, t):
        """The drop makes a finger too. Now it is the wise one."""
        z, x, y = self.level, CX - 0.4, CY + 0.3
        k = ramp(t, 54.8, 56.6)
        root = Vector((CX + 1.7, CY - 1.7, z - 0.1))
        knee = root + Vector((0.35, -0.1, 1.5)) * k
        tip = knee + Vector((0.82, 0.25, 0.5)).normalized() * 2.3 * k
        self.tip = tip
        tall = 1.5 + 0.05 * sway(t, 2)
        parts = [
            self.pool(1, t),
            ((x, y, z + 0.1), (1.5, 1.4, 0.7)),
            ((x, y, z + tall), (0.95, 0.9, 1.05)),
            (tuple(root), (1.0, 0.95, 0.45)),
            (tuple(root), tuple(knee), 0.66, 0.45),
            (tuple(knee), 0.5),
            (tuple(knee), tuple(tip), 0.44, 0.33),
            (tuple(tip - (tip - knee) * 0.04), (0.42, 0.36, 0.38)),
        ]
        if k > 0.98:
            way = (tip - knee).normalized()
            up = way.cross(Vector((0, -1, 0))).normalized()
            up = up if up.z > 0 else -up
            out = up.cross(way)
            self.grooves.matrix_basis = (
                Matrix.Translation(tip) @ Matrix((way, out, up)).transposed().to_4x4()
            )
        sky, near = (0.8, -0.66, 0.4), (0.9, -0.66, 0.1)
        look = track(
            [(54, sky), (58.7, sky), (59.1, near), (60.4, near), (60.8, sky)], t
        )
        self.drop.pose(
            parts, (x, y, z + tall + 0.35), look, 0.14, 0.27, ramp(t, 61.0, 61.3)
        )
        if t < 57.1:
            return
        spot = knee.lerp(tip, 0.45) + Vector((0, -0.12, 0.3))
        if t < 58.75:  # it jumps from the far finger, as the hero did
            k = (t - 57.1) / 1.65
            start = self.BALL + self.hand_at.to_3x3() @ UP * 4.0
            p = Vector(hop(t, 57.1, 58.75, tuple(start), tuple(spot), 0.9))
            back = Vector((0.6, 0.5, 0.45 + 0.4 * (2 * k - 1)))
            return self.heir.pose(
                comet(p, back, 0.22 + 0.38 * k),
                p,
                (-0.3, -1, 0),
                0.1 * (0.22 + 0.4 * k),
                0.17 * (0.22 + 0.4 * k),
            )
        q = 1 - 0.4 * math.exp(-9 * (t - 58.75)) * math.cos((t - 58.75) * 40)
        k = ramp(t, 59.4, 60.2)
        p = tuple(spot + (tip - knee) * 0.2 * k)
        eye = track([(59.0, (-0.7, -0.8, 0.0)), (59.4, (0.75, -0.75, 0.0))], t)
        k = (
            math.tau * (t - 59.4) * 0.9
        )  # the same circles with the eyes as in the first chorus
        big = ramp(t, 59.4, 59.8)
        eye = (
            eye[0] + 0.3 * big * math.cos(k),
            eye[1],
            eye[2] + 0.4 * big * math.sin(k),
        )
        self.heir.pose(bead(p, 0.6, q), head(p, 0.6, q), eye, 0.075, 0.125)

    def shoot(self, t, camera):
        look, z = self.s.look, self.level
        wide, to = (0.6, -10.5, 5.0), (0.9, 4, 2.3)
        if camera == "fall":
            look((0, -8, 14.5), (0, 8, 14.5), 36, (0, 8, 14.5), 4.0)
        elif camera == "laws":
            look(
                mix((4.8, -7.4, 2.7), (4.5, -6.6, 2.5), ramp(t, 31, 35)),
                (2.1, 1.5, 0.9),
                36,
                tuple(self.cup_at),
                3.0,
            )
        elif camera == "close":
            look(
                (CX + 2.2, -6.4, z + 2.8),
                (CX + 0.2, CY, z + 1.1),
                40,
                (CX, CY, z + 1),
                3.0,
            )
        elif camera == "sky":
            look(
                (0.6, -4, 4.0),
                tuple(self.BALL + Vector((-0.6, 0, -0.2))),
                mix(80.0, 105.0, ramp(t, 47, 49)),
                tuple(self.BALL),
                5.0,
            )
        elif camera == "heir":
            k = ramp(t, 58, 60)
            look(
                mix((0.9, -9.6, 4.6), (1.2, -8.2, 4.3), k),
                mix((1.4, 4, 2.7), (1.7, 4, 3.0), k),
                34,
                (1.4, 1.4, 2.8),
                5.0,
            )
        elif camera == "notice":  # the camera looks up together with the drop
            look(
                wide,
                (0.9, 4, mix(-0.7, 2.3, ramp(t, 45.65, 46.3))),
                34,
                (CX, CY, z),
                4.0,
            )
        else:
            k = ramp(t, 39, 42) * (t < 45)
            look(
                mix(wide, (0.0, -9.0, 4.4), k),
                mix(to, (0.2, 4, 1.7), k),
                34,
                (CX, CY, z),
                4.0,
            )


SETS = {"city": City, "door": Door, "ear": Ear, "trumpet": Trumpet, "crater": Crater}
