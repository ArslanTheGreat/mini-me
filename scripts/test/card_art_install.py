#!/usr/bin/env python3
"""Install a checked card art folder into the real card art folders.

Run:
  python3 scripts/test/card_art_install.py <folder>                  # dry run, writes nothing
  python3 scripts/test/card_art_install.py <folder> --apply          # copy all 43 files
  python3 scripts/test/card_art_install.py <folder> --apply --force  # overwrite a different file

The folder must pass scripts/test/card_art_check.py first. A dry run is the default and prints exactly
what it would copy. Apply copies all 43 files into both the BETA folder and the map folder, and re-runs
the checker on both. All files land or none do: a conflict, a copy error or a failed final check rolls
back every file changed in this run. TEST ONLY; it writes only the two named art folders when --apply
is given.
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import card_art_check as checker

BETA_DEST = ROOT / "projects" / "hidden-gems-beta" / "assets" / "card-art"
MAP_DEST = ROOT / "projects" / "hidden-gems" / "assets" / "card-art"
STAGE_PREFIX = ".card-art-install-"


def _show(path: Path) -> str:
    """Show a path relative to the repo root when it is inside it, so output is short and exact."""
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return str(path)


def _plan_one(dest: Path, source: Path, ids: list[str], force: bool) -> tuple[list[tuple[str, str, Path, Path]], list[str]]:
    actions: list[tuple[str, str, Path, Path]] = []
    conflicts: list[str] = []
    if dest.exists() and not dest.is_dir():
        conflicts.append(f"CONFLICT {_show(dest)}: destination is not a folder; move it by hand")
        return actions, conflicts
    for girl in ids:
        name = f"{girl}.jpg"
        src = source / name
        target = dest / name
        if target.exists() or target.is_symlink():
            if target.is_file():
                if target.read_bytes() == src.read_bytes():
                    actions.append(("same", name, src, target))
                elif force:
                    actions.append(("overwrite", name, src, target))
                else:
                    conflicts.append(
                        f"CONFLICT {_show(target)}: a different file is already there; use --force to overwrite it"
                    )
            else:
                conflicts.append(f"CONFLICT {_show(target)}: a folder is in the way; move it by hand")
        else:
            actions.append(("copy", name, src, target))
    return actions, conflicts


def _stage_file(dest_dir: Path, stage_dir: Path, name: str, data: bytes) -> Path:
    stage = stage_dir / name
    with open(stage, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    return stage


def _rollback(committed: list[tuple[Path, bytes | None]]) -> list[str]:
    errors: list[str] = []
    for target, old in reversed(committed):
        try:
            if old is None:
                if target.exists() or target.is_symlink():
                    target.unlink()
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                fd, temp_name = tempfile.mkstemp(prefix=".card-art-rollback-", dir=str(target.parent))
                try:
                    with os.fdopen(fd, "wb") as fh:
                        fh.write(old)
                        fh.flush()
                        os.fsync(fh.fileno())
                    os.replace(temp_name, target)
                finally:
                    if os.path.exists(temp_name):
                        os.unlink(temp_name)
        except Exception as exc:  # pragma: no cover - defensive rollback path
            errors.append(f"{target}: {exc}")
    return errors


def install(
    folder: Path,
    *,
    apply: bool = False,
    force: bool = False,
    beta_dest: Path = BETA_DEST,
    map_dest: Path = MAP_DEST,
    fail_after: int | None = None,
) -> int:
    if checker.check(folder) != 0:
        print("CARD ART INSTALL: FAIL - source folder did not pass the check; nothing written")
        return 1

    ids = checker.girl_ids()
    destinations = [(beta_dest, "BETA"), (map_dest, "map")]
    plans: list[tuple[Path, str, list[tuple[str, str, Path, Path]]]] = []
    all_conflicts: list[str] = []
    for dest, label in destinations:
        actions, conflicts = _plan_one(dest, folder, ids, force)
        plans.append((dest, label, actions))
        all_conflicts.extend(conflicts)

    if all_conflicts:
        for line in all_conflicts:
            print(line)
        print(f"CARD ART INSTALL: FAIL - {len(all_conflicts)} conflict(s); nothing written")
        return 1

    if not apply:
        print("DRY RUN - no files written")
        counts = {"copy": 0, "overwrite": 0, "same": 0}
        for dest, label, actions in plans:
            for action, name, src, target in actions:
                counts[action] += 1
                if action == "copy":
                    print(f"WOULD COPY {src} -> {target}")
                elif action == "overwrite":
                    print(f"WOULD OVERWRITE {src} -> {target}")
                else:
                    print(f"SAME {target}")
        total = sum(counts.values())
        print(
            "CARD ART INSTALL: DRY RUN OK - "
            f"{counts['copy']} to copy, {counts['overwrite']} to overwrite, {counts['same']} same, "
            f"{total} files in 2 folders (BETA and map); run again with --apply to install"
        )
        return 0

    source_bytes = {f"{girl}.jpg": (folder / f"{girl}.jpg").read_bytes() for girl in ids}
    stage_dirs: list[Path] = []
    staged: list[tuple[Path, Path, str]] = []
    snapshots: dict[Path, bytes | None] = {}
    committed: list[tuple[Path, bytes | None]] = []
    try:
        for dest, label, actions in plans:
            dest.parent.mkdir(parents=True, exist_ok=True)
            stage_dir = Path(tempfile.mkdtemp(prefix=STAGE_PREFIX, dir=str(dest.parent)))
            stage_dirs.append(stage_dir)
            for action, name, src, target in actions:
                if action == "same":
                    print(f"SAME {target}")
                    continue
                stage = _stage_file(dest, stage_dir, name, source_bytes[name])
                staged.append((stage, target, action))

        for stage, target, action in staged:
            if target in snapshots:
                continue
            snapshots[target] = target.read_bytes() if target.is_file() else None

        steps = 0
        for stage, target, action in staged:
            if fail_after is not None and steps >= fail_after:
                raise RuntimeError(f"simulated failure after {steps} files")
            target.parent.mkdir(parents=True, exist_ok=True)
            if action == "copy":
                print(f"COPY {stage} -> {target}")
            else:
                print(f"OVERWRITE {stage} -> {target}")
            os.replace(stage, target)
            committed.append((target, snapshots[target]))
            steps += 1

        checks_ok = True
        for dest, label, actions in plans:
            print(f"POST-CHECK {label}: {_show(dest)}")
            if checker.check(dest) != 0:
                checks_ok = False
        if not checks_ok:
            raise RuntimeError("post-install check failed")

        copied = sum(1 for _, _, action in staged if action == "copy")
        overwritten = sum(1 for _, _, action in staged if action == "overwrite")
        same = sum(1 for _, _, actions in plans for action, _, _, _ in actions if action == "same")
        print(
            "CARD ART INSTALL: OK - "
            f"{len(ids)}/43 files landed in both folders (BETA and map): "
            f"{copied} copied, {overwritten} overwritten, {same} already same; post-check OK"
        )
        return 0
    except Exception as exc:  # rollback keeps all-or-none
        errors = _rollback(committed)
        if errors:
            print("CARD ART INSTALL: FAIL - rollback had errors: " + "; ".join(errors))
        else:
            print(f"CARD ART INSTALL: FAIL - {exc}; nothing written (rolled back all changes)")
        return 1
    finally:
        for stage_dir in stage_dirs:
            try:
                for leftover in stage_dir.iterdir():
                    leftover.unlink()
                stage_dir.rmdir()
            except OSError:
                pass


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path, help="folder of 43 art files to check and install")
    parser.add_argument("--apply", action="store_true", help="copy the 43 files into BETA and map folders")
    parser.add_argument("--force", action="store_true", help="allow overwriting a different destination file")
    parser.add_argument("--beta-dest", type=Path, default=BETA_DEST, help=argparse.SUPPRESS)
    parser.add_argument("--map-dest", type=Path, default=MAP_DEST, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    return install(args.folder, apply=args.apply, force=args.force,
                   beta_dest=args.beta_dest, map_dest=args.map_dest)


if __name__ == "__main__":
    raise SystemExit(main())
