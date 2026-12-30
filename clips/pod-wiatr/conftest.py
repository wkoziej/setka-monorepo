# ABOUTME: Stands in for the modules that exist only inside Blender, so that the pure numpy parts can be tested.
# ABOUTME: Used by pytest only.
import sys
from unittest.mock import MagicMock

for name in (
    "bpy",
    "bmesh",
    "mathutils",
    "mathutils.noise",
    "mathutils.bvhtree",
    "bpy_extras",
    "bpy_extras.object_utils",
):
    sys.modules.setdefault(name, MagicMock())
