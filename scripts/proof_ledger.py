#!/usr/bin/env python3
"""Check docs/PROOF-LEDGER.md: every row has a proof, and every PLAY FRAME path exists.

    python3 scripts/proof_ledger.py --check
    python3 scripts/proof_ledger.py --check --ledger path/to/ledger.md
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"


def parse_rows(text: str) -> list[tuple[int, list[str]]]:
    rows: list[tuple[int, list[str]]] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if not cells:
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        if cells[-1].lower() == "proof" or cells[0].lower() in ("area", "section", "kind", "round"):
            continue
        rows.append((lineno, cells))
    return rows


def check_ledger(path: Path) -> int:
    if not path.is_file():
        print(f"proof ledger: missing ledger file {path}", file=sys.stderr)
        return 1

    play_rows = 0
    pc_rows = 0
    test_rows = 0
    failures: list[str] = []

    for lineno, cells in parse_rows(path.read_text(encoding="utf-8")):
        if len(cells) < 5:
            failures.append(f"line {lineno}: row has no proof value")
            continue
        proof = cells[-1].strip()
        if not proof:
            failures.append(f"line {lineno}: row has no proof value")
            continue
        if proof == "TEST ONLY":
            test_rows += 1
            continue
        if proof.startswith("PC ONLY "):
            pc_rows += 1
            raw_paths = proof[len("PC ONLY "):].strip()
            paths = raw_paths.replace(",", " ").split()
            if not paths:
                failures.append(f"line {lineno}: PC ONLY has no path")
            continue
        if proof.startswith("PLAY FRAME "):
            play_rows += 1
            raw_paths = proof[len("PLAY FRAME "):].strip()
            paths = raw_paths.replace(",", " ").split()
            if not paths:
                failures.append(f"line {lineno}: PLAY FRAME has no path")
                continue
            for raw_path in paths:
                full = (ROOT / raw_path).resolve()
                try:
                    full.relative_to(ROOT.resolve())
                except ValueError:
                    failures.append(f"line {lineno}: frame path leaves the repo: {raw_path}")
                    continue
                if not full.is_file():
                    failures.append(f"line {lineno}: missing frame: {raw_path}")
            continue
        failures.append(f"line {lineno}: proof must be PLAY FRAME <path>, PC ONLY <path> or TEST ONLY, got {proof!r}")

    print(f"PLAY FRAME: {play_rows} rows; PC ONLY: {pc_rows} rows; TEST ONLY: {test_rows} rows")
    for failure in failures:
        print(f"proof ledger: {failure}", file=sys.stderr)
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the proof ledger.")
    parser.add_argument("--check", action="store_true", help="check the ledger and exit non-zero on failure")
    parser.add_argument("--ledger", type=Path, default=DEFAULT_LEDGER, help="ledger path (default docs/PROOF-LEDGER.md)")
    args = parser.parse_args(argv)
    if not args.check:
        parser.print_help()
        return 2
    return check_ledger(args.ledger)


if __name__ == "__main__":
    sys.exit(main())
