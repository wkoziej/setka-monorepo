# ABOUTME: Shows a scene in the Blender window: a still in Cycles, an animation playing in EEVEE.
# ABOUTME: Usage: blender --factory-startup out/<name>.blend -P pokaz.py
import bpy

prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "OPTIX"
prefs.get_devices()
for d in prefs.devices:
    d.use = d.type == "OPTIX"
sc = bpy.context.scene
sc.cycles.use_preview_denoising = True
sc.cycles.preview_samples = 64
animated = any(o.animation_data for o in sc.objects)
if animated:
    sc.render.engine = "BLENDER_EEVEE"
    sc.eevee.taa_samples = 8
    sc.sync_mode = "FRAME_DROP"  # keeps the tempo of the music


def show():
    for window in bpy.context.window_manager.windows:
        for area in window.screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.region_3d.view_perspective = "CAMERA"
                space.overlay.show_overlays = False
                space.shading.type = "RENDERED"
        if animated and not window.screen.is_animation_playing:
            with bpy.context.temp_override(window=window, screen=window.screen):
                bpy.ops.screen.animation_play()


bpy.app.timers.register(show, first_interval=1.0)
