# AGENTS — Skill Bridge

Project instructions for coding agents working on this repository.

## Purpose

Skill Bridge is a Python CLI for discovering, comparing, and syncing Agent Skills across coding tools while preserving safety and respecting tool-managed directories.

## Product Constraints

- `~/.agents/skills/` is the canonical shared layer.
- Tool-native directories are compatibility surfaces, not the long-term source of truth.
- Never modify vendor-managed caches in place.
- Never treat a registry file as the canonical skill source when the filesystem skill directory is available.
- Favor explicit preview and confirmation over silent mutation.

## Engineering Constraints

- Python 3.11+
- Keep the initial dependency set small.
- Prefer standard library unless a dependency clearly improves UX enough to justify itself.
- The sync engine must be idempotent.
- All filesystem mutations must be attributable to Skill Bridge and tracked in a manifest.
- `--dry-run` behavior is required for any mutating command.

## Working Style

- Specs before broad implementation.
- Small, composable modules.
- Flat, understandable data models.
- Document safety assumptions near the code that relies on them.
- Prefer clear terminal UX over dense or magical behavior.

## Repo Conventions

- Product and architecture documents live in `docs/`.
- Implementation specs live in `specs/`.
- Python package code lives in `src/skill_bridge/`.
- Add tests as implementation lands.

## Definition of Good

A good change makes the tool:

- easier to trust
- easier to reason about
- safer to run repeatedly
- clearer about what it will and will not do
