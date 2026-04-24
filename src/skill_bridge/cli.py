"""Minimal CLI scaffold for Skill Bridge."""

from __future__ import annotations

import argparse
import sys
from textwrap import dedent

from skill_bridge import __version__


PLACEHOLDER_MESSAGE = dedent(
    """
    Skill Bridge is paused. See runkids/skillshare for a working tool
    that covers the same scope:

      https://github.com/runkids/skillshare

    Install with:
      brew install skillshare

    This repository is retained as a product-thinking artifact only.
    See README.md for rationale and
    docs/skillshare-issue-135-contribution.md for how the work here can
    still be used as input to a skillshare contribution.
    """
).strip()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="skill-bridge",
        description=(
            "Discover, compare, and sync Agent Skills across Claude Code, "
            "Codex, Cursor, Warp, and other compatible tools."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command")

    scan = subparsers.add_parser("scan", help="Scan skill sources and print a raw inventory.")
    scan.add_argument("--json", action="store_true", help="Print machine-readable JSON output.")

    subparsers.add_parser("status", help="Show a normalized cross-tool skill matrix.")

    sync = subparsers.add_parser("sync", help="Plan or apply skill sync operations.")
    sync.add_argument(
        "--interactive",
        action="store_true",
        help="Launch the interactive multi-select sync flow.",
    )
    sync.add_argument("--dry-run", action="store_true", help="Preview changes without applying them.")

    subparsers.add_parser("doctor", help="Inspect the local setup for problems and risky states.")
    subparsers.add_parser("prune", help="Remove stale bridge-managed artifacts.")

    remove = subparsers.add_parser("remove", help="Remove bridge-managed projections for a skill.")
    remove.add_argument("skill_name", help="The normalized skill name to remove.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        print()
        print(PLACEHOLDER_MESSAGE)
        return 0

    print(f"{args.command}: {PLACEHOLDER_MESSAGE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
