# Spec 002 — Sync Planning

## Context

Once discovery is complete, Skill Bridge needs to compute a safe action plan before any files are written.

## Goals

- Show which skills are missing from which targets
- Detect conflicts before mutation
- Prefer shared-first normalization
- Support dry-run output

## Interface

```text
build_plan(catalog, from_targets, to_targets, mode) -> SyncPlan
```

## Concepts

### Coverage

For each skill, determine whether it is present in:

- shared
- Claude
- Codex
- Cursor
- Warp

### Conflict

A conflict exists when two skills share a name but differ by content hash.

### Managed import

A managed skill from a plugin or internal source should not be mutated in place. If selected for reuse, it should be imported into a bridge-managed shared location first.

## Behavior

1. Group discovered records by skill name.
2. Group same-name records by content hash.
3. Detect conflict cases.
4. Compute target gaps.
5. Generate explicit actions:
   - create shared copy
   - create native symlink
   - skip existing identical target
   - require user decision for conflicting target

## Acceptance Criteria

- Identical skills do not generate duplicate work.
- Same-name/different-content cases always require explicit handling.
- Managed plugin skills never generate plans that write into plugin cache paths.
- Dry-run output is stable and human-readable.

## Test Cases

1. Shared skill missing from Claude and Codex
2. Claude personal skill missing from shared and Cursor
3. Claude plugin skill selected for Codex sync
4. Same-name/different-content conflict in shared vs Claude
5. Existing target already identical
