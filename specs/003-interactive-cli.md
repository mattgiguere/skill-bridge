# Spec 003 — Interactive CLI

## Context

The core product promise is a high-trust interactive terminal experience that feels closer to package installation than manual file wrangling.

## Goals

- Let users inspect and sync without memorizing flags
- Support multi-select skill choices
- Show a preview before mutation
- Keep the experience fast and legible in a standard terminal

## Entry Points

- `skill-bridge`
- `skill-bridge sync --interactive`

## Flow

1. Scan supported sources
2. Show summary counts by source
3. Let the user filter by source, target, or managed/user-owned status
4. Present a multi-select list of candidate skills
5. Show proposed actions for the selected skills
6. Ask for confirmation
7. Apply the plan
8. Show summary and restart guidance if relevant

## UX Requirements

- Skills must show source and ownership status inline.
- Managed/plugin skills must be clearly labeled.
- The preview must identify symlink vs copy behavior.
- Warnings should be attached to the affected skill, not dumped separately without context.

## Non-interactive Support

Every interactive action should have a flag-driven equivalent for scripting.

## Acceptance Criteria

- Users can select multiple skills in one pass.
- Users can cancel cleanly at any point before apply.
- The preview screen is sufficient to understand what will happen without reading docs.
- Output remains useful over SSH and in standard terminal emulators.
