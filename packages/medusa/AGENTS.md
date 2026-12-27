# AGENTS.md — medusa

Kanon faktów dla agentów specyficznych dla pakietu `medusa`. Fakty ogólnomonorepowe
(workspace, komendy `uv`, layout nagrania) żyją w root `../../AGENTS.md`. `CLAUDE.md` to stub.

## Project Overview

Medusa is a Python library for automating media uploads to hosting platforms (YouTube, Vimeo) and subsequent social media publishing (Facebook, Twitter). The architecture follows a two-step process: first upload media to a hosting platform, then publish links to social media platforms.

> Komendy zarządzania zależnościami (`uv sync`, `uv add`, `uv venv`) są workspace-wide — patrz root `../../AGENTS.md`.

## Architecture Overview

### Platform Integration Patterns

Each platform integration follows this pattern:
1. Configuration validation in platform class
2. Authentication (OAuth for YouTube, tokens for others)
3. Media processing if needed (thumbnails, format conversion)
4. API interaction with comprehensive error handling
5. Result validation and status reporting

### Async Architecture

- All uploaders and publishers are async
- Use `asyncio` for concurrent operations
- Task manager coordinates async tasks
- Proper cleanup on failures

## Platform-Specific Notes

### YouTube
- Uses OAuth2 authentication flow
- Requires `client_secrets.json` and credentials storage
- Setup script: `scripts/setup_youtube_api.sh`
- Supports resumable uploads for large files

### Facebook
- Uses page access tokens
- Supports scheduled posts
- Requires page_id configuration
- Currently implementing scheduled post functionality

## Development Guidelines

1. **Always use TDD**: Write tests before implementation
2. **No mock mode in production**: Only real API interactions
3. **Validate early**: Check configurations before API calls
4. **Handle errors specifically**: Use custom exceptions
5. **Maintain test coverage**: Keep above 95%
6. **Follow async patterns**: All platform operations should be async

## Current Development Status

The project is ~65% complete. Core infrastructure is done, YouTube integration works, Facebook basic posting works. Currently implementing:
- Facebook scheduled posts
- Core orchestration module (MedusaCore)
- Additional platforms (Vimeo, Twitter)

## Credential Management

- Store credentials in JSON files (not in repo)
- Use environment variables for CI/CD
- YouTube: OAuth flow with stored credentials
- Facebook: Page access tokens
- All credential files must be in `.gitignore`

## Common Development Patterns

### Adding New Uploader/Publisher (medusa)

1. Inherit from `BaseUploader` or `BasePublisher`
2. Implement required authentication flow
3. Add configuration schema to `config.py`
4. Register in `registry.py`
5. Add integration tests with real API mocking
