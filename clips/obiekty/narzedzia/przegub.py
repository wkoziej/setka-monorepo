# ABOUTME: Joints of legs: hooks bend a soft mesh round an empty, step() gives the angles for a place of the foot.
# ABOUTME: A film writes: for part, turn in przegub.step(piechur.LEGS["l"], -0.5, 0.3).items() and adds turn to the rest.
import cmath
from dataclasses import dataclass

import numpy as np

LEVELS = 64  # steps of the weight in a vertex group


@dataclass(frozen=True)
class Leg:
    """Leg with two bones in the metres of the model.

    parts: hip, knee, foot; the foot can be None. thigh and shin: (along, up) from joint to joint, at rest.
    along is the local y for the axis 0 and the local x for the axis 1. front: -1 when the knee goes to -along.
    base: turn that brings the hip from its rest to the pose of these bones.
    """

    parts: tuple
    thigh: tuple
    shin: tuple
    front: int = -1
    axis: int = 0
    base: tuple = (0, 0, 0)


def angle(a, b):
    """Turn from b to a in degrees, from -180 to 180."""
    return np.degrees(cmath.phase(a / b))


def step(leg, along=0.0, up=0.0):
    """Turns {part: (x, y, z) in degrees}, added to the rest, that move the foot by (along, up).

    The sole stays flat. A body that goes down by d with its feet on the ground has up = d.
    A place too far away gives a straight leg.
    """
    a, b = complex(*leg.thigh), complex(*leg.shin)
    to = a + b + complex(along, up)
    long, low = abs(a) + abs(b), abs(abs(a) - abs(b))
    d = np.clip(abs(to), low, long)
    inner = np.arccos(np.clip((abs(a) ** 2 + d**2 - abs(b) ** 2) / (2 * abs(a) * d), -1, 1))  # fmt: skip
    way = to / abs(to)
    knee = abs(a) * way * cmath.rect(1, leg.front * inner)
    hip, shin = angle(knee, a), angle(d * way - knee, b)
    out = {}
    for part, turn in zip(leg.parts, (hip, shin - hip, -shin), strict=True):
        if part:
            row = [0.0, 0.0, 0.0]
            row[leg.axis] = float(turn if leg.axis == 0 else -turn)
            out[part] = tuple(row)
    out[leg.parts[0]] = tuple(np.add(out[leg.parts[0]], leg.base).tolist())
    return out


def between(x, a, b):
    """0 before a, 1 after b, soft between them."""
    x = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def hook(mesh, joint, weight):
    """The vertices of the mesh follow the joint, an empty below the parent of the mesh. weight: 0 to 1 for each vertex.

    Two hooks on one mesh must not share vertices: the second one would turn them twice.
    """
    import bpy

    bpy.context.view_layer.update()
    group = mesh.vertex_groups.new(name=joint.name)
    level = np.rint(np.clip(weight, 0, 1) * LEVELS).astype(int)
    for q in range(1, LEVELS + 1):
        rows = np.flatnonzero(level == q)
        if len(rows):
            group.add(rows.tolist(), q / LEVELS, "REPLACE")
    bend = mesh.modifiers.new(joint.name, "HOOK")
    bend.object, bend.vertex_group = joint, group.name
    bend.falloff_type = "NONE"
    bend.matrix_inverse = joint.matrix_world.inverted() @ mesh.matrix_world
