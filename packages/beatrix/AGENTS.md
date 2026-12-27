# AGENTS.md — beatrix

Kanon faktów dla agentów specyficznych dla pakietu `beatrix`. Fakty ogólnomonorepowe
(workspace, komendy `uv`, layout nagrania) żyją w root `../../AGENTS.md`. `CLAUDE.md` to stub.

## Project Overview

Beatrix is a specialized audio analysis package within the Setka monorepo that provides audio processing capabilities for animation timing and beat detection. It extracts rhythm and energy data from audio files to drive automated animations in Blender VSE projects.

### Key Design Patterns

**Lazy Loading**
Heavy dependencies (librosa, scipy) are loaded only when needed to improve startup performance:
```python
@property
def librosa(self):
    if self._librosa is None:
        import librosa
        self._librosa = librosa
    return self._librosa
```

**Exception Hierarchy**
- `BeatrixError`: Base exception
- `AudioValidationError`: File validation issues
- `NoAudioFileError`: No audio files found
- `MultipleAudioFilesError`: Multiple files without specification

### Output Format

The `analyze_for_animation` method returns a structured JSON with:
- `duration`, `sample_rate`: Basic audio properties
- `tempo`: BPM and beat timing information
- `animation_events`: Beat-synchronized events, sections, onsets, energy peaks
- `frequency_bands`: Time-series energy data for bass, mid, high frequencies
