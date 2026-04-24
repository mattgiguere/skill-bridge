# PRD v1

## Document status

- Status: Draft
- Scope: v1 global user-level discovery, status, and sync planning with an initial interactive sync flow
- Product: Skill Bridge

## Summary

Skill Bridge v1 is a local Python CLI that helps users discover, compare, and safely sync Agent Skills across Claude Code, Codex, Cursor, Warp, and shared `~/.agents/skills/` directories.

The primary product promise for v1 is not "automatic syncing." It is "safe understanding plus safe action."

The user should be able to:

1. see what skills exist across supported tools
2. understand where each skill came from
3. identify which skills are missing from which tools
4. select multiple skills to sync
5. preview the exact filesystem changes before they happen
6. apply those changes without mutating vendor-managed directories

## Problem statement

Users who work across multiple coding agents face three recurring problems:

1. Skill discovery is fragmented across tool-specific directories and plugin systems.
2. Portability exists in theory, but the operational workflow is manual and error-prone.
3. Users cannot easily tell which skills are user-owned, plugin-managed, duplicated, stale, or conflicting.

The result is a setup that feels brittle, opaque, and expensive to maintain.

## Goals

### Primary goals

- Build a reliable global skill inventory across supported tools.
- Show a normalized availability matrix for each discovered skill.
- Provide a safe, interactive way to sync selected skills at the user level.
- Preserve trust through provenance, previews, and manifest-backed cleanup.

### Secondary goals

- Establish `~/.agents/skills/` as the canonical shared layer.
- Make plugin-bundled skills visible without depending on plugin caches as the user's long-term source of truth.
- Create an open-source-ready foundation for future validation, packaging, and ecosystem tooling.

## Non-goals

For v1, Skill Bridge will not:

- support project-level skill sync
- install skills from remote marketplaces or git URLs
- edit skill contents
- auto-resolve same-name/different-content conflicts without explicit user input
- guarantee support for every coding tool in the ecosystem
- provide a full-screen TUI

## Target users

### Primary persona: cross-agent power user

This user:

- uses more than one coding agent regularly
- has built or installed a non-trivial set of skills
- values speed, but values safety more
- is comfortable in the terminal
- wants one mental model for their skill setup

### Secondary persona: team curator

This user:

- wants a clean, reproducible personal or shared setup
- cares about provenance and repeatability
- may eventually want to standardize skills across a team

## Jobs to be done

When I start using a second or third coding agent, help me see what skills I already have and make the right ones available there without breaking my existing setup.

When I install a plugin that bundles useful skills, help me understand which of those skills are portable and safely bridge them into a shared location.

When my local skill setup gets messy, help me diagnose duplicate, stale, invalid, or conflicting skill states.

## Key user stories

1. As a multi-agent user, I want to scan all my global skill locations so I can understand my current setup without manually inspecting directories.
2. As a user with Claude plugins installed, I want to see which plugins actually contribute skills so I can decide whether any of them should be bridged elsewhere.
3. As a user with personal skills in one tool, I want to sync selected skills into a shared standard location and compatible tools.
4. As a user reviewing a sync action, I want to preview exact changes before they happen so I can trust the tool.
5. As a user cleaning up my setup later, I want the tool to remove only artifacts it created so I do not lose work.

## Product principles

- Non-destructive by default
- Filesystem truth over opaque indirection
- Shared-standard first
- Respect tool-managed boundaries
- Great terminal UX over feature sprawl

## Supported sources and targets for v1

### Shared

- `~/.agents/skills/`

### Claude

- `~/.claude/skills/`
- plugin-bundled skills discovered via Claude's installed plugin registry and plugin `skills/` directories

### Codex

- `~/.codex/skills/` as a compatibility target where needed

### Cursor

- `~/.cursor/skills/`

### Warp

- `~/.warp/skills/` when present

## Functional requirements

### 1. Discovery

The system must:

- scan supported global sources without failing when directories are missing
- detect skills by the presence of `SKILL.md`
- parse frontmatter when possible
- compute a stable content hash per skill
- label sources as `shared`, `personal`, `plugin`, or `internal`
- label records as user-owned or managed

### 2. Status

The system must provide a human-readable status view that shows, per skill:

- normalized skill name
- source tool and source type
- ownership/managed state
- availability across shared, Claude, Codex, Cursor, and Warp
- warnings when relevant

### 3. Doctor

The system must flag:

- malformed or missing `SKILL.md`
- broken symlinks
- same-name/different-content conflicts
- stale plugin-backed paths
- suspicious target states that would make sync unsafe

### 4. Sync planning

The system must:

- compute where selected skills are missing
- generate an explicit action plan before any writes
- distinguish between symlink and copy actions
- skip already-identical targets
- require explicit user handling for conflicts

### 5. Interactive sync

The system must support a guided terminal flow that lets the user:

1. select source scopes
2. review discovered skills
3. filter candidate skills
4. multi-select one or more skills
5. preview proposed actions
6. confirm or cancel
7. apply the selected plan

### 6. Safety boundaries

The system must never:

- mutate Claude plugin cache directories in place
- mutate Cursor internal built-in skill directories
- delete source skills during sync
- delete files it did not create during prune/remove flows

### 7. Manifest tracking

The system must record bridge-created artifacts in a local manifest so later cleanup is safe and attributable.

## UX requirements

### Default experience

Running `skill-bridge` with no subcommand should be useful and welcoming. It should point the user toward either a read-only inventory flow or an interactive sync flow.

### Terminal interaction model

For v1, the preferred interaction model is:

- readable table output
- checkbox-style multi-select for interactive sync
- explicit preview screen before apply
- concise final summary

### Preview requirements

Before mutation, the tool must show:

- which skills were selected
- which targets will change
- whether each action is a symlink or copy
- whether any source is managed
- whether any restart or reload may be required

## Data model requirements

Each normalized skill record should include:

- `name`
- `path`
- `source_tool`
- `source_type`
- `managed`
- `content_hash`
- `valid`
- `warnings`

Each manifest entry should include:

- `skill_name`
- `source_path`
- `target_path`
- `action_type`
- `created_at`
- `source_hash`

## Success criteria

### Qualitative

- Users can understand their global skill inventory quickly.
- Users can safely bridge common personal-skill cases without reading docs during the flow.
- Users trust the tool because it explains what it is doing.

### Early quantitative proxies

For local/manual testing, success looks like:

- discovery works across the major supported directories
- identical skills are deduplicated correctly
- conflict cases are surfaced clearly
- `--dry-run` and interactive preview match actual applied changes
- rerunning sync is idempotent

## Risks

### 1. Overfitting to current tool layouts

Mitigation:
- isolate tool-specific logic behind source adapters
- keep path assumptions documented and easy to update

### 2. Unsafe sync semantics around plugin-managed skills

Mitigation:
- treat plugin skills as read-only sources
- copy into a bridge-managed shared layer rather than modifying plugin state

### 3. Confusing user mental model

Mitigation:
- center the shared-layer narrative
- surface ownership and provenance in every important view

### 4. Scope creep into package management or marketplace tooling

Mitigation:
- keep v1 focused on local discovery, safe sync, and cleanup

## Release shape

### Milestone 1

- `scan`
- `status`
- `doctor`

### Milestone 2

- sync planning and dry-run output

### Milestone 3

- interactive sync

### Milestone 4

- manifest-backed remove and prune

## Open questions

- Should Codex's compatibility path remain a first-class target long-term, or should the product increasingly steer users toward shared-only plus compatibility fallback?
- Should managed plugin skills always be imported into a bridge-managed shared location before reuse, or should a high-friction direct-link mode exist for advanced users?
- Which install method should become the public recommendation: `pipx`, `uv tool install`, or `make install` as a developer convenience only?
