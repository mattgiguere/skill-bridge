# Contribution Path — skillshare Issue #135

> Target issue: [runkids/skillshare#135 — Feature: adopt/claim workflow for CLI-bundled skills (`~/.agents` convention)](https://github.com/runkids/skillshare/issues/135)

## Purpose of this document

This repository started as a product exploration for a tool named **Skill Bridge** — a safe, user-level CLI to discover, compare, and consolidate Agent Skills across Claude Code, Codex, Cursor, Warp, and other tools that adopt the Agent Skills open standard. During exploration we discovered that [`runkids/skillshare`](https://github.com/runkids/skillshare) already covers most of that scope. Skill Bridge is now paused.

However, one specific workflow Skill Bridge was being designed around — *discover skills already scattered across tool-specific directories, then adopt them into the shared `~/.agents/skills/` convention safely* — maps almost directly onto an open feature request in skillshare: issue **#135**.

The purpose of this document is to give a future contributor (or agent) a single entry point: a summary of the proposed approach, plus pointers to the existing Skill Bridge documentation that can be used as source material when drafting a concrete proposal, PR, or design comment for issue #135. Nothing here is re-specified from scratch — this is a map, not a replacement for the specs.

## The problem, briefly

Many users already have skills installed in tool-specific directories (`~/.claude/skills/`, `~/.cursor/skills/`, plugin-bundled skills, etc.) before they start using skillshare. The Agent Skills client-implementation guide establishes `~/.agents/skills/` as the canonical cross-client convention, but there is no guided workflow in skillshare to *adopt* or *claim* those already-installed skills into that shared location while preserving safety guarantees around vendor-managed directories.

Issue #135 asks for this adopt/claim workflow. Reading the issue directly is the recommended starting point.

## Proposed approach (high-level)

The workflow should take a user with existing tool-specific skill directories and walk them through a safe, previewable adoption into `~/.agents/skills/`. At a high level:

1. **Discover** skills across supported tool-specific user-level directories without failing when any of them are missing.
2. **Normalize** discoveries into a single catalog with provenance (source tool, source type, user-owned vs. managed/plugin, content hash, validity, warnings).
3. **Plan** the adoption: compute which skills are missing from the shared layer, detect same-name/different-content conflicts, and generate an explicit action plan that distinguishes symlink vs. copy, skips already-identical targets, and never writes into vendor-managed directories.
4. **Preview** the plan before any write. The preview is the product promise, not a footnote.
5. **Interactively confirm** a multi-select subset of skills to adopt.
6. **Apply** the plan atomically, recording every created artifact to skillshare's operation log so undo/prune is safe and attributable.

The key design constraints that differentiate this flow from a naive symlinker:

- **Never modify vendor-managed caches in place.** Claude plugin skills and similar are discovered as read-only sources; if the user wants cross-tool reuse, import into the shared layer first, then project outward.
- **Same-name/different-content conflicts must require explicit user input.** No silent winners.
- **Missing source directories are a no-op, not a failure.** A user without Cursor installed should see a clean discovery run.
- **Every mutation is attributable.** The adopt action feeds the same oplog/trash primitives skillshare already uses, so the existing `undo`, `prune`, and `backup` flows work without special-casing.

## How this repository's docs map onto the feature

All referenced paths are relative to this repository's root.

### Scope and framing
- [`docs/vision.md`](vision.md) — long-form framing of user ownership, the `~/.agents/skills/` canonical layer, and why safety/provenance is the core value proposition. Useful for the "why" section of the proposal.
- [`docs/product-brief.md`](product-brief.md) — concise problem statement and v1 scope. Useful for the one-paragraph summary of the feature in the issue comment.
- [`docs/prd-v1.md`](prd-v1.md) — v1 product requirements, including jobs-to-be-done, functional requirements (discovery, status, doctor, sync planning, interactive sync, safety boundaries, manifest), UX requirements (preview screen, confirmation, warnings placement), and data-model requirements. The bulk of the feature spec can be lifted directly from here.

### User experience and flow
- [`docs/user-experience.md`](user-experience.md) — the interactive flow, preview requirements, copy guidelines ("Available in Claude plugin skills", "Managed skill: import a copy…"), and trust requirements. Direct input to the UX of the adopt command.

### Architecture
- [`docs/architecture.md`](architecture.md) — source adapters, normalized skill model, sync strategy for user-owned vs. managed/plugin skills, manifest structure, and safety rules. Useful for aligning any new code with skillshare's existing `internal/` layout (`sync`, `oplog`, `trash`, `audit`, `validate`, `skillignore`).

### Implementation specs
- [`specs/001-discovery-catalog.md`](../specs/001-discovery-catalog.md) — discovery behavior, per-record fields (name, path, source_tool, source_type, managed, content_hash, valid, warnings), and test cases. Directly usable as the discovery portion of the adopt flow.
- [`specs/002-sync-planning.md`](../specs/002-sync-planning.md) — coverage matrix, conflict detection, action-plan generation (create shared copy, create native symlink, skip identical, require explicit decision for conflicts). Directly usable as the planning portion.
- [`specs/003-interactive-cli.md`](../specs/003-interactive-cli.md) — multi-select flow, preview screen, non-interactive flag equivalents, cancellation semantics. Directly usable as the interactive UX for adopt.
- [`specs/004-manifest-and-undo.md`](../specs/004-manifest-and-undo.md) — artifact tracking for safe undo/prune. In skillshare this would layer onto the existing `oplog` / `trash` / `backup` primitives rather than introduce a parallel manifest; the behavioral requirements (never delete files skillshare didn't create, idempotent remove/prune, conservative failure on manifest corruption) still apply.

### Roadmap context
- [`docs/roadmap.md`](roadmap.md) — milestone structure. Useful only for understanding how the original scope was sequenced. In skillshare's context this probably collapses into a single feature PR rather than four milestones.

## Recommended workflow for a future contributor

1. **Read [skillshare issue #135](https://github.com/runkids/skillshare/issues/135) in full**, including any recent comments. The issue may have evolved since 2026-04-23.
2. **Read skillshare's `CONTRIBUTING.md` and any `proposals/` template.** skillshare uses a proposal workflow (issue + proposal before PR for features). Honor it.
3. **Read skillshare's `internal/` packages that overlap with the work:** `sync`, `oplog`, `trash`, `backup`, `validate`, `audit`, `skillignore`, `resource`. The adopt flow should reuse these primitives rather than duplicate them.
4. **Use this repo's docs as the argument, not the implementation.** The value in these files is the product reasoning — the user persona, the safety model, the preview-before-mutation promise, the vendor-managed-boundary rule. The code scaffolding in `src/skill_bridge/` was never implemented and should not be ported directly.
5. **Draft the proposal as a comment on issue #135** (or as a file in skillshare's `proposals/` tree, per their conventions). Reference this repository for the deeper spec material so reviewers who want the detail can find it, but keep the proposal self-contained enough to decide on without clicking away.
6. **Scope the first PR narrowly.** Discovery + a dry-run preview is a meaningful first slice. Interactive adopt and conflict handling can be follow-ups.

## Open questions the proposal will need to answer

Several decisions that were deferred in this repo will need concrete answers before skillshare can accept a PR:

- **Symlink vs. copy as the default projection.** skillshare already exposes `--mode symlink|copy` per target; the adopt flow should explicitly pick a safe default and honor existing per-target mode settings.
- **Handling plugin-managed skills.** The current thinking is: never write into plugin cache paths; instead import the plugin's skill into the shared layer and let the existing sync machinery project outward from there. Confirm this matches how skillshare already handles `hub`/`git`-tracked resources.
- **Conflict-resolution UX.** The existing `docs/user-experience.md` proposes a checkbox-style multi-select with an explicit preview screen; skillshare's existing TUI patterns should take precedence where they conflict.
- **Where the adopt command lives in skillshare's command surface.** Possible options include `skillshare adopt`, a flag on `skillshare sync`, or a subcommand under a new `claim`/`import` verb. The issue comments may already have a preferred shape.
- **Scope: skills only, or also agents/extras.** skillshare recently added `agents` and `extras` (rules, commands, prompts). The adopt flow could be skill-only for v1 and extend later, or unify from the start. Align with how skillshare is currently talking about it on the issue.

## What this contribution is not

- Not a parallel implementation. Don't port `src/skill_bridge/cli.py` — it's a placeholder and was never written to be real.
- Not a rename. skillshare is the product; this work folds into it.
- Not an ecosystem change. The `~/.agents/skills/` convention is already established in the Agent Skills client-implementation guide; nothing here proposes changing the standard.

## References

- Target issue: [skillshare#135](https://github.com/runkids/skillshare/issues/135)
- Related skillshare issues worth reading for context: [#95 (MCP support)](https://github.com/runkids/skillshare/issues/95), [#133 (plugin support)](https://github.com/runkids/skillshare/issues/133), [#138 (native plugin and hook sync)](https://github.com/runkids/skillshare/issues/138)
- Agent Skills standard: [agentskills.io](https://agentskills.io/home), [specification](https://agentskills.io/specification), [client-implementation guide](https://agentskills.io/client-implementation/adding-skills-support)
- skillshare repository: [runkids/skillshare](https://github.com/runkids/skillshare)
