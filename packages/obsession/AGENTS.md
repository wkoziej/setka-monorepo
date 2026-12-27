# AGENTS.md — obsession

Kanon faktów dla agentów specyficznych dla pakietu `obsession`. Fakty ogólnomonorepowe
(workspace, komendy `uv`, layout nagrania) żyją w root `../../AGENTS.md`. `CLAUDE.md` to stub.

## Project Overview

OBS Canvas Recorder is a comprehensive system for automatic extraction of sources from OBS canvas recordings and creation of Blender VSE projects. The system integrates with OBS Studio to capture scene layout, uses FFmpeg for precise video/audio extraction, and provides automated Blender Video Sequence Editor project generation.

## Key Design Patterns

### Metadata Format (v2.0)
The system uses a structured metadata format with source capabilities:
- `has_audio`/`has_video` flags determined via OBS API
- Source positioning and dimensions for crop calculations
- Recording timestamps and canvas size

### FFmpeg Integration
- Video extraction uses crop filter: `crop=width:height:x:y`
- Audio extraction strips video: `-vn` flag
- Separate files for video (.mp4) and audio (.m4a) based on capabilities

### Error Handling
- `ExtractionResult` class wraps success/failure states
- Graceful fallbacks when OBS API unavailable (testing)
- File sanitization for cross-platform compatibility
- `AudioValidationError` for audio file validation issues
- Comprehensive logging throughout the system

## Testing Standards

- **TDD workflow**: Write failing tests first, implement minimal code to pass
- **Coverage target**: 80% minimum (configured in pyproject.toml)
- **Test markers**: `unit`, `integration`, `slow` for selective test execution
- **Fixture files**: Located in `tests/fixtures/` for sample recordings

### Test Isolation Issues

Some tests in obsession fail when run together due to `importlib.reload()` calls in `setup_method()`. Run individual test files if encountering `ImportError: module core.metadata not in sys.modules`.

## OBS Integration

The `obs_script.py` must be loaded in OBS Studio (Tools → Scripts → Add). It requires:
- Python 3.9+ environment accessible to OBS
- Automatic file reorganization after recording stops
- Scene analysis capabilities for source enumeration
- Integration with FileStructureManager for consistent organization
- Support for both fallback metadata saving and structured organization

## Advanced Features

### Multi-Camera Setup
- RPi camera management via `cli.cameras`
- Deployment scripts for camera networks
- Integration with OBS for multi-angle recording

### Audio Processing
- Automatic main audio detection based on file size and duration
- Support for multiple audio sources in VSE projects
- Audio validation and error handling

### Advanced Scene Switcher Integration
- Support for OBS Advanced Scene Switcher plugin
- Automatic source extraction based on scene switching metadata
- Enhanced metadata collection for complex setups
