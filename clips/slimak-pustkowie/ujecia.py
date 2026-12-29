# ABOUTME: The ten shots of the wasteland snail film. Each function builds one shot of plan.BARS.
# ABOUTME: Road places are (x ahead of the hero, y to his left); the hero drives with ruch.V.
import numpy as np

import dzbany
import dziecko
import forma as f
import helm
import jajonosz
import jazda
import jezdziec
import kit as k
import motor
import olbrzym
import plan
import ruch as r
import swiat
import wiertacz
import zakapturzony

FILM = {"brush": 3, "grain": 0.02}


# --- common parts ---
def lights(warm="#FFEBCB", back="#E6DDBE", cold="#A9D2DA", power=1.0, at=(0, 0)):
    x, y = at
    k.lamp("key", (x - 4, y - 10, 15), (x + 0.5, y, 3.0), 3300 * power, warm, 5)
    k.lamp("rim", (x - 9, y + 8, 7), (x, y, 4), 1300 * power, back, 5)
    k.lamp("cold", (x - 9, y - 7, 8), (x, y, 4.5), 420 * power, cold, 5)


def on_road(x, y, z=0.0, heading=jazda.HEADING):
    """Road place to world place, when the hero is at the origin."""
    a = np.radians(heading)
    return (x * np.cos(a) - y * np.sin(a), x * np.sin(a) + y * np.cos(a), z)


def drive(frame, wheels, last, way, side):
    """A rider beside the hero: way(i) is how far he is ahead. wheels: [(name, radius)]."""
    k.act(
        frame, last, loc=lambda i: on_road(way(i), side(i) if callable(side) else side)
    )
    for name, radius in wheels:
        motor.roll(name, radius, lambda i: way(i) + r.V * (i - 1), last)


def land(last, heading=jazda.HEADING):
    """Things below this empty stand on the ground and stay behind the hero. Local x = the road."""
    root = k.empty("land", rot=(0, 0, heading))
    k.act(root, last, loc=lambda i: on_road(-r.V * (i - 1), 0, 0, heading))
    return root


def pass_by(frame, last, start, heading):
    """The hero drives through a picture with a still camera. start: his world place at frame 1."""
    root = k.empty("pass", rot=(0, 0, heading - jazda.HEADING))
    frame.parent = root
    a = np.radians(heading)
    way = np.array((np.cos(a), np.sin(a), 0)) * r.V
    k.act(root, last, loc=lambda i: tuple(np.array(start) + way * (i - 1)))
    return root


def look(last, *keys):
    """The hero turns his head: keys are (frame, (tilt, pitch, turn)) in degrees."""
    k.act(k.obj("gaze"), last, rot=lambda i: r.between(i, list(keys)))


# --- the room with the window; the same in the first and in the last shot ---
EYE = (0, -17, 5)  # the camera of the first frame
SUN = (0.06, 0.02, 0.27)  # place and radius of moon and sun on the screen at the cut
DOWN = 0.17  # height of the picture centre above the horizon, in parts of the width
RUIN_LENS = 70


def rise(distance, lens):
    return DOWN * 36 / lens * distance


THROUGH = (0, 21, 5)  # the camera at the end of the first shot


def room():
    far = "#5A4A38"
    k.sky(
        [
            (0, far),
            (0.05, "#54493C"),
            (0.14, "#3E4348"),
            (0.3, "#222B36"),
            (0.5, "#0E1218"),
        ],
        fill="#7E8CA0",
        fill_strength=0.4,
    )
    k.ground(["#3E2E24", "#6A5442", "#8E7660"], far, near=45, end=170, dunes=0.4)
    k.add("pebbles", f.pebbles(5000, (-30, 30, 4, 70), (0.02, 0.25), seed=6),
          k.paint("grit", ["#2B201A", "#5A4638", "#8A745E"], scale=2))  # fmt: skip
    swiat.window().location = (0, 0, EYE[2])
    aim = (0, THROUGH[1] + 10, THROUGH[2] + rise(10, RUIN_LENS))
    place, size = r.on_screen(THROUGH, aim, RUIN_LENS, *SUN, 40)
    swiat.disc(
        "moon",
        size,
        place,
        ["#F6F1DA", "#FBF6E2", "#F1F1E2", "#C9D7DC", "#6E8DA8"],
        streaks=0.3,
    )
    k.lamp("room", (-5, -10, 11), (0, 0, 5), 1500, "#FFE3C2", 3)
    k.lamp("outside", (12, 2, 22), (2, 26, 4), 9000, "#DCE6EE", 8)
    k.lamp("low", (-16, 12, 6), (0, 26, 4), 2200, "#E9C99A", 6)
    return aim


def okno():
    last = plan.length("okno")
    aim = room()
    cam = k.camera(EYE, (0, 0, EYE[2]), 50)

    def go(i):
        """Still for a beat, through the window at the second bar, then slower."""
        t = min(max((i - 16) / (last - 16), 0), 1)
        return t * t * (2.2 - 1.2 * t)

    def place(i):
        return tuple(a + (b - a) * go(i) for a, b in zip(EYE, THROUGH))

    def target(i):
        _, y, z = place(i)
        return (0, y + 10, z + (aim[2] - THROUGH[2]) * r.ease(i, 40, last - 4))

    k.film(
        cam, last, place, target, lambda i: 50 + (RUIN_LENS - 50) * r.ease(i, 45, last)
    )
    return FILM


def ruin_view(moon=False):
    """The same picture at sunset and at night: the camera, the ruin and the disc behind it."""
    far = "#3A3F4C" if moon else "#8A2230"
    if moon:
        k.sky([(0, far), (0.06, "#39404F"), (0.16, "#2A3242"), (0.3, "#1A212E"), (0.5, "#0C1018")],
              fill="#8FA3C0", fill_strength=0.42)  # fmt: skip
        k.ground(["#3A3C46", "#5B5D68", "#8A8C96"], far, near=110, end=280, dunes=0.3)
    else:
        k.sky([(0, far), (0.04, "#8E2736"), (0.10, "#6B3A5C"), (0.18, "#434E8C"), (0.33, "#2C4B86"), (0.5, "#28344E")],
              fill="#7C7A9E", fill_strength=0.4)  # fmt: skip
        k.ground(["#6E3A1C", "#99592A", "#BE7E40"], far, near=110, end=280, dunes=0.3)
    eye, ahead = (0, -95, 3.5), 115
    aim = (0, eye[1] + ahead, eye[2] + rise(ahead, RUIN_LENS))
    place, size = r.on_screen(eye, aim, RUIN_LENS, *SUN, 330)
    if moon:
        swiat.disc(
            "moon",
            size,
            place,
            ["#E9E6D4", "#F6F1DC", "#E9EAE0", "#B6C7D2", "#5C7A98"],
            streaks=0.3,
            bottom=(far, 0.24, 0.45),
        )
    else:
        swiat.disc(
            "sun",
            size,
            place,
            ["#C8421A", "#DE6A1C", "#EC8A26", "#F09A30", "#F2A83E"],
            streaks=0.45,
            bottom=(far, 0.24, 0.5),
        )
    swiat.ruin(None, (3, 20, 0), -32, frost=moon)
    cam = k.camera(eye, aim, RUIN_LENS)
    return cam, eye, aim


def roof(x, y, z=0.0):
    """Place on the roof of the ruin, in its own axes."""
    return (x, y, swiat.ROOF + z)


def pale_shell(
    name, radius, parent, loc, rot=(0, 0, 0), colors=("#6A5A48", "#A3937A", "#D2C5A6")
):
    skin = k.paint(
        name, list(colors), scale=1.0, ribs=0.9, rib_rate=26, rough=0.5, coat=0.2
    )
    form = f.shell(
        radius,
        turns=3.4,
        growth=2.3,
        deep=1.0,
        spire=0.3,
        end=-1.1,
        relief=f.folds(14, 0.03, 4),
    )
    return k.add(name, form, skin, parent, loc=loc, rot=rot)


def bow(o, points, way, fn, last):
    """Bends a horn of the child as a whole, more at the tip; its thick root stays."""
    place = k.places(o)
    far = np.linalg.norm(place - np.array(points[0][:3]), axis=1)
    k.bend(o, f"bow_{len(o.data.shape_keys.key_blocks) if o.data.shape_keys else 0}",
           (k.ease(far, 0.3, 3.4) ** 1.3)[:, None] * np.array(way, float), fn, last)  # fmt: skip


def swiatynia():
    last = plan.length("swiatynia")
    ruin_view()
    pale_shell("first_shell", 1.5, k.obj("ruin"), roof(-3.2, -2.5, 1.2))
    frame = jezdziec.figure()
    jazda.road(("#3A1E12", "#6E3F20", "#A86C38"), air="#C98A50")
    pass_by(frame, last, (-20, -14, 0), -6)
    k.lamp("sunset", (-45, -50, 38), (3, 20, 9), 120000, "#FFB987", 16)
    k.lamp("behind", (30, 60, 30), (3, 20, 14), 60000, "#FF9A4A", 14)
    return FILM


def jazda_():
    last = plan.length("jazda")
    jezdziec.build()
    cam = k.obj("camera")
    # from the hub of the rear wheel to the whole rider
    k.film(
        cam,
        last,
        lambda i: r.between(
            i, [(1, (-3.6, -9.5, 1.0)), (last + 20, (5.2, -14.5, 1.9))]
        ),
        lambda i: r.between(i, [(1, (-1.0, 0, 2.1)), (last + 20, (1.4, 0, 3.9))]),
        lambda i: 35,
    )
    return FILM


def wyscig():
    last = plan.length("wyscig")
    far = "#C9A08C"
    k.sky([(0, far), (0.05, "#BF8C84"), (0.13, "#A96C6C"), (0.25, "#98503F"), (0.4, "#7E3423")],
          fill="#B69A94", fill_strength=0.42)  # fmt: skip
    k.ground(
        ["#7A6450", "#A28A6C", "#C4AE8A"],
        far,
        scroll=jazda.scroll(),
        near=34,
        end=90,
        dunes=0,
        bump=0.05,
    )
    jezdziec.figure()
    jazda.road(air="#D9BC9C")
    lights("#FFE6CC", "#F0C9A8")
    lights("#FFE6CC", "#F0C9A8", power=0.45, at=(11, -10))

    k_wheels = lambda c: [(f"{c}_rear", motor.WHEEL), (f"{c}_front", motor.WHEEL)]
    racer = wiertacz.figure()
    drive(
        racer,
        k_wheels("w"),
        last,
        lambda i: -27 + 50 * r.ease(i, -25, 135),
        lambda i: -6.5,
    )
    fat = jajonosz.figure(with_egg=False)
    LOOSE = 181  # the last bar

    def way(i):
        return r.between(i, [(70, -27.0), (165, 11.0), (195, 11.8), (285, 55.0)])

    drive(fat, k_wheels("j"), last, way, lambda i: -5.5)
    # the egg leaves the motorcycle, bounces and stays behind
    x, _, z = jajonosz.EGG_AT
    high = r.fall(z - jajonosz.EGG_SIZE[1], LOOSE, up=0.2)
    place, turn, speed, angle = [], [], 0.05, 0.0
    for i in range(1, last + 1):
        if i <= LOOSE:
            place.append(way(i) + x)
        else:
            t = i - LOOSE
            speed = (
                0.1 - 0.0052 * t
            )  # relative to the hero: slower and slower on the ground
            place.append(place[-1] + max(speed, -r.V))
            angle += 7.5 - 0.03 * t
        turn.append(angle)
    egg = jajonosz.egg(k.empty("egg_road", rot=(0, 0, jazda.HEADING)))

    def height(i):
        a = np.radians(turn[i - 1])
        radius, half = jajonosz.EGG_SIZE
        rest = np.hypot(radius * np.sin(a), half * np.cos(a))
        shake = 1.2 * r.heave(i, 11) if i <= LOOSE else 0
        return rest + high(i) + shake

    k.act(
        egg,
        last,
        loc=lambda i: (place[i - 1], -5.5 - 3.5 * r.ease(i, LOOSE, 205), height(i)),
        rot=lambda i: (0, turn[i - 1], 0),
    )
    look(
        last,
        (150, (0, 0, 0)),
        (186, (0, 6, -22)),
        (215, (0, 10, -30)),
        (235, (0, 0, 0)),
    )
    cam = k.camera((4.5, -35, 3.2), (4.5, 0, 4.3), 45)
    k.film(
        cam,
        last,
        lambda i: (4.5, -35 + 0.5 * r.ease(i, 1, last), 3.2),
        lambda i: (4.5, 0, 4.3 - 0.6 * r.ease(i, 175, 225)),
    )
    return FILM


def jajo():
    last = plan.length("jajo")
    far = "#A98B70"
    k.sky([(-0.2, "#A07F68"), (0, far), (0.08, "#A08A74"), (0.25, "#7F7F7A"), (0.45, "#5F6C70")],
          fill="#9FA6B4", fill_strength=0.7)  # fmt: skip
    k.ground(
        ["#7C5B48", "#93705A", "#A57F65", "#B58D6F"],
        far,
        near=24,
        end=110,
        dunes=0.3,
        bump=0.07,
        streaks=1.0,
    )
    grit = k.paint("grit", ["#5B4A40", "#B07A4C", "#D9C6AE"], scale=3)
    k.add(
        "pebbles_near", f.pebbles(9000, (-14, 18, -10, 26), (0.01, 0.07), seed=4), grit
    )
    k.air(far, 60, 300, 0.8)
    swiat.ruin(None, (-46, 215, 0), 25)
    k.air()
    # the hero does not stop
    frame = jezdziec.figure()
    jazda.road(stones=False, air="#C9A27C")
    pass_by(frame, last, (-15, 21, 0), -4)

    # --- the egg rolls in, rocks and stands ---
    radius, half = jajonosz.EGG_SIZE
    STOP = 58
    BLOWS = [(91, 5), (106, 8), (121, 12)]

    def roll(i):
        """Angle in degrees; 0 is upright."""
        if i < STOP:
            return -720 * (1 - i / STOP) ** 1.7 * 0.75
        return r.ring_down(i, [(STOP, 16)], 13, 0.3)

    def stand(i):
        a = np.radians(roll(i))
        return np.hypot(radius * np.sin(a), half * np.cos(a))

    nest = k.empty("nest")
    k.act(
        nest,
        last,
        loc=lambda i: (np.radians(roll(i)) * 1.25, 0, stand(i)),
        rot=lambda i: (
            0.7 * r.ring_down(i, BLOWS, 6, 1.2),
            roll(i) + r.ring_down(i, BLOWS, 7, 0.9),
            0,
        ),
    )
    shell = jajonosz.egg_paint()
    WHOLE = 90  # until here the egg has no crack
    k.show(k.add("egg_whole", f.egg(radius, half), shell, nest), last, until=WHOLE)
    low = k.add("egg_low", f.eggshell(radius, half, upper=False), shell, nest)
    k.show(low, last, WHOLE + 1)
    hinge = k.empty("hinge", nest, loc=(-0.95, 0.35, 0.35))
    cap = k.add(
        "egg_cap",
        f.eggshell(radius, half, upper=True),
        shell,
        hinge,
        loc=(0.95, -0.35, -0.35),
    )
    k.show(cap, last, WHOLE + 1)
    OPEN = 121
    k.act(
        hinge,
        last,
        loc=lambda i: r.between(
            i,
            [
                (OPEN, (-0.95, 0.35, 0.35)),
                (OPEN + 9, (-1.7, 0.7, 1.9)),
                (OPEN + 24, (-2.6, 1.2, -0.75)),
            ],
        ),
        rot=lambda i: (
            0,
            -168 * r.ease(i, OPEN, OPEN + 24)
            + 10 * r.ring_down(i, [(OPEN + 24, 1)], 8),
            25 * r.ease(i, OPEN, OPEN + 24),
        ),
    )
    # --- the child ---
    JUMP, LAND = 168, 181
    TURN = (229, 260)
    stage = k.empty("child_stage")
    flip = k.empty("child_flip", stage)
    flip.scale = (-1, 1, 1)
    child = dziecko.figure()
    child.parent = flip
    SMALL = 0.35
    for part in child.children_recursive:
        if part.type == "MESH":
            k.show(part, last, WHOLE + 1)

    def ahead(i):
        out = 2.7 * r.ease(i, JUMP, LAND)
        chase = 3.4 * r.ease(i, LAND + 2, 226)
        back = -4.4 * max(i - TURN[1] - 2, 0) / 44 * r.ease(i, TURN[1], last)
        return out + chase + back

    def away(i):
        return 1.6 * r.ease(i, TURN[1], last + 10)

    def up(i):
        t = (i - JUMP) / (LAND - JUMP)
        hop = 4 * 1.55 * t * (1 - t) if 0 < t < 1 else 0
        crawl = 0.03 * abs(np.sin(i * 0.42)) * r.ease(i, LAND + 6, LAND + 12)
        return 0.32 * (1 - r.ease(i, JUMP, LAND)) + hop + crawl

    k.act(
        stage,
        last,
        loc=lambda i: (ahead(i), away(i), up(i)),
        rot=lambda i: (
            0,
            # it leans back to jump, forward in the chase and far forward when it brakes
            r.between(
                i,
                [
                    (155, 0.0),
                    (166, -8.0),
                    (174, 10.0),
                    (184, 0.0),
                    (195, 5.0),
                    (212, 5.0),
                    (225, 15.0),
                    (240, 0.0),
                ],
            )
            + 3 * r.ring_down(i, [(LAND, 1.5), (226, 1.5)], 8),
            -208 * r.ease(i, *TURN),
        ),
    )
    grow = lambda i: (
        SMALL * (0.8 + 0.2 * r.pop(i, OPEN, 6) + 0.18 * r.ease(i, OPEN + 20, last))
    )
    k.move(child, "scale", lambda i: (grow(i) * (1 + 0.25 * r.ring_down(i, [(LAND, 0.35)], 6)),) * 2
           + (grow(i) * (1 - r.ring_down(i, [(LAND, 0.35)], 6)),), None, last)  # fmt: skip
    blows = [(JUMP + 2, 1.0), (LAND, -1.3), (224, -2.2), (TURN[1], 0.8)]
    for j, points in enumerate(dziecko.HORNS):
        start = OPEN + 15 * j  # one horn on each beat
        base = np.array(points[0][:3])
        for name in (f"horn_{j}", f"fuzz_{j}"):
            o = k.obj(name)
            place = k.places(o)
            k.bend(
                o,
                "hidden",
                0.97 * (base + (0, 0, -0.5) - place),
                lambda i, s=start: 1 - r.pop(i, s),
                last,
            )
            root = k.ease(np.linalg.norm(place - base, axis=1), 0.2, 3.2)[:, None]
            # the horns answer late: +x is against the ride
            k.bend(o, "swing", root * (1.0, 0, -0.15),
                   lambda i, j=j: r.ring_down(i - 4 * j, blows, 12, 0.35) + 0.5 * r.ease(i, LAND, LAND + 12) * (1 - r.ease(i, 212, 222))
                   + 0.12 * r.wave(i, 3, 9 * j), last)  # fmt: skip
            k.bend(
                o,
                "side",
                root * (0, 0.5, 0),
                lambda i, j=j: 0.5 * r.wave(i, 2, 13 * j),
                last,
            )

    k.lamp("sun", (14, -9, 8), (0.5, 0, 1.2), 5200, "#FFB36B", 1.8)
    k.lamp("sky_light", (-9, -10, 10), (0.5, 0, 1.2), 1100, "#C9D4EA", 7)
    k.lamp("far_light", (-10, 4, 18), (0, 21, 3), 6000, "#FFD0A0", 6)
    cam = k.camera((0.8, -21, 1.7), (0.8, 0, 2.2), 65)
    pan = lambda i: r.between(i, [(150, 0.5), (222, 3.2), (252, 3.0), (last + 10, 0.8)])
    k.film(cam, last, lambda i: (pan(i), -21 + 2.0 * r.ease(i, 60, 125), 1.7),
           lambda i: (pan(i), 0, r.between(i, [(1, 2.5), (90, 2.5), (125, 2.1), (240, 2.1), (last, 2.5)])))  # fmt: skip
    return {"brush": 2, "grain": 0.02}


def morze():
    last = plan.length("morze")
    far = "#8D9A94"
    k.sky([(0, far), (0.04, "#84908A"), (0.12, "#767F74"), (0.3, "#666C62"), (0.5, "#50564F")],
          fill="#9DAAA6", fill_strength=0.55)  # fmt: skip
    k.ground(
        ["#33262A", "#594850", "#7E6D6C"],
        far,
        scroll=jazda.scroll(0),
        near=70,
        end=260,
        dunes=0,
        bump=0.05,
        streaks=0.2,
    )
    shore = land(last, 0)
    swiat.sea(shore, far, near=17)
    eye, aim = (1.5, -50, 3.0), (1.5, 0, 5.9)
    place, size = r.on_screen(eye, aim, 66, 0.03, 0.05, 0.155, 330)
    swiat.eclipse(size, place)
    rng = np.random.default_rng(5)
    for i in range(7):
        x, z, big = rng.uniform(5, 24), rng.uniform(14, 21), rng.uniform(1.0, 2.2)
        e = k.empty(
            f"flight_{i}",
            None,
            rot=(0, rng.uniform(-14, 4), rng.uniform(-25, 40)),
            size=big,
        )
        k.act(
            e,
            last,
            loc=lambda j, x=x, z=z, i=i: (
                x - 9 + 0.075 * j,
                55,
                z + 0.012 * j + 0.5 * r.wave(j, 1, 31 * i),
            ),
        )
        swiat.bird(f"bird_{i}", e)

    frame = jezdziec.figure()
    jazda.road(("#2B2224", "#54474A", "#8A7D78"), air="#A9A79C")
    turn = -jazda.HEADING
    side = k.empty("side", loc=(-5.2, 0, 0), rot=(0, 0, turn))
    frame.parent = side
    veiled = zakapturzony.figure()
    beside = k.empty("beside", rot=(0, 0, turn))
    veiled.parent = beside
    way = lambda i: 10.0 - 3.0 * r.ease(i, 1, last)
    k.act(beside, last, loc=lambda i: (way(i), -3.5, 0))
    for name in ("z_rear", "z_front"):
        motor.roll(name, motor.WHEEL, lambda i: way(i) + r.V * (i - 1), last)
    # the hero sees the birds; the veiled rider does not
    look(
        last,
        (55, (0, 0, 0)),
        (76, (0, -24, 34)),
        (118, (0, -30, 42)),
        (128, (0, -30, 42)),
        (141, (0, -8, 12)),
        (148, (0, -14, 20)),
        (168, (0, 0, 0)),
    )
    k.lamp("key", (-12, -16, 16), (0, 0, 3), 5200, "#EFEEDC", 7)
    k.lamp("rim", (4, 14, 9), (0, 0, 4), 3800, "#F6F4DF", 6)
    k.lamp("over_sea", (0, 5, 26), (0, 45, 0), 13000, "#FFF9E0", 20)
    cam = k.camera(eye, aim, 66)
    k.film(
        cam,
        last,
        lambda i: (eye[0] - 1.2 * r.ease(i, 1, last), eye[1], eye[2]),
        lambda i: (aim[0] - 1.2 * r.ease(i, 1, last), 0, aim[2]),
    )
    return FILM


def korowod():
    last = plan.length("korowod")
    far = "#C09A84"
    k.sky([(0, far), (0.035, "#AFA091"), (0.1, "#8C9690"), (0.22, "#748079"), (0.42, "#5C6A66")],
          fill="#9FA8A2", fill_strength=0.45)  # fmt: skip
    k.ground(
        ["#7C5148", "#A06D5E", "#BC8A74"],
        far,
        scroll=jazda.scroll(),
        near=40,
        end=170,
        dunes=0,
        bump=0.05,
    )
    jezdziec.figure()
    jazda.road(("#54362E", "#8C6050", "#C09A84"), air="#CDA690")
    trees = land(last)
    k.air(far, 30, 130, 0.65)
    for i, (x, high) in enumerate(
        ((30, 9), (52, 6), (71, 11), (90, 8), (118, 10), (140, 7), (163, 12))
    ):
        a = np.radians(jazda.HEADING)
        far_away = 62 + 8 * (i % 3)
        spot = (x - 40, far_away)
        swiat.cypress(
            f"tree_{i}",
            trees,
            (
                spot[0] * np.cos(a) + spot[1] * np.sin(a),
                -spot[0] * np.sin(a) + spot[1] * np.cos(a),
                0,
            ),
            high,
        )
    k.air()
    car = helm.figure()
    drive(car, [("h_rear", helm.ROLLER), ("h_front", helm.ROLLER)], last,
          lambda i: r.between(i, [(-30, -25.0), (45, 7.2), (88, 7.6), (165, 44.0)]), -2.6)  # fmt: skip
    nobody = dzbany.figure()
    drive(nobody, [("d_rear", motor.WHEEL), ("d_front", motor.WHEEL)], last,
          lambda i: r.between(i, [(55, -30.0), (134, 9.0), (last + 30, 10.0)]), -2.8)  # fmt: skip
    # eye to eye with the helmet, then at the free handlebar; there he does not move
    look(
        last,
        (22, (0, 0, 0)),
        (46, (0, 6, -34)),
        (84, (0, 6, -30)),
        (100, (0, 0, 0)),
        (112, (0, 0, 0)),
        (136, (0, -2, -36)),
        (last, (0, 0, -38)),
    )
    lights()
    lights(power=0.4, at=(11, -9))
    cam = k.camera((4.4, -31, 3.6), (4.4, 0, 4.4), 50)
    k.film(
        cam,
        last,
        lambda i: (4.4, -31 + 2.0 * r.ease(i, 1, last + 20), 3.6),
        lambda i: (4.4, 0, 4.4),
    )
    return FILM


def szron():
    last = plan.length("szron")
    cam, eye, aim = ruin_view(moon=True)
    ruin = k.obj("ruin")
    # who stopped, is on the roof now
    pale_shell("first_shell", 1.5, ruin, roof(-3.2, -2.5, 1.2))
    pale_shell(
        "shell_a",
        2.1,
        ruin,
        roof(1.6, -2.2, 1.7),
        (0, 12, 0),
        ("#3A4149", "#66706E", "#9AA091"),
    )
    pale_shell(
        "shell_b",
        1.5,
        ruin,
        roof(-0.9, -2.0, 1.2),
        (0, -20, 0),
        ("#5A3F36", "#8F6B58", "#C0A084"),
    )
    pale_shell("shell_c", 1.3, ruin, roof(4.5, -2.4, 1.1), (0, 25, 0))
    pale_shell(
        "shell_d",
        1.7,
        ruin,
        roof(0.2, -2.0, 3.5),
        (0, 8, 0),
        ("#7A705C", "#B5AA8E", "#E4DBC0"),
    )
    child = dziecko.figure()
    child.parent = ruin
    child.location, child.scale = roof(1.0, -2.2, 4.4), (0.62,) * 3
    child.rotation_euler = (0, 0, np.radians(12))
    # the horns bend over the edge, after the rider
    for j, points in enumerate(dziecko.HORNS):
        for name in (f"horn_{j}", f"fuzz_{j}"):
            bow(
                k.obj(name),
                points,
                (-1.5, -0.9, -0.9),
                lambda i, j=j: r.ease(i, 122 + 15 * j, 146 + 15 * j),
                last,
            )
            bow(
                k.obj(name),
                points,
                (-0.1, 0.25, 0),
                lambda i, j=j: r.wave(i, 2, 30 * j),
                last,
            )
    # empty motorcycles at the foot of the hill
    for rider, x, y, turn in ((wiertacz, -17.5, -3, 20), (jajonosz, 20.5, -4, 205)):
        parked = (
            rider.figure(False) if rider is wiertacz else rider.figure(False, False)
        )
        parked.location = (x, y, 0)
        parked.rotation_euler = np.radians((9, 0, jazda.HEADING + turn))
    frame = jezdziec.figure()
    jazda.road(("#2C2E38", "#4C4F5A", "#7E828E"), air="#8E95A4")
    pass_by(frame, last, (-20, -14, 0), -6)
    look(
        last, (50, (0, 0, 0)), (80, (0, -16, 40)), (118, (0, -18, 62)), (150, (0, 0, 0))
    )
    k.lamp("moonlight", (45, -45, 45), (3, 20, 10), 120000, "#C9DAF2", 16)
    k.lamp("behind", (-30, 60, 34), (3, 20, 16), 60000, "#DDE6F0", 14)
    top = (1.9, 20, swiat.ROOF + 5.9)
    go = lambda i: r.ease(i, 115, last - 35)
    k.film(cam, last, lambda i: (eye[0], eye[1], eye[2]), lambda i: tuple(a + (b - a) * go(i) for a, b in zip(aim, top)),
           lambda i: RUIN_LENS * (230 / RUIN_LENS) ** go(i))  # fmt: skip
    return FILM


# --- the giant ---
TINY = 0.018
SHELL = (3.5, 3.0, -0.9)  # radius, growth and end of its big shell, as in olbrzym.py


def on_shell(angle, out=0.0):
    """Place on the outer edge of the big shell and the slope there, in the axes of "back"."""
    radius, growth, end = SHELL
    q = lambda a: radius * growth ** (-(a - end) / r.TAU) + out
    a, b = np.radians(angle), np.radians(angle - 0.5)
    here, there = (np.array((q(t) * np.cos(t), q(t) * np.sin(t))) for t in (a, b))
    slope = np.degrees(np.arctan2(*(there - here)[::-1]))
    return (here[0], 0.0, here[1]), slope


def world_on_shell():
    """The ruin of the hero's world on the big shell of the giant."""
    back = k.obj("back")
    place, slope = on_shell(84, -0.02)
    hill = k.empty(
        "tiny_ruin",
        back,
        loc=np.add(place, (0, 0.12, 0)),
        rot=(-8, -slope, 0),
        size=TINY,
    )
    swiat.ruin(hill, (0, 0, 0), -32, globe=(120, 42))
    pale_shell("tiny_shell", 1.5, k.obj("ruin"), roof(-3.2, -2.5, 1.2))
    k.shrink(hill, TINY)
    return back


def odjazd():
    last = plan.length("odjazd")
    far = olbrzym.HORIZON
    k.sky([(0, far), (0.02, "#D0C190"), (0.07, "#A9AD84"), (0.16, "#8A917C"), (0.27, "#7F796B"), (0.36, "#6E625A")],
          fill="#87907F", fill_strength=0.42)  # fmt: skip
    k.ground(
        ["#33222F", "#59434A", "#7D6760"], far, near=36, end=100, dunes=0.5, bump=0.12
    )
    giant = olbrzym.figure()
    walk = lambda i: 0.0425 * (i - last)
    k.act(giant, last, loc=lambda i: (walk(i), 0, 0))
    back = world_on_shell()
    tiny = k.empty("tiny_hero", back, size=TINY)
    turn = k.empty("tiny_turn", tiny, rot=(0, 0, -jazda.HEADING))
    jezdziec.figure().parent = turn
    step = np.degrees(r.V * TINY / 2.25)
    angle = lambda i: 102.5 - step * i

    def ride(i):
        (x, _, z), _ = on_shell(angle(i), 0.004)
        return (
            x,
            -0.3,
            z - 0.065,
        )  # on the viewer's side of the ridge, before the ruin

    k.act(tiny, last, loc=ride, rot=lambda i: (12, -on_shell(angle(i))[1], 0))
    k.shrink(tiny, TINY)

    k.lamp("key", (-7, -11, 11), (-1.5, 0, 3.2), 3500, "#FFDFAC", 6)
    k.lamp("rim", (9, 9, 6), (0, 0, 4), 1000, "#E9DDBB", 5)
    k.lamp("cold", (-11, 5, 7), (-1, 0, 4), 420, "#A6D0CC", 5)
    near = np.array(back.location) + on_shell(95)[0] + (0, 0, 0.12)
    wide = np.array((0.6, 0, 4.75))
    START, END = 2.35, 31.0
    far_off = lambda i: START * (END / START) ** r.ease(i, 25, 165)
    part = lambda i: (
        (far_off(i) - START) / (END - START)
    )  # the ruin keeps its place on the screen

    def aim(i):
        x, y, z = near + (wide - near) * part(i)
        return (x + walk(i) * (1 - part(i)), y, z)

    def stand(i):
        x, y, z = aim(i)
        return (x, y - far_off(i), z + 0.1 * (1 - part(i)) - 2.05 * part(i))

    cam = k.camera(stand(1), aim(1), 60)
    cam.data.clip_start = 0.02
    k.film(cam, last, stand, aim)
    return FILM


def powrot():
    last = plan.length("powrot")
    room()
    giant = olbrzym.figure()
    world_on_shell()
    k.act(
        giant,
        last,
        loc=lambda i: (-1.5 + 0.1 * (i - 1) + 0.0004 * (i - 1) ** 2, 27, 0),
    )
    cam = k.camera(EYE, (0, 0, EYE[2]), 50)
    go = lambda i: r.ease(i, 5, last - 28)
    k.film(
        cam,
        last,
        lambda i: (0, EYE[1] + 15.5 * (1 - go(i)), EYE[2]),
        lambda i: (0, 40, EYE[2]),
    )
    return FILM


SHOTS = {
    name: globals().get(name + "_" if name == "jazda" else name) for name in plan.BARS
}
