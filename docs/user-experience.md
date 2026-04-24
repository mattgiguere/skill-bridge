# User Experience

## Design Goal

Skill Bridge should feel like a trustworthy package manager for personal skills.

The user should always know:

- what was found
- where it came from
- whether it is user-owned or managed
- what will happen if they sync it
- how to undo or clean up bridge-managed projections later

## UX Principles

- Show provenance next to every skill
- Separate discovery from mutation
- Make selection easy and confirmation explicit
- Use plain language instead of implementation jargon where possible
- Reserve warnings for real risk so they remain high-signal

## Core Flows

### 1. Inventory

Entry point:

```bash
skill-bridge
```

Default behavior:

- scan supported sources
- show a grouped summary
- highlight missing coverage across targets
- invite the user into either a status-only flow or an interactive sync flow

### 2. Interactive sync

Entry point:

```bash
skill-bridge sync --interactive
```

Proposed flow:

1. Select source scopes
2. Review discovered skills
3. Filter to "missing somewhere" or "managed only" if desired
4. Multi-select skills
5. Review proposed target actions
6. Confirm
7. Apply
8. Show summary and any restart guidance

### 3. Status view

Entry point:

```bash
skill-bridge status
```

This should produce a clear matrix like:

```text
NAME               SOURCE          TYPE      SHARED  CLAUDE  CODEX  CURSOR  WARP
update-context     claude-project  user      no      yes     no     no      no
brainstorming      claude-plugin   managed   no      yes     no     no      no
pdf-processing     shared          user      yes     no      yes    yes     yes
```

### 4. Doctor

Entry point:

```bash
skill-bridge doctor
```

This flow should help the user resolve:

- invalid `SKILL.md` files
- broken symlinks
- duplicate names with different contents
- vendor cache paths that no longer exist
- targets that are not writable or not in use

## Planned Interaction Model

For v1, a simple terminal prompt flow is enough. The likely interaction stack is:

- plain table output for scan/status/doctor
- checkbox selection for multi-select sync
- confirmation prompt before mutation

A full-screen TUI is probably unnecessary for the first release.

## UX Copy Guidelines

Prefer:

- "Available in Claude plugin skills"
- "Missing from shared skills"
- "Managed skill: import a copy into shared skills if you want to reuse it elsewhere"

Avoid:

- "hydrate source adapters"
- "materialize projection graph"
- "synchronize provider-owned assets"

## User Trust Requirements

The preview step must always answer:

- What paths will be created?
- Will this be a symlink or a copy?
- Are any existing files being replaced?
- Is any source directory managed by another tool?

If the answer is surprising, the tool should pause and ask.
