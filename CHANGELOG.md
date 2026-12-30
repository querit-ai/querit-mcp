# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- MCP Registry manifest and a dedicated tag workflow for publishing the hosted endpoint.
- Initial Streamable HTTP MCP server with `querit_search` and `querit_contents`.
- Anonymous free-tier support with Redis-backed limits and optional BYOK authentication.
- Health endpoints, container build, tests, static analysis, and deployment guidance.
- Search verticals, code resource tags, ranking preferences, and per-result content limits.
- Query-focused highlights for BYOK Search and Contents calls, plus per-URL Contents statuses.

### Changed

- Use a Redis-backed rolling one-second QPS window and fail open when runtime Redis checks fail.
- Require a user-provided Querit API Key for search calls with `include_content=true`.

### Fixed

- Apply the deployment's anonymous Contents limit when callers omit `max_content_chars`.
- Keep Contents results without an upstream ID and forward content limits to Querit.
