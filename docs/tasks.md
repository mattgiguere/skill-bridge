# Tasks

> **Paused — see [`README.md`](../README.md).**
>
> This backlog was shelved on 2026-04-23 when product exploration surfaced [`runkids/skillshare`](https://github.com/runkids/skillshare) as an active, mature implementation of the same scope. The items below are retained as product thinking only and are not being worked on. For how this work can still be useful, see [`skillshare-issue-135-contribution.md`](skillshare-issue-135-contribution.md).

## Initial backlog

1. Implement source discovery across global user-level directories.
   Spec: `specs/001-discovery-catalog.md`

2. Implement sync planning and conflict detection.
   Spec: `specs/002-sync-planning.md`

3. Implement an interactive multi-select CLI flow.
   Spec: `specs/003-interactive-cli.md`

4. Implement manifest tracking, remove, and prune behavior.
   Spec: `specs/004-manifest-and-undo.md`

5. Add tests for discovery, planning, and safe mutation behavior.

6. Evaluate whether `questionary` or a similar prompt library is worth adding for v1 interactive UX.

7. Decide the public install story:
   - `pip --user`
   - `pipx`
   - `uv tool install`
   - `make install`

8. Decide which tools are officially supported in the first public release.

## Open product questions

- Should vendor-managed plugin skills always be copied into a bridge-managed shared directory, or should direct symlinks be allowed with strong warnings?
- Should `~/.codex/skills/` be treated as a first-class target, a compatibility target, or a transitional target only?
- Should the default sync action prefer shared-first normalization, or direct tool-to-tool projection when the shared layer is missing?
- How opinionated should the tool be about repairing user setups automatically?
