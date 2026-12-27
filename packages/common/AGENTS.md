# AGENTS.md — setka-common

Kanon faktów dla agentów specyficznych dla pakietu `setka-common`. Fakty ogólnomonorepowe
(workspace, komendy `uv`, layout nagrania) żyją w root `../../AGENTS.md`. `CLAUDE.md` to stub.

## Project Overview

Setka-common is a **shared utilities package** within the Setka monorepo. It provides common functionality used by all other packages in the workspace.

## Architecture Overview

### Configuration System

The config module provides a **single source of truth** for:
- Animation type validation
- Trigger type validation
- Layout type validation
- Type-safe configuration structures using TypedDict

This ensures consistency across all packages that need to validate YAML configurations.
