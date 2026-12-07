#!/usr/bin/env python3
"""Roblox production CLI: scaffold a Rojo project, materialize artifacts, build it.

Examples
--------
    python3 scripts/roblox_build.py scaffold --dest toolbox/my-game --name "Hidden Gems"
    python3 scripts/roblox_build.py materialize --project toolbox/my-game --artifact out.md
    python3 scripts/roblox_build.py materialize --project toolbox/my-game --artifact - < out.md
    python3 scripts/roblox_build.py build --project toolbox/my-game --test --lint

Exit codes: 0 ok, 2 configuration or tool error, 3 refused or verification failed.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import roblox  # noqa: E402

EXIT_OK = 0
EXIT_CONFIG = 2
EXIT_BLOCKED = 3


def _report(result: roblox.ToolResult) -> None:
    state = "ok  " if result.ok else "FAIL"
    print(f"{state} {result.tool}: {' '.join(result.command[1:])}")
    if result.output is not None:
        size = result.output.stat().st_size if result.output.exists() else 0
        print(f"     -> {result.output} ({size} bytes)")
    if not result.ok:
        detail = result.detail()
        if detail:
            print(f"     {detail}", file=sys.stderr)


def cmd_scaffold(args: argparse.Namespace) -> int:
    project = roblox.scaffold(args.dest, args.name)
    print(project)
    print(f"next: python3 scripts/roblox_build.py build --project {project} --test --lint")
    return EXIT_OK


def cmd_materialize(args: argparse.Namespace) -> int:
    if args.artifact == "-":
        text = sys.stdin.read()
        label = "<stdin>"
    else:
        path = Path(args.artifact)
        if not path.is_file():
            print(f"artifact not found: {path}", file=sys.stderr)
            return EXIT_CONFIG
        text = path.read_text(encoding="utf-8")
        label = str(path)

    try:
        written = roblox.materialize(text, args.project)
    except roblox.ArtifactError as exc:
        print(f"refused {label}: {exc}", file=sys.stderr)
        return EXIT_BLOCKED

    for path in written:
        print(f"wrote {path}")
    print(f"{len(written)} file(s) materialized from {label}")
    return EXIT_OK


def cmd_build(args: argparse.Namespace) -> int:
    results: list[roblox.ToolResult] = []
    try:
        results.append(roblox.rojo_build(args.project, args.out))
        if results[-1].ok:
            if args.lint:
                results.append(roblox.luau_analyze(args.project))
            if args.test:
                results.extend(roblox.luau_test(args.project))
            if args.selene:
                results.append(roblox.selene_check(args.project))
    except roblox.ToolMissing as exc:
        print(f"config error: {exc}", file=sys.stderr)
        return EXIT_CONFIG
    except roblox.ArtifactError as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return EXIT_BLOCKED

    for result in results:
        _report(result)
    if not all(result.ok for result in results):
        print(f"{sum(1 for r in results if not r.ok)} check(s) failed", file=sys.stderr)
        return EXIT_BLOCKED
    print(json.dumps({"project": str(Path(args.project).resolve()), "ok": True}))
    return EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="roblox_build", description="Scaffold, materialize and build a Roblox project"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    scaffold = sub.add_parser("scaffold", help="copy the Rojo template into a new project")
    scaffold.add_argument("--dest", required=True, help="new project directory")
    scaffold.add_argument("--name", required=True, help="Rojo project name")
    scaffold.set_defaults(func=cmd_scaffold)

    materialize = sub.add_parser(
        "materialize", help="write `-- file: path.luau` blocks from a Markdown artifact"
    )
    materialize.add_argument("--project", required=True)
    materialize.add_argument("--artifact", required=True, help="Markdown file, or - for stdin")
    materialize.set_defaults(func=cmd_materialize)

    build = sub.add_parser("build", help="rojo build, then type check and test if asked")
    build.add_argument("--project", required=True)
    build.add_argument("--out", help="output .rbxlx (default: <project>/build/<name>.rbxlx)")
    build.add_argument("--lint", action="store_true", help="strict type check (luau-analyze)")
    build.add_argument("--test", action="store_true", help="run tests/*.spec.luau with luau")
    build.add_argument(
        "--selene", action="store_true", help="also run selene (needs a Roblox std)"
    )
    build.set_defaults(func=cmd_build)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
