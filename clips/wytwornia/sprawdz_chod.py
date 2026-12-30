# ABOUTME: Test in Blender: while a giant walks, a standing foot stays on its place and a lifted foot goes where the film says.
# ABOUTME: Usage: blender -b --factory-startup --python-exit-code 1 -P sprawdz_chod.py
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import olbrzym as o
import bpy
import ciag
import importlib
import numpy as np

LAST, SIZE = 60, 5.0
CASES = {"piechur": ("l", "p"), "miotlarz": (0, 2), "nosiciel": (0, 1), "blaszak": ("l", "p")}  # fmt: skip

for name, (moving, standing) in CASES.items():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    module = importlib.import_module(name)
    reach = o.GAIT[name][1]
    far, high = 0.8 * reach.front * SIZE, 0.6 * reach.up * SIZE
    t = lambda i: (i - 1) / (LAST - 1)
    down = lambda i: 0.2 * SIZE
    o.giant(module, LAST, (3, 7, 0), 90, SIZE, body=lambda i: 0.3 * far * t(i), feet={moving: lambda i: (far * t(i), high * np.sin(np.pi * t(i)))}, down=down, bend=(lambda i: 5 * t(i)) if name in o.CARRIER else None, legal=ciag.Range(9, 9, 9))  # fmt: skip
    ankle = lambda leg: module.LEGS[leg].parts[2]
    rows = []
    for i in (1, 30, 60):
        bpy.context.scene.frame_set(i)
        rows.append((i, o.joint(ankle(moving)), o.joint(ankle(standing))))
    first, stand = rows[0][1], rows[0][2]
    slip = max(np.abs(q[2] - stand).max() for q in rows)
    miss = max(np.abs(q[1] - first - (0, far * t(q[0]), high * np.sin(np.pi * t(q[0])))).max() for q in rows)  # fmt: skip
    print(f"WALK {name}: standing foot slips {slip:.3f} m, moving foot misses {miss:.3f} m")  # fmt: skip
    assert slip < 0.02 * SIZE and miss < 0.02 * SIZE, name
print("WALK all good")
