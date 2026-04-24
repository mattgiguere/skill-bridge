# Product Brief

For the deeper strategic narrative, see `docs/vision.md`.
For the current v1 product definition, see `docs/prd-v1.md`.

## Problem

Users increasingly work across multiple agentic coding tools, but skills remain fragmented across client-specific locations and vendor-specific plugin systems. Even when the underlying skill format is portable, the user experience is not.

Today, advanced users still need to manually answer questions like:

- Which skills do I have installed in Claude Code?
- Which of those are personal skills versus plugin-provided skills?
- Which are already shared in `~/.agents/skills/`?
- Which are missing from Codex, Cursor, or Warp?
- Which skills are safe to sync, and which should remain read-only?

Skill Bridge exists to answer those questions clearly and then help users act on them.

## Users

### Primary users

- Individual power users who actively use more than one coding agent
- Developers managing a personal skill library
- Early adopters of the Agent Skills open standard

### Secondary users

- Teams standardizing on a shared personal or project skill workflow
- Plugin authors who want to validate portability
- Agent ecosystem maintainers who want a reference sync tool

## Goals

- Discover skills across supported tools at the global user level
- Normalize those skills into a single inventory
- Show where each skill is available and where it is missing
- Provide a safe interactive flow for syncing selected skills
- Respect tool-managed or vendor-managed skill sources

## Non-goals for v1

- Project-level skill synchronization
- Remote marketplace installation
- Live filesystem watching
- Editing skill contents in-app
- Supporting every possible agent product from day one

## Product Principles

- Safety first
- Clear provenance
- Non-destructive defaults
- Shared standard first, vendor specifics second
- Great terminal UX over maximum feature count

## v1 Definition

A useful v1 lets a user:

1. scan their global skills across supported tools
2. see a clear availability matrix
3. select multiple skills to sync interactively
4. preview the exact changes before they happen
5. apply those changes safely
6. prune only the artifacts Skill Bridge created

## Early Success Criteria

- Users can understand their skill inventory without reading multiple config directories manually
- Users can sync the most common personal-skill cases in a few keystrokes
- Users do not accidentally mutate managed plugin directories
- Rerunning the tool is predictable and idempotent
