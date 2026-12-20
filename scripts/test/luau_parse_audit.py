#!/usr/bin/env python3
"""Luau parse audit for the beta project and the map project (Pass 113, TEST ONLY).

Walks every `.luau` file under `projects/hidden-gems-beta` and `projects/hidden-gems`,
runs the real Luau parser on each file, and writes one line per file to a capture log:
clean, skipped false-alarm class, or failing with line, column and reason.

A file that fails to parse is a dead script in Studio. This tool reports only; it never
edits source. Exit codes: 0 when all checked files parse, 1 when any file fails, 2 when
no Luau parser is installed; faults exit 1.

Usage:
    python3 scripts/test/luau_parse_audit.py
    python3 scripts/test/luau_parse_audit.py --log captures/pickaxe-feel-pass113/luau-parse-audit.log
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROOTS = (
    ROOT / "projects" / "hidden-gems-beta",
    ROOT / "projects" / "hidden-gems",
)
DEFAULT_LOG = ROOT / "captures" / "pickaxe-feel-pass113" / "luau-parse-audit.log"
EXCLUDED_PARTS = {".git", ".tools", "node_modules", "__pycache__"}
SYNTAX_RE = re.compile(
    r"^(?P<file>.+?)\((?P<line>\d+),(?P<col>\d+)\): (?P<kind>SyntaxError): (?P<message>.+)$"
)
TIMEOUT = 60


def find_parser() -> tuple[str | None, Path | None]:
    """Prefer luau-analyze, then luau-lsp, on PATH or in the repo's .tools folder."""
    for name in ("luau-analyze", "luau-lsp"):
        found = shutil.which(name)
        if found and os.access(found, os.X_OK):
            return name, Path(found)
        local = ROOT / ".tools" / name
        if local.is_file() and os.access(local, os.X_OK):
            return name, local
    return None, None


def skip_class(path: Path) -> str | None:
    """Return the false-alarm class to skip, or None for a normal Luau script.

    Only files that are not Luau scripts belong here: data-only tables and Studio-only
    scripts marked with their header tag or filename suffix. Current trees have none;
    the rule stays so a future false alarm is named instead of counted as a fault.
    """
    name = path.name.lower()
    try:
        head = path.read_text(encoding="utf-8", errors="replace").splitlines()[:3]
    except OSError:
        head = []
    first = head[0].strip().lower() if head else ""
    if "--!data-table" in first or name.endswith(".data.luau"):
        return "data-table"
    if "--!studio-only" in first or name.endswith(".studio.luau"):
        return "studio-only"
    return None


def luau_files() -> list[Path]:
    """Every .luau file in the beta project and the map project, sorted."""
    found: list[Path] = []
    for base in ROOTS:
        for path in base.rglob("*.luau"):
            if any(part in EXCLUDED_PARTS for part in path.parts):
                continue
            found.append(path)
    return sorted(found)


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT.resolve()))
    except (OSError, ValueError):
        return str(path)


def parse_file(parser_name: str, parser: Path, path: Path) -> list[dict]:
    """Run the parser on one file and return its SyntaxError diagnostics."""
    executable = str(parser)
    if parser_name == "luau-analyze":
        command = [executable, str(path)]
    else:
        command = [executable, "analyze", str(path)]
    run = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=TIMEOUT)
    output = (run.stdout or "") + "\n" + (run.stderr or "")
    if run.returncode not in (0, 1):
        raise RuntimeError(
            "%s exited with code %d for %s: %s"
            % (parser_name, run.returncode, display_path(path), output.strip()[:300])
        )
    errors = []
    for line in output.splitlines():
        match = SYNTAX_RE.match(line.strip())
        if match:
            errors.append(
                {
                    "file": display_path(path),
                    "line": int(match.group("line")),
                    "col": int(match.group("col")),
                    "message": match.group("message"),
                }
            )
    return errors


def audit(log_path: Path = DEFAULT_LOG) -> dict:
    """Parse every file, write the full list to log_path and return the summary."""
    parser_name, parser = find_parser()
    if parser is None:
        raise SystemExit(
            "no Luau parser installed (luau-analyze or luau-lsp); "
            "run bash scripts/setup_tools.sh luau"
        )
    files = luau_files()
    lines = [
        "# Luau parse audit - beta project and map project (Pass 113, TEST ONLY)",
        "# parser: %s" % parser_name,
        "# roots: projects/hidden-gems-beta, projects/hidden-gems",
    ]
    clean = 0
    failing = 0
    skipped = 0
    for path in files:
        rel = display_path(path)
        cls = skip_class(path)
        if cls is not None:
            skipped += 1
            lines.append("SKIP:%s %s" % (cls, rel))
            continue
        errors = parse_file(parser_name, parser, path)
        if errors:
            failing += 1
            for error in errors:
                lines.append(
                    "FAIL %s:%d:%d SyntaxError: %s"
                    % (error["file"], error["line"], error["col"], error["message"])
                )
        else:
            clean += 1
            lines.append("CLEAN %s" % rel)
    checked = len(files) - skipped
    lines.append(
        "SUMMARY total=%d checked=%d clean=%d failing=%d skipped=%d parser=%s"
        % (len(files), checked, clean, failing, skipped, parser_name)
    )
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {
        "total": len(files),
        "checked": checked,
        "clean": clean,
        "failing": failing,
        "skipped": skipped,
        "parser": parser_name,
        "log": str(log_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit every .luau file in beta and map projects.")
    parser.add_argument(
        "--log",
        default=str(DEFAULT_LOG),
        help="capture log path (default: captures/pickaxe-feel-pass113/luau-parse-audit.log)",
    )
    args = parser.parse_args()
    summary = audit(Path(args.log))
    print(
        "SUMMARY total=%d checked=%d clean=%d failing=%d skipped=%d parser=%s"
        % (
            summary["total"],
            summary["checked"],
            summary["clean"],
            summary["failing"],
            summary["skipped"],
            summary["parser"],
        )
    )
    print("log: %s" % summary["log"])
    return 1 if summary["failing"] else 0


if __name__ == "__main__":
    sys.exit(main())
