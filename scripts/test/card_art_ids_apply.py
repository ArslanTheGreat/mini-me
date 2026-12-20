#!/usr/bin/env python3
"""Apply the Roblox ids from the filled upload sheet into both CardArtIds.luau files.

Run:
  python3 scripts/test/card_art_ids_apply.py <sheet>            # dry run, writes nothing
  python3 scripts/test/card_art_ids_apply.py <sheet> --apply    # write both CardArtIds.luau files

The sheet is docs/CARD-ART-UPLOAD.md (or a filled copy). Existing rows keep their id when the new
column is blank. A missing girl needs a positive whole-number Roblox id; a blank, invalid or duplicate
id is refused and nothing is written. Dry run is the default and prints each SET and SAME line.
Apply writes both project copies, re-runs the coverage check, and rolls both files back if anything
fails. TEST ONLY. No id is invented here; the sheet is the only source of new ids.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import card_art_check as art_check
import card_art_ids_check as coverage

BETA_IDS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArtIds.luau"
MAP_IDS = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArtIds.luau"
STAGE_PREFIX = ".card-art-ids-"


def read_sheet(path: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        parts = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(parts) < 4:
            continue
        first = parts[0]
        if first in ("girl", "girl id") or set(first) <= set("-: "):
            continue
        rows.append({"girl": first, "file": parts[1], "current": parts[2], "new": parts[3]})
    return rows


def build_ids_text(old: str, final: dict[str, str]) -> str:
    marker = "return {"
    head_end = old.index(marker) + len(marker)
    end = old.rfind("}")
    head = old[:head_end]
    tail = old[end:]
    body = "".join(f'\n\t{k} = "{final[k]}",' for k in sorted(final))
    return head + body + "\n" + tail


def _write_atomic(path: Path, data: bytes) -> None:
    fd, temp_name = tempfile.mkstemp(prefix=STAGE_PREFIX, dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def _rollback(committed: list[tuple[Path, bytes]]) -> list[str]:
    errors: list[str] = []
    for path, old in reversed(committed):
        try:
            _write_atomic(path, old)
        except Exception as exc:  # pragma: no cover
            errors.append(f"{path}: {exc}")
    return errors


def apply_sheet(
    sheet: Path,
    *,
    apply: bool = False,
    beta_ids: Path = BETA_IDS,
    map_ids: Path = MAP_IDS,
    fail_after: int | None = None,
) -> int:
    if not sheet.is_file():
        print(f"CARD ART IDS APPLY: FAIL - sheet not found: {sheet}; nothing written")
        return 1
    if not beta_ids.is_file() or not map_ids.is_file():
        print("CARD ART IDS APPLY: FAIL - CardArtIds file not found; nothing written")
        return 1
    girls = art_check.girl_ids()
    beta_text = beta_ids.read_text(encoding="utf-8")
    map_text = map_ids.read_text(encoding="utf-8")
    if beta_text != map_text:
        print("DIFF BETA and map CardArtIds are not identical; nothing written")
        print("CARD ART IDS APPLY: FAIL - 1 problem(s); nothing written")
        return 1
    actual = coverage.parse_ids_text(beta_text)
    rows = read_sheet(sheet)
    by_girl: dict[str, dict[str, str]] = {}
    errors: list[str] = []
    for row in rows:
        girl = row["girl"]
        if girl not in girls:
            errors.append(f"UNKNOWN {girl}: not a roster girl id")
            continue
        if girl in by_girl:
            errors.append(f"DUPLICATE ROW {girl}: sheet has more than one row for her")
            continue
        by_girl[girl] = row
        expected_file = f"{girl}.jpg"
        if row["file"] != expected_file:
            errors.append(f"BAD FILE {girl}: sheet says {row['file']}, need {expected_file}")
        current_real = actual.get(girl, "none")
        if row["current"] != current_real:
            errors.append(f"STALE {girl}: sheet current is {row['current']}, CardArtIds has {current_real}")
    for girl in girls:
        if girl not in by_girl:
            errors.append(f"MISSING ROW {girl}: sheet has no row for her")

    final: dict[str, str] = {}
    for girl in girls:
        row = by_girl.get(girl)
        if row is None:
            continue
        new = row["new"].strip()
        current = actual.get(girl)
        if new != "":
            if not re.fullmatch(r"[1-9][0-9]*", new):
                errors.append(f"INVALID {girl} = \"{new}\": id must be a positive whole number in digits")
                continue
            final[girl] = new
        elif current is not None:
            final[girl] = current
        else:
            errors.append(f"BLANK {girl}: fill the Roblox id for {girl}.jpg in the blank column")

    owners: dict[str, list[str]] = {}
    for girl, value in final.items():
        owners.setdefault(value, []).append(girl)
    for value, names in sorted(owners.items()):
        if len(names) > 1:
            errors.append(f"DUPLICATE {value}: used by {', '.join(sorted(names))}")

    if errors:
        for line in errors:
            print(line)
        print(f"CARD ART IDS APPLY: FAIL - {len(errors)} problem(s); nothing written")
        return 1

    changed = [g for g in girls if final[g] != actual.get(g)]
    same = [g for g in girls if final[g] == actual.get(g)]
    if not apply:
        print("DRY RUN - no files written")
        for girl in girls:
            if girl in changed:
                print(f'WOULD SET {girl} = "{final[girl]}"')
            else:
                print(f'SAME {girl} = "{final[girl]}"')
        print(f"CARD ART IDS APPLY: DRY RUN OK - {len(changed)} to set, {len(same)} same in both CardArtIds.luau; "
              "run again with --apply to write")
        return 0

    new_text = build_ids_text(beta_text, final)
    new_bytes = new_text.encode("utf-8")
    old_bytes = {"beta": beta_text.encode("utf-8"), "map": map_text.encode("utf-8")}
    committed: list[tuple[Path, bytes]] = []
    try:
        for girl in girls:
            if girl in changed:
                print(f'SET {girl} = "{final[girl]}"')
            else:
                print(f'SAME {girl} = "{final[girl]}"')
        steps = 0
        for key, path in (("beta", beta_ids), ("map", map_ids)):
            if fail_after is not None and steps >= fail_after:
                raise RuntimeError(f"simulated failure after {steps} files")
            _write_atomic(path, new_bytes)
            committed.append((path, old_bytes[key]))
            steps += 1
        if coverage.check(beta_ids, map_ids) != 0:
            raise RuntimeError("coverage check failed after write")
        print(f"CARD ART IDS APPLY: OK - {len(changed)} ids written in both CardArtIds.luau; "
              f"coverage {len(final)}/{len(girls)}")
        return 0
    except Exception as exc:
        errs = _rollback(committed)
        if errs:
            print("CARD ART IDS APPLY: FAIL - rollback had errors: " + "; ".join(errs))
        else:
            print(f"CARD ART IDS APPLY: FAIL - {exc}; nothing written (rolled back all changes)")
        return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sheet", type=Path, help="filled docs/CARD-ART-UPLOAD.md sheet")
    parser.add_argument("--apply", action="store_true", help="write ids into both CardArtIds.luau files")
    parser.add_argument("--beta-ids", type=Path, default=BETA_IDS, help=argparse.SUPPRESS)
    parser.add_argument("--map-ids", type=Path, default=MAP_IDS, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    return apply_sheet(args.sheet, apply=args.apply, beta_ids=args.beta_ids, map_ids=args.map_ids)


if __name__ == "__main__":
    raise SystemExit(main())
