# Spec 004 — Manifest, Undo, and Prune

## Context

Any tool that creates cross-tool projections needs a durable record of what it created so cleanup can be safe and predictable.

## Goals

- Track all bridge-created artifacts
- Remove or prune only bridge-owned artifacts
- Avoid deleting original user or vendor assets

## Manifest Location

```text
~/.local/share/skillbridge/manifest.json
```

## Manifest Fields

Each managed artifact entry should record:

- skill name
- source path
- target path
- action type (`copy` or `symlink`)
- created_at timestamp
- source hash at time of creation
- ownership marker indicating Skill Bridge created it

## Commands

- `skill-bridge remove <skill>`
- `skill-bridge prune`

## Behavior

### Remove

- remove only the bridge-managed projections for the named skill
- never remove the original source skill automatically

### Prune

- remove stale bridge-managed projections whose sources no longer exist or whose manifest entries are broken
- report what was removed and why

## Acceptance Criteria

- Deleting a source plugin does not cause Skill Bridge to remove unrelated user-owned skills.
- `remove` and `prune` are idempotent.
- Manifest corruption produces a clear warning and a conservative failure mode.

## Test Cases

1. Remove a single bridged skill
2. Prune a broken symlink
3. Prune after plugin uninstall
4. Manifest entry points to file not created by Skill Bridge
5. Manifest file missing or unreadable
