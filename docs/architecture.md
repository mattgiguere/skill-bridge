# Architecture

## Overview

Skill Bridge is a local Python CLI with four main layers:

1. source discovery
2. normalized catalog
3. sync planning
4. sync execution plus manifest tracking

```text
Filesystem + tool registries
        |
        v
  Source adapters
        |
        v
 Normalized catalog
        |
        v
    Diff planner
        |
        v
 Interactive CLI / apply engine
        |
        v
 Manifest + bridge-managed artifacts
```

## Source Adapters

Each adapter discovers skills from one source type and emits normalized records.

### Planned adapters

- Shared skills adapter (`~/.agents/skills/`)
- Claude personal skills adapter (`~/.claude/skills/`)
- Claude plugin adapter (`installed_plugins.json` + plugin `skills/` dirs)
- Codex personal skills adapter (`~/.codex/skills/`)
- Cursor personal skills adapter (`~/.cursor/skills/`)
- Warp personal skills adapter (`~/.warp/skills/`)

## Canonical Shared Layer

The preferred shared location is:

```text
~/.agents/skills/
```

This directory acts as the canonical user-controlled shared layer. Native client directories become compatibility projections.

## Normalized Skill Model

Each discovered skill should be represented by a record similar to:

```text
SkillRecord
- name
- path
- source_tool
- source_type (shared, personal, plugin, internal)
- managed (bool)
- content_hash
- valid (bool)
- warnings[]
```

The content hash is the basis for deduplication and same-name/different-content conflict detection.

## Sync Strategy

### User-owned skills

Preferred strategy:

- shared source of truth in `~/.agents/skills/`
- symlink into client-native personal directories when useful

### Managed/plugin skills

Preferred strategy:

- discover them as read-only sources
- when the user wants cross-tool reuse, import them into a bridge-managed shared directory first
- then expose them to other tools from that stable location

This avoids fragile hard dependencies on tool-managed caches.

## Manifest

Skill Bridge should maintain a manifest under the user home directory, not in the repository.

Proposed path:

```text
~/.local/share/skillbridge/manifest.json
```

The manifest tracks:

- what Skill Bridge created
- what source each created artifact came from
- whether each artifact is a copy or symlink
- enough provenance to prune or remove safely later

## Safety Rules

- Never modify vendor-managed caches in place
- Never delete source skills during sync
- Never remove files Skill Bridge did not create unless the user explicitly asks
- Require preview + confirmation for mutating operations
- Require explicit conflict handling when a same-name skill differs by content

## CLI Layer

The CLI should remain thin:

- parse arguments
- invoke services
- render output
- coordinate prompts and confirmations

The sync logic itself should live in reusable Python modules, not in the argument parser.
