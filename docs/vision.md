# Vision

## One-sentence vision

Skill Bridge makes Agent Skills feel portable, trustworthy, and user-owned across every coding agent that adopts the open standard.

## Product vision

Agent Skills are becoming the most important portable layer in the coding-agent stack.

Models will change. Tools will change. Vendor features will come and go. But the workflows, heuristics, review checklists, debugging playbooks, and domain knowledge that users encode as skills are durable assets. Those assets should not become stranded inside one product's private directory structure or plugin ecosystem.

Skill Bridge exists to give users control over that layer.

Our vision is that a developer can build a personal skill library once, understand exactly where it lives, and confidently use it across Claude Code, Codex, Cursor, Warp, and future tools without manual file spelunking, copy-paste duplication, or fear of breaking vendor-managed state.

## The future we want to create

In the future, skills should behave more like a well-managed package ecosystem than a collection of hidden markdown files:

- discoverable
- inspectable
- portable
- safe to reuse
- easy to validate
- easy to share

Skill Bridge's role is to become the trusted local control plane for that experience.

## Why now

Three shifts are happening at once:

1. The Agent Skills open standard is making skill portability real.
2. Power users are increasingly working across multiple coding agents.
3. The current user experience is still fragmented, filesystem-heavy, and vendor-specific.

That creates a clear wedge: users already have portable assets, but they do not yet have a great tool for managing them.

## Product thesis

If skills are the durable behavioral layer of coding agents, then the winning infrastructure around skills will prioritize:

- user ownership over vendor lock-in
- filesystem truth over opaque registries
- shared standards over proprietary indirection
- safety and provenance over convenience theater

Skill Bridge should be the tool users trust when they ask:

- What skills do I actually have?
- Which ones are user-owned versus managed by a tool?
- Which ones are portable already?
- Which ones are missing in the tool I want to use today?
- How do I safely make them available everywhere?

## Who we serve first

### Primary user

The cross-agent power user:

- uses two or more coding agents regularly
- has accumulated personal skills or plugin-provided skills
- cares about quality and repeatability
- is comfortable in the terminal, but does not want to hand-maintain five different skill directories

### Secondary users

- team leads standardizing shared agent workflows
- plugin and skill authors validating portability
- early adopters of the Agent Skills ecosystem

## What makes Skill Bridge different

### 1. Vendor-neutral by design

Skill Bridge does not ask the user to pick a winner. It helps them preserve leverage across tools.

### 2. Safety is the product

This is not just a sync script. The core value is safe understanding before action:

- provenance
- preview
- conflict detection
- manifest-backed cleanup
- strong boundaries around managed directories

### 3. Open-standard first

The shared `~/.agents/skills/` layer is the center of gravity. Tool-native directories matter, but they are compatibility surfaces, not the strategic heart of the product.

### 4. Local-first and transparent

The system should be inspectable with ordinary filesystem tools. Users should never need to trust hidden cloud state to understand their own skills.

## Product promise

Skill Bridge will help users:

- understand their skill inventory in minutes
- adopt a sane shared-skill setup without breaking existing tools
- safely reuse plugin-provided or tool-native skills elsewhere when appropriate
- clean up and maintain that setup over time

## Strategic horizon

### Horizon 1: Inventory and sync

Become the best tool for discovering, comparing, and safely synchronizing global skills across supported tools.

### Horizon 2: Validation and repair

Help users detect malformed skills, stale plugin references, broken symlinks, name collisions, and portability issues before they cause subtle failures.

### Horizon 3: Packaging and sharing

Support import/export, compatibility reporting, and team-ready distribution patterns for skills built on the open standard.

### Horizon 4: Ecosystem infrastructure

Become the neutral interoperability layer for the Agent Skills ecosystem: the tool users reach for when they switch agents, audit their setup, or publish reusable skill libraries.

## Design principles

### User-owned over tool-owned

When in doubt, preserve user control and make ownership boundaries visible.

### Preview before mutation

Any operation that changes the filesystem should be previewable and easy to cancel.

### Clear before clever

If a feature is powerful but hard to understand, it is not ready yet.

### Shared layer first

The more we can center the user's setup around standard, vendor-neutral skill paths, the better the product will age.

### Respect managed systems

Do not mutate plugin caches or internal tool directories in place. Bridge them safely instead.

## Why open source matters

Skill Bridge should eventually be public because its credibility depends on transparency.

Users need to trust that:

- it does not silently rewrite vendor-managed state
- it does not invent a new closed ecosystem around skills
- it treats the open standard as a shared public good

Open source is not just a distribution strategy here. It is part of the product's trust model.

## North star

The long-term test for Skill Bridge is simple:

When a user adopts a new coding agent, they should not think "I need to rebuild my skill setup from scratch."

They should think:

"I already own this layer. Skill Bridge will help me bring it over safely."
