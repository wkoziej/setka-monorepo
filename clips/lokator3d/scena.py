"""The same story in 3D. The tracks come from the 2D clip (historia.py). Here they get depth."""

import math

import dom
import dom3d
from czas import blend, ramp, track
from dom3d import CAGE_Z, FLOOR, PLACE, POT
from historia import (
    BIRD,
    CAMERA,
    CUTS,
    FEATHER,
    LOOSEN,
    NAIL,
    ROOM,
    STEP,
    WRENCH,
    bird_at,
    feather_at,
    hand_of,
    house_at,
    legs,
    on_pot,
    outside,
    pot,
    spout_of,
    tenant_at,
    with_wrench,
)
from karton import Theatre
from papier import BLACK, BLUE, RED, curve
from postac import tenant

LENS = 60.0
SENSOR = 36.0
F = FLOOR
NAIL_Z = dom3d.BACK + 0.2

# The camera of the 3D clip: turn to the side, height angle. It moves only when it says something.
ORBIT = [
    (0, {"yaw": 0.0, "pitch": 2.0}),
    (2.0, {"yaw": 7.0, "pitch": 5.0}, 0.6),
    (6.3, {"yaw": 12.0, "pitch": 4.0}, 0.0),
    (6.68, {"yaw": 6.0, "pitch": 5.0}, 0.0),
    (9.3, {"yaw": -6.0}, 1.5),  # the frame stands off the wall
    (10.0, {"yaw": 16.0, "pitch": 7.0}, 0.0),
    (12.15, {"yaw": 24.0}, 1.8),
    (12.2, {"yaw": 8.0, "pitch": -3.0}, 0.0),
    (13.0, {"yaw": 20.0, "pitch": 5.0}, 0.0),
    (13.42, {"yaw": 14.0, "pitch": -4.0}, 0.0),
    (14.12, {"yaw": 4.0, "pitch": -4.0}, 0.0),
    (14.36, {"yaw": 14.0, "pitch": -4.0}, 0.0),
    (14.6, {"yaw": 18.0, "pitch": 5.0}, 0.0),
    (14.9, {"yaw": 5.0, "pitch": 5.0}, 0.0),
    (15.38, {"yaw": 14.0, "pitch": 6.0}, 0.0),
    (17.9, {"yaw": 22.0}, 1.5),
    (18.0, {"yaw": -5.0, "pitch": 5.0}, 0.0),
    (20.65, {"yaw": -10.0, "pitch": 3.0}, 0.6),
    (21.4, {"yaw": -6.0, "pitch": 0.0}, 0.0),
    (22.06, {"yaw": -18.0, "pitch": 3.0}, 0.0),
    (23.2, {"yaw": -9.0}, 1.0),  # the bars go past his face
    (24.5, {"yaw": -4.0, "pitch": 4.0}, 0.3),
    (26.0, {"yaw": 18.0, "pitch": 6.0}, 0.0),
    (26.65, {"yaw": 5.0, "pitch": 6.0}, 0.4),
    (29.3, {"yaw": 0.0}, 0.5),
    (30.5, {"yaw": 16.0, "pitch": 5.0}, 0.0),
    (30.76, {"yaw": 14.0, "pitch": 9.0}, 0.0),
    (31.45, {"yaw": 10.0, "pitch": 4.0}, 0.0),
    (32.42, {"yaw": 0.0, "pitch": 5.0}, 0.0),
    (33.35, {"yaw": -6.0, "pitch": 5.0}, 0.0),
    (34.55, {"yaw": 8.0, "pitch": 7.0}, 0.8),
    (35.85, {"yaw": 4.0, "pitch": 4.0}, 0.35),
    (36.85, {"yaw": -8.0, "pitch": 4.0}, 0.0),
    (38.0, {"yaw": 12.0, "pitch": 5.0}, 0.0),
    (40.7, {"yaw": 9.0, "pitch": 4.0}, 0.7),
]


def view(t, bx, by):
    """Centre, distance, angles. The picture is as wide as in 2D at the depth of the target."""
    cx, cy, width = track(CAMERA, t)["at"]
    close = ramp(t, 39.95, 40.7)  # the last picture stays nearer to him and the bird
    cx, cy, width = cx + 0.15 * close, cy + 0.12 * close, width * (1 - 0.07 * close)
    o = track(ORBIT, t)
    near = t < 2 or 14.12 <= t < 14.36  # the face of the house
    z = 0.4 if near else -0.4
    if outside(t) or t >= 38:
        z = 0.0
    return {
        "at": (cx + bx, cy + by, z),
        "width": width,
        "dist": width * LENS / SENSOR,
        "yaw": o["yaw"],
        "pitch": o["pitch"],
    }


def puppet(p, s, t, z, yaw=0.0):
    """The tenant is a relief of thin cardboard. He turns a little towards the camera."""
    cup_here = s["prop"] == "cup"
    if cup_here:
        s = {**s, "prop": None}
    x = p.frame.out((s["x"], 0))[0]
    with p.stage(z, 0.03, yaw * s["face"], (x, z)):
        start = tenant(p, s, t)
    if cup_here:
        hx, hy = hand_of(s)
        dom3d.cup(p, hx + s["face"] * 0.11, hy - 0.02, z + 0.16, 0.74)
    return start


def yarn(p, pts, r=0.011):
    """The thread of the sweater goes through the whole house."""
    flat = curve([q[:2] for q in pts], 5)
    n = len(pts) - 1
    way = []
    for i, (x, y) in enumerate(flat):
        k = i / 5
        a, b = pts[min(n, int(k))], pts[min(n, int(k) + 1)]
        way.append((x, y, a[2] + (b[2] - a[2]) * (k % 1)))
    p.tube(way, r, RED, 5)


def floor_thread(p, start, z, taut):
    if taut:
        p.tube([(*start, z), (*NAIL, NAIL_Z)], 0.011, RED, 5)
        return
    dx = NAIL[0] - start[0]
    low = F + 0.012
    yarn(
        p,
        [
            (*start, z),
            (start[0] + dx * 0.08, low + 0.03, z + 0.08),
            (start[0] + dx * 0.25, low, z + 0.2),
            (start[0] + dx * 0.5, low, z + 0.02),
            (start[0] + dx * 0.8, low, NAIL_Z + 0.25),
            (NAIL[0] - 0.03, low + 0.08, NAIL_Z + 0.03),
            (*NAIL, NAIL_Z),
        ],
    )


def bird_in_3d(t, s):
    """The ceiling has depth, so the bird flies a little lower than in 2D."""
    b = bird_at(t, s)
    x, y = b["at"]
    if t < 30 and y > 3.0:
        b["at"] = (x, 3.0 + (y - 3.0) * 0.4)
    return b


def paint_bird(p, s, t, z):
    b = bird_in_3d(t, s)
    if b["size"] < 0.05:
        return
    a, c = track(BIRD, t - 0.02)["at"], track(BIRD, t + 0.02)["at"]
    flies = math.dist(a, c) > 0.012 and not 19.25 <= t < 20.75
    song = (19.4 < t < 21.35 or t > 39.6) and (t * 4) % 1 < 0.5
    flap = int(t * 30) % 2 == 0 if flies else None
    with p.stage(z, 0.05):
        dom.bird(p, *b["at"], b["size"], b["fade"], b["face"], flap, song, t)


BIRD_Z = [  # its way from the window to the hand, to the cage, back, and at last to his knee
    (0, {"z": dom3d.BACK + 0.2}),
    (19.25, {"z": PLACE + 0.12}, 0.5),
    (20.7, {"z": CAGE_Z - 0.03}, 0.0),
    (23.5, {"z": 0.02}, 0.15),
    (23.98, {"z": dom3d.BACK + 0.2}, 0.44),
    (38.85, {"z": 1.6}, 0.0),
    (39.35, {"z": 0.5}, 0.5),
]


def repair(p, s, h, t, tt, body, knee, sole, z):
    """The knee with its bolt, and the tenant when he works on it."""
    with p.at(*body, seed="repair"):
        dom3d.bolt(p, knee, h["bolt"], z + 0.03)
        beat = (t * 4) % 1
        with p.stage(z + 0.08, 0.02):
            if 11.2 < t < 12.45 and beat < 0.5:
                dom.rays(p, knee, 0.42, 0.72, BLACK, (-40, 0, 40, 140, 180, 220))
            if 12.8 < t < 13:
                dom.rays(p, knee, 0.36, 0.56, "#F3EAD7", (60, 100, 140, 180))
            if 14.42 < t < 15.1 or 15.9 < t < 16.4:
                dom.rays(p, knee, 0.4, 0.85, BLACK, range(20, 380, 45))
        with p.stage(z + 0.18, 0.04):
            if 38 <= t < 38.5:
                dom.wrench(p, knee, h["wrench"], LOOSEN)
            if 13.7 <= t < 14.6:
                dom.wrench(p, knee, h["wrench"], WRENCH)
        if 12.2 <= t < 15.1:
            dom3d.rope_ladder(p, 2.2, 0.1, -1.6, z - 0.2)
        if not outside(t):
            return
        if 13.7 <= t < 14.6:
            s = with_wrench(s, h, t)
        elif 12.64 <= t < 12.8:  # one drop
            u = (t - 12.64) / 0.16
            p.ball(knee[0] + 0.16, knee[1] + 0.2 - 0.18 * u, z + 0.15, 0.04, BLACK)
        at = sole if t < 14.6 else (0.0, 0.0)
        with p.at(*at):
            start = puppet(p, s, tt, z)
            if t < 14.6:
                end = (2.5 - sole[0], 0.2 - sole[1])
                pts = [
                    (*start, z),
                    (start[0] + 0.4, start[1] - 0.1, z),
                    (end[0] + 0.12, end[1] - 0.5, z),
                    (*end, z + 0.1),
                ]
            else:
                pts = [
                    (*start, z),
                    (start[0] + 0.3, start[1] - 0.1, z),
                    (2.55, 0.0, z),
                    (2.5, 0.2, z + 0.1),
                ]
            yarn(p, pts)


def tenant_in_3d(t):
    """The tenant of the 2D clip. At the heart he stands completely inside the chamber."""
    s = tenant_at(t)
    if t < 36.85:
        s["x"] -= 0.26 * ramp(t, 35.46, 35.8)
    return s


def on_screen(v, camera):
    """Place in the picture: x from -0.5 to 0.5, y in the same units, and the distance."""
    x, y, z = (v[i] - camera["at"][i] for i in range(3))
    a, b = math.radians(camera["yaw"]), math.radians(camera["pitch"])
    x, z = x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a)
    y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
    w = camera["dist"] - z
    return x / w * LENS / SENSOR, y / w * LENS / SENSOR, w


def draw(t, drawing):
    """Cardboard for bar t, the camera, and the lights."""
    p = Theatre(boil=drawing // 4 % 3)
    step = t / drawing if drawing else 0
    tt = (drawing // 2) * 2 * step
    if any(tt < cut <= t for cut in CUTS):
        tt = t
    h, r = house_at(t), track(ROOM, t)
    if h["pour"]:
        h["kettle"] = 0
    s = tenant_in_3d(tt)
    bx = h["x"]
    bob = 0.09 * math.sin((bx + 14) / STEP * 2 * math.pi) if 10 < t < 15.1 else 0.0
    stand = dom.ground(bx) + dom.SOLE - 0.05 + bob
    by = blend(stand, dom.ground(bx) + 0.06, h["sit"]) + h["y"]
    camera = view(t, bx, by)
    cx = camera["at"][0]
    width = camera["width"]
    night = 26 <= t < 38
    sun = max(0.0, (t - 38) / 3) if t >= 38 else None
    wide = width > 5.2
    far = wide or outside(t) or t >= 38

    dom3d.backdrop(p, camera, night, width * 0.7, sun)
    if far:
        dom3d.ridge(p, cx, width * 0.9)

    def people():
        if 10 <= t < 12.2:
            dom3d.levers(p, t)
        if 18.72 <= t < 24.05:
            paint_bird(p, s, t, track(BIRD_Z, t)["z"])
        if r["cage"] > 0.02:
            dom3d.cage(p, r["cage"], r["bars"], 23.2 < t < 37.2)
        if t >= 24.6:
            f = track(FEATHER, t) if t >= 38 else feather_at(tt, s)
            held = 27.42 <= t < 27.98
            z = PLACE + 0.18 if held or 28.38 > t >= 27.98 else PLACE + 0.25
            if 27.98 <= t < 28.4:
                z = dom3d.BACK + 0.18
            with p.stage(z, 0.02):
                dom.feather(p, *f["at"], f["turn"])
        if t >= 38 or outside(t):
            return
        low = s["y"] < 1.7
        z = PLACE
        if 34.0 < t < 34.55:  # on the ladder he goes back to the hatch
            z = blend(
                PLACE,
                dom3d.LADDER_Z + 0.1,
                ramp(t, 34.0, 34.1) * (1 - ramp(t, 34.43, 34.55)),
            )
        start = puppet(p, s, tt, z)
        if t > 6.0 and low:
            yarn(
                p,
                [
                    (*start, z),
                    (start[0] * 0.5 + 0.2, s["y"] + 0.03, z - 0.1),
                    (0.36, 0.9, dom3d.LADDER_Z + 0.06),
                    (0.36, F, dom3d.LADDER_Z + 0.06),
                    (0.4, F + 0.3, -0.95),
                    (*NAIL, NAIL_Z),
                ],
            )
        elif t > 6.0:
            floor_thread(p, start, z, 6.2 < tt < 6.6)
        if h["pour"]:
            x, y, turn = pot(h["pour"])
            with p.at(x, y, turn):
                dom3d.kettle(p, 0.0, 0.0, POT)
            if h["pour"] > 0.95:
                x, y = spout_of(h["pour"])
                p.tube([(x, y, POT), (x - 0.02, y - 0.2, POT)], 0.018, BLUE, 6)
        if h["steam"] > 0.05:
            dom3d.steam(p, h["steam"], t)

    hips, soles = legs(h, t)
    sit = h["sit"]
    # Standing: the legs are under the box. Sitting: they hang in front of it, like a jointed toy.
    depth = [blend(-1.45, -0.05, sit), blend(-0.5, 0.66, sit)]
    knees = {}
    if far:
        for i in (0, 1):
            with p.at(bx, by, seed=f"leg{i}"):
                sole = (soles[i][0], soles[i][1] + (0 if sit else 0.05 - bob))
                knees[i] = dom3d.leg(p, hips[i], sole, depth[i])

    with p.at(bx, by, h["tilt"], seed=f"house{drawing // 6 % 2}"):
        dom3d.body(p, h, r, t, people)
        room_lamp = p.frame.out((0.0, 3.3))
        window = p.frame.out((1.48, 2.72))
        kitchen_lamp = p.frame.out((0.85, 1.6))
        burner = p.frame.out((1.42, 0.98))
        heart = p.frame.out((-1.1, 1.0))
        b = bird_in_3d(t, s)
        bird = p.frame.out(b["at"])
        joy = min(1.0, b["size"] / 0.55) * (1 - b["fade"])
    if t >= 10 and knees:
        repair(p, s, h, t, tt, (bx, by), knees[1], soles[1], depth[1])
    helps = 30.4 < t < 31.45 or 34.4 < t < 35.8
    if h["hand"] and (wide or helps):
        hx, hy = h["hand"]
        if h["pour"]:
            hx, hy = on_pot(h["pour"], 0.0, 0.55)
            hy += 0.2
        rub = (0.17 if t < 18 else 0.0) * math.sin(t * math.pi * 4)
        with p.at(bx, by, seed="arm"), p.stage(0.12 if helps else 0.85, 0.09):
            dom.arm(p, (2.45, 2.5), (hx + rub, hy))
    if t >= 38:
        z = depth[1] - 0.25
        if t < 38.55:
            s = with_wrench(s, h, t)
        with p.at(bx, by, seed="knee"):
            start = puppet(p, s, tt, z)
            yarn(
                p,
                [
                    (*start, z),
                    (1.92, 0.7, 0.1),
                    (1.96, 1.8, 0.1),
                    (1.4, F + 0.05, 0.1),
                    (0.6, F + 0.1, -0.5),
                    (*NAIL, NAIL_Z),
                ],
            )
            paint_bird(p, s, t, track(BIRD_Z, t)["z"])
    lights = {
        "room": (*room_lamp, -0.35),
        "kitchen": (*kitchen_lamp, -0.25),
        "window": (*window, dom3d.BACK + 0.3),
        "bird": (bird[0] - 0.15, bird[1] + 0.35, track(BIRD_Z, t)["z"] + 0.7),
        "joy": joy,
        "blinds": r["blinds"],
        "burner": (*burner, POT),
        "fire": h["boil"],
        "heart": (*heart, 0.1),
        "night": night,
        "end": t >= 38,
    }
    return p, camera, lights
