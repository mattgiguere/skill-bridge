# Roadmap

## Milestone 0 — Repository Scaffold

- Create repository
- Add product vision and v1 PRD
- Add product and architecture docs
- Add implementation specs
- Add minimal Python CLI package
- Add Makefile and local development flow

## Milestone 1 — Discovery and Status

- Implement source adapters
- Validate `SKILL.md` presence and basic metadata
- Build normalized catalog
- Add `scan`, `status`, and `doctor` commands
- Add JSON output option

## Milestone 2 — Sync Planning

- Implement coverage matrix
- Group by content hash
- Detect same-name/different-content conflicts
- Add dry-run planning output

## Milestone 3 — Interactive Sync

- Add multi-select sync flow
- Support shared -> native projections
- Support Claude plugin import -> shared -> native flow
- Add confirmation step and final summary

## Milestone 4 — Manifest, Undo, and Prune

- Persist bridge-managed artifact metadata
- Add `remove` and `prune` commands
- Handle stale symlinks and deleted plugin versions gracefully

## Milestone 5 — Public Release Prep

- Decide license
- Add tests and CI
- Document supported tools and platforms
- Tighten install story for public users
- Publish repository
