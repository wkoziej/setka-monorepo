# AGENTS.md — cinemon

Kanon faktów dla agentów specyficznych dla pakietu `cinemon`. Fakty ogólnomonorepowe
(workspace, komendy `uv`, layout nagrania) żyją w root `../../AGENTS.md`. `CLAUDE.md` to stub.

## Project Overview

Cinemon is a **Blender VSE (Video Sequence Editor) automation package** within the Setka monorepo. It creates parametric Blender projects from OBS recordings with audio-driven animations.

## Key Technical Patterns

### YAML Configuration System

Cinemon uses **YAML configuration files** for parametric Blender execution:

```yaml
project:
  base_directory: /path/to/recording
  video_files: [Camera1.mp4, Camera2.mp4]
  main_audio: "main_audio.m4a"
  output_blend: blender/project.blend  # Required for file saving
  fps: 30
  resolution: {width: 1920, height: 1080}

audio_analysis:
  file: analysis/audio_analysis.json  # Path to beatrix analysis

layout:
  type: random
  config:
    overlap_allowed: false
    seed: 42
    margin: 0.1

strip_animations:
  Camera1.mp4:  # Must match exact filename
    - type: scale
      trigger: beat
      intensity: 0.3
  Camera2.mp4:
    - type: shake
      trigger: energy_peaks
      intensity: 8.0
```

The `strip_animations` format groups animations by strip name, allowing precise control over which video strips receive which effects. Each strip can have multiple animations applied.

### Import Strategy

Due to the separation between Blender addon and Python API:

1. **In blender_addon/** - Use relative imports with context detection:
   ```python
   from .vse import AnimationConstants, BlenderLayoutManager
   from .vse.yaml_config import BlenderYAMLConfigReader

   # Context-aware imports for addon vs test environments
   from .import_utils import is_running_as_addon
   if is_running_as_addon():
       from .yaml_manager import AnimationYAMLManager
   else:
       from yaml_manager import AnimationYAMLManager
   ```

2. **In src/cinemon/** - Use absolute imports:
   ```python
   from cinemon.config import CinemonConfigGenerator
   from cinemon.cli import blend_setup
   ```

3. **project_manager.py** calls Blender with addon script:
   ```python
   self.script_path = Path(__file__).parent.parent.parent / "blender_addon" / "vse_script.py"
   ```

4. **Addon initialization order**: Critical for proper imports:
   ```python
   # In __init__.py - vendor paths MUST be added before imports
   vendor_path = Path(__file__).parent / "vendor"
   sys.path.insert(0, str(vendor_path))
   from . import animation_panel, layout_ui, operators
   ```

### Blender Mock System

**Critical for testing**: `conftest.py` provides global `bpy` mock since Blender is not available during tests:

```python
@pytest.fixture(autouse=True)
def mock_bpy(monkeypatch):
    """Mock bpy module for tests running outside Blender."""
```

### Audio Analysis Integration

- **Auto-detection**: CLI checks for existing analysis files before creating new ones
- **Beatrix integration**: Uses `analyze_audio_command()` to generate timing data
- **File naming**: Analysis files follow pattern `{audio_stem}_analysis.json`
- **Event format**: Audio analysis must use simple timestamps (not dict objects):
  ```json
  {
    "animation_events": {
      "beats": [0.0, 1.0, 2.0, ...],
      "energy_peaks": [2.0, 6.0, 10.0, ...]
    }
  }
  ```

### YAML Configuration System with Presets

#### Built-in Presets

**minimal** - Basic effects preset (see `blender_addon/example_presets/minimal.yaml`)

#### Selective Strip Targeting

With the `strip_animations` format, you can precisely control which strips receive which effects:

```yaml
strip_animations:
  Camera1:
    - type: scale
      trigger: bass
      intensity: 0.5
    - type: vintage_color
      trigger: one_time
      sepia_amount: 0.4

  Camera2:
    - type: shake
      trigger: beat
      intensity: 2.0

  all:  # Special key for applying to all strips
    - type: brightness_flicker
      trigger: beat
      intensity: 0.15
```

#### Supported Animation Types

**Transform Animations (Working):**
- `scale` - Scale changes on audio events (triggers: beat, bass, energy_peaks)
- `shake` - Position shake effects (triggers: beat, bass, energy_peaks)
- `rotation` - Rotation wobble effects (triggers: beat, energy_peaks)

**Visual Effects (Working):**
- `brightness_flicker` - Brightness modulation (triggers: beat, bass)
- `black_white` - Desaturation effects (triggers: one_time, beat, bass, energy_peaks) - **NEW: dual-mode support**
- `vintage_color` - Sepia tint and contrast boost (triggers: one_time, beat, bass, energy_peaks) - **NEW: dual-mode support**

**Known Issues:**
- `jitter` - Continuous random position changes (⚠️ Issue #26: continuous trigger not implemented)

## Animation Verification

### Animation Showcase Generator

**NEW**: Complete test project generator for testing all animation types:

```bash
# Generate complete showcase project with all animations
uv run python src/cinemon/utils/run_animation_showcase.py

# Generate in specific directory
uv run python src/cinemon/utils/run_animation_showcase.py --dir ~/path/to/showcase
```

This creates:
- 9 colored test videos (strip_0.mp4 through strip_8.mp4)
- Synthetic audio with regular beats and energy peaks
- Complete audio analysis JSON with beatrix-compatible format
- YAML configuration demonstrating all working animation types
- Fully functional .blend file ready for testing

### Checking Animation Results

Use the provided utilities to verify animations are working correctly:

```bash
# Check animations in generated .blend file
uv run python src/cinemon/utils/check_blender_animations.py "/path/to/file.blend"

# Test full project generation
uv run python src/cinemon/utils/check_blender_vse.py

# Debug FCurves and keyframes
uv run python src/cinemon/utils/check_fcurves.py

# Debug addon import issues
uv run python src/cinemon/utils/debug_import_context.py
```

### Animation Storage in Blender

**CRITICAL**: Animations are stored in `bpy.context.scene.animation_data.action`, NOT on individual strips:

```python
# WRONG - animations are NOT here
if strip.animation_data and strip.animation_data.action:
    # This will be empty

# CORRECT - animations are stored at scene level
if bpy.context.scene.animation_data and bpy.context.scene.animation_data.action:
    action = bpy.context.scene.animation_data.action
    vse_fcurves = [fc for fc in action.fcurves if 'sequence_editor' in fc.data_path]
    # FCurves with paths like: sequence_editor.strips_all["StripName"].transform.scale_x
```

## Testing Considerations

### Test Isolation Issues

Some tests may fail when run together due to global state in Blender mocks. If encountering test failures:

```bash
# Run individual test files instead of entire suite
uv run pytest tests/test_animation_engine.py
uv run pytest tests/test_project_manager.py
```

### Mock Configuration

Tests that need specific Blender configurations should use the `mock_bpy` fixture:

```python
def test_something(mock_bpy):
    mock_bpy.context.scene.render.fps = 60
    # test code here
```

## Error Handling

Common issues and solutions:
- **Missing analysis file**: CLI auto-detects and runs beatrix
- **Blender not found**: Uses `snap run blender` by default
- **No video files**: `MediaDiscovery` validates directory structure before processing
- **Multiple audio files**: Prompts for `--main-audio` parameter selection
- **Invalid preset**: Validates against available preset list
- **Invalid configuration**: YAML validation with clear error messages
- **Addon import errors**: Fixed by proper path ordering in `__init__.py` - vendor paths must be added BEFORE module imports
- **Animation verification**: Use `check_blender_animations.py` to verify keyframes are created correctly
- **.blend file not saved**: Ensure `output_blend` is specified in YAML project section
- **Animations not applying**: Strip names in YAML must match exact video filenames (including .mp4)
- **Event format errors**: Audio analysis events must be simple timestamps, not dict objects

## Troubleshooting

### Addon Not Loading

If Blender addon fails to load:
1. Check import order in `__init__.py` - vendor paths must come before imports
2. Verify `is_running_as_addon()` context detection works correctly
3. Use `debug_import_context.py` to diagnose import issues

### Animations Not Visible

If animations appear to be missing:
1. Check at scene level, not strip level: `bpy.context.scene.animation_data.action`
2. Look for FCurves with `sequence_editor` in data_path
3. Use `check_blender_animations.py` to get detailed keyframe analysis
4. Verify audio analysis file exists and contains events

## Environment Requirements

- **Blender 4.5+**: Must be available via `snap run blender` or custom executable
- **FFmpeg**: Required for video processing (inherited from obsession)
- **Audio analysis**: Auto-generated via beatrix integration
- **PyYAML**: Included in `vendor/` directory for addon compatibility
- **Python 3.11+**: Required for Blender 4.5+ compatibility
