# Spec 001 — Discovery Catalog

## Context

Skill Bridge needs a reliable, read-only view of the user's global skill inventory before it can plan any sync action.

## Goals

- Discover skills from supported global locations
- Normalize them into one catalog
- Distinguish user-owned from managed sources
- Validate minimum skill structure

## In Scope

- `~/.agents/skills/`
- `~/.claude/skills/`
- Claude plugin skills discovered via `installed_plugins.json`
- `~/.cursor/skills/`
- `~/.codex/skills/`
- `~/.warp/skills/`

## Out of Scope

- Project-level skill directories
- Marketplace downloads
- Editing or repairing skills

## Interface

```text
scan_sources() -> SkillCatalog
```

## Normalized Output

Each record must include:

- name
- path
- source_tool
- source_type
- managed
- content_hash
- valid
- warnings

## Behavior

1. Scan each supported source independently.
2. Detect skill directories by the presence of `SKILL.md`.
3. Parse frontmatter when possible.
4. Mark records invalid when `SKILL.md` is missing or malformed.
5. Compute a stable content hash for the skill directory.
6. Return a merged catalog plus any discovery warnings.

## Acceptance Criteria

- A missing source directory does not fail the scan.
- A malformed skill is reported but does not abort the scan.
- Claude plugin packages without a `skills/` directory are ignored cleanly.
- The same skill content discovered in multiple locations is represented clearly.

## Test Cases

1. Valid skill in shared directory
2. Valid skill in Claude personal directory
3. Valid skill in Claude plugin package
4. Plugin installed but no `skills/` subtree
5. Missing `SKILL.md`
6. Invalid YAML frontmatter
7. Same name, same content, different locations
8. Same name, different content, different locations
