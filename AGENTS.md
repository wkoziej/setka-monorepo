# AGENTS.md

Kanoniczna warstwa "schema" dla agentów AI pracujących w tym repo (narzędzio-niezależna:
Claude Code, Codex, Cursor i inne). `CLAUDE.md` jest cienkim stubem importującym ten plik.
README opisuje projekt narracyjnie dla ludzi i zawiera przykłady użycia (usage); tutaj żyją
zwięzłe fakty, których agent potrzebuje, by operować w repo.

## Project Overview

Setka is a monorepo containing eight interconnected media processing and automation packages:

- **setka-common**: Shared utilities for file structure management
- **obsession**: OBS Canvas Recorder with FFmpeg extraction and metadata collection
- **beatrix**: Dedicated audio analysis for animation timing and beat detection
- **cinemon**: Blender VSE project creation with audio-driven animations
- **cymatic**: Blender Geometry Nodes 3D audio visualizer driven by beatrix analysis
- **medusa**: Media upload automation to YouTube/Vimeo and social media publishing
- **fermata**: Tauri-based desktop GUI for managing recordings and batch operations
- **paternologia**: FastAPI/HTMX web app for managing per-song MIDI configurations of a live rig (Nektar Pacer foot controller + Boss RC-600, Elektron Model:Samples, Arturia MicroFreak). Edits songs, exports `.syx` to the Pacer, bridges the Pacer MIDI stream to Bitwig, and drives OBS one-button recording.

## Monorepo Structure and Workflow

This is a uv workspace with shared dependencies. All packages depend on `setka-common` for core functionality.

### Workspace gotchas

- Full dev env needs `uv sync --all-packages` — plain `uv sync` installs only the root env (member dev/runtime deps missing → ModuleNotFound in per-package tests and the commit hook).
- A bare `uv run pytest` (or `--package X pytest` without a path) fails collection: packages share test-file basenames without `tests/__init__.py`. Run tests by path: `uv run pytest packages/<pkg>/tests`.

## Architecture Overview

### Key Integration Points

- **File Structure**: All packages use `setka-common.file_structure.specialized.RecordingStructureManager`
- **Audio Processing**: Dedicated audio analysis via `beatrix.core.AudioAnalyzer`
- **3D Visualization**: `cymatic` consumes the beatrix `*_analysis.json` to drive a Blender Geometry Nodes scene

## Critical Architecture Patterns

### Per-package details

Package-specific architecture, key files and gotchas live in `packages/<pkg>/AGENTS.md` (loaded lazily when working in that package): cinemon (Blender VSE, bpy mock), cymatic (Geometry Nodes visualizer, `dt` / data-object bridge, headless render), obsession (OBS script, FFmpeg extraction), beatrix (AudioAnalyzer), medusa (uploaders), paternologia (live-rig MIDI, song data).

### File Structure Management (setka-common)

Standardized directory organization:

```
recording_name/
├── recording_name.mkv       # OBS recording
├── metadata.json           # Scene metadata
├── extracted/              # Individual sources
├── mixed/                  # Bitwig master (master.wav) + optional stems/ for analysis
├── bitwig/                 # Bitwig project home (Save As here)
│   └── samples/            # Raw per-track capture (non-destructive; effects live in .bwproject)
│                           # Used as stem fallback for analysis when mixed/stems/ is absent
├── analysis/               # Audio analysis JSON ({stem}_analysis.json per source)
│   └── index.json          # Discovery manifest: [{role, origin, label, source, analysis, …}]
│                           # role∈{master,stem,main}; consumers read via load_analysis_index()
└── blender/               # VSE projects
    └── render/            # Final outputs
```

Managed by `setka-common.file_structure.specialized.RecordingStructureManager`

## Testing Architecture

### Package-Specific Test Patterns

- **obsession**: Uses `importlib.reload()` for module isolation (can cause multi-test issues)
- **cinemon**: Uses global `bpy` mock via `conftest.py` for Blender-free testing
- **medusa**: Separates unit tests from integration tests with YouTube/Facebook APIs
- **beatrix**: Uses mock AudioAnalyzer for testing audio processing components
- **setka-common**: Provides file structure utilities and validates directory organization
- **fermata**: Tauri frontend testing with Vitest, backend Rust testing with cargo test

## External Dependencies

### Required External Tools

- **FFmpeg 4.4+**: Must be in PATH for video/audio extraction
- **Blender 4.3+**: For VSE project execution (can be snap-installed)
- **OBS Studio**: With Python scripting support for metadata collection

## paternologia

Szczegóły pakietu: `packages/paternologia/AGENTS.md`. **Critical Pacer warnings**: always send SysEx with `--sysex-interval=20`; never send `TARGET_GLOBAL (0x05) + elm=0x1E` (bricks the Pacer).

## Dokumentacja — gdzie co żyje

- **README.md** (root) — narracja dla ludzi + przykłady użycia (pełny pipeline workflow, przykłady CLI).
- **AGENTS.md** (ten plik) — kanon faktów dla agentów na poziomie monorepo.
- **packages/<pkg>/AGENTS.md** — kanon faktów specyficznych dla pakietu (ładowany leniwie przy pracy w danym pakiecie).
- **docs/README.md** — indeks taksonomii dokumentacji (brainstorms/plans/solutions/handoffs/ideation/archive) i powiązań ze skillami `ce:*`.
- **docs/solutions/** — wiedza instytucjonalna (konsumowana przez skill `learnings-researcher`).
