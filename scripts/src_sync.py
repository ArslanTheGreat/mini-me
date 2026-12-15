#!/usr/bin/env python3
"""Apply a unified diff to the game source in this repo, safely.

    python3 scripts/src_sync.py apply --patch FILE [--check]

Only files under `projects/hidden-gems-beta/src` may be changed. A path outside
that folder refuses the whole patch and names the path. `--check` prints what
would change and writes nothing. A real apply backs up every changed file beside
it with `.bak`, applies every hunk, and on any failure restores every backup and
removes the backups; on success it prints each file with lines added and removed
and deletes the backups.
"""
from __future__ import annotations

import argparse
import posixpath
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

SRC_REL = "projects/hidden-gems-beta/src"
REPO_ROOT = Path(__file__).resolve().parents[1]

HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@(?:.*)$")
GIT_PREFIXES = ("a/", "b/")


class SyncError(Exception):
    """A patch or filesystem fault that stops the whole apply."""


@dataclass
class Hunk:
    old_start: int
    old_count: int
    new_start: int
    new_count: int
    old_lines: list[str]
    new_lines: list[str]
    added: int = 0
    removed: int = 0


@dataclass
class FilePatch:
    old_path: str
    new_path: str
    hunks: list[Hunk] = field(default_factory=list)


def header_path(line: str) -> str:
    """The path from a `--- ` or `+++ ` line, without its timestamp."""
    return line[4:].split("\t", 1)[0].strip()


def parse_patch(text: str) -> list[FilePatch]:
    """Parse a unified diff into file patches. No filesystem access."""
    lines = text.splitlines()
    patches: list[FilePatch] = []
    i = 0
    while i < len(lines):
        if not lines[i].startswith("--- "):
            i += 1
            continue
        old_path = header_path(lines[i])
        if i + 1 >= len(lines) or not lines[i + 1].startswith("+++ "):
            raise SyncError("malformed patch: '--- ' line has no '+++ ' line")
        new_path = header_path(lines[i + 1])
        i += 2
        hunks: list[Hunk] = []
        while i < len(lines):
            line = lines[i]
            if line.startswith("--- "):
                break
            if not line.startswith("@@"):
                i += 1
                continue
            match = HUNK_RE.match(line)
            if not match:
                raise SyncError("malformed hunk header: %s" % line)
            old_start = int(match.group(1))
            old_count = int(match.group(2)) if match.group(2) is not None else 1
            new_start = int(match.group(3))
            new_count = int(match.group(4)) if match.group(4) is not None else 1
            i += 1
            old_lines: list[str] = []
            new_lines: list[str] = []
            added = removed = 0
            old_left, new_left = old_count, new_count
            while old_left > 0 or new_left > 0:
                if i >= len(lines):
                    raise SyncError(
                        "truncated hunk in %s: expected %d old and %d new lines"
                        % (new_path or old_path, old_left, new_left)
                    )
                body = lines[i]
                if body.startswith("\\"):
                    i += 1
                    continue
                if body == "":
                    # Some tools write an empty context line without its leading space.
                    tag, content = " ", ""
                else:
                    tag, content = body[0], body[1:]
                if tag == " ":
                    old_lines.append(content)
                    new_lines.append(content)
                    old_left -= 1
                    new_left -= 1
                elif tag == "-":
                    old_lines.append(content)
                    old_left -= 1
                    removed += 1
                elif tag == "+":
                    new_lines.append(content)
                    new_left -= 1
                    added += 1
                else:
                    raise SyncError(
                        "malformed hunk line in %s: %r" % (new_path or old_path, body)
                    )
                if old_left < 0 or new_left < 0:
                    raise SyncError("hunk line counts do not match header: %s" % line)
                i += 1
            while i < len(lines) and lines[i].startswith("\\"):
                i += 1
            hunks.append(Hunk(old_start, old_count, new_start, new_count,
                              old_lines, new_lines, added, removed))
        if not hunks:
            raise SyncError("patch for %s has no hunks" % (new_path or old_path))
        patches.append(FilePatch(old_path, new_path, hunks))
    return patches


def strip_patch_prefix(path: str) -> str:
    """Remove the `a/` or `b/` prefix a unified diff adds, and leading `./`."""
    if path.startswith(GIT_PREFIXES):
        path = path[2:]
    while path.startswith("./"):
        path = path[2:]
    return path


def validate_repo_path(raw: str) -> str | None:
    """Return the normalised repo-relative path, or None for /dev/null.

    A path outside `projects/hidden-gems-beta/src` raises SyncError naming the
    original path, before any file is touched.
    """
    if raw == "/dev/null":
        return None
    cleaned = raw.rstrip("\r")
    path = strip_patch_prefix(cleaned)
    rejected = SyncError(
        "refused path outside %s: %s" % (SRC_REL, raw)
    )
    if not path or path.startswith("/") or "\\" in path:
        raise rejected
    normalised = posixpath.normpath(path)
    parts = normalised.split("/")
    if normalised == ".." or normalised.startswith("../") or ".." in parts:
        raise rejected
    if not normalised.startswith(SRC_REL + "/"):
        raise rejected
    return normalised


def resolve_target(root: Path, relative: str, shown: str) -> Path:
    """The target under the root, with symlinks checked to stay under src."""
    src_root = (root / SRC_REL).resolve()
    target = root / relative
    resolved = target.resolve()
    if resolved == src_root or not resolved.is_relative_to(src_root):
        raise SyncError("refused path outside %s: %s" % (SRC_REL, shown))
    return target


def apply_hunks(original: str, hunks: list[Hunk], relative: str) -> tuple[str, int, int]:
    """Apply every hunk to one file's text, or raise SyncError on a mismatch."""
    newline = "\r\n" if "\r\n" in original else "\n"
    ends_with_newline = original.endswith(("\n", "\r\n"))
    lines = original.splitlines()
    offset = 0
    added = removed = 0
    for number, hunk in enumerate(hunks, 1):
        if hunk.old_count == 0:
            start = hunk.old_start + offset
        else:
            start = hunk.old_start - 1 + offset
        end = start + len(hunk.old_lines)
        if start < 0 or end > len(lines):
            raise SyncError(
                "hunk %d does not apply to %s: line %d is outside the file"
                % (number, relative, hunk.old_start)
            )
        if lines[start:end] != hunk.old_lines:
            raise SyncError(
                "hunk %d does not apply to %s: context does not match at line %d"
                % (number, relative, hunk.old_start)
            )
        lines[start:end] = hunk.new_lines
        offset += len(hunk.new_lines) - len(hunk.old_lines)
        added += hunk.added
        removed += hunk.removed
    result = newline.join(lines)
    if lines and (ends_with_newline or not original):
        result += newline
    return result, added, removed


def decode_source(data: bytes, relative: str) -> str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SyncError("%s is not UTF-8 text: %s" % (relative, exc)) from exc


def parse_operations(patches: list[FilePatch], root: Path) -> list[dict]:
    """Validate every path in the patch before any file is touched."""
    operations: list[dict] = []
    seen: set[str] = set()
    for patch in patches:
        old_rel = validate_repo_path(patch.old_path)
        new_rel = validate_repo_path(patch.new_path)
        if old_rel is None and new_rel is None:
            raise SyncError("patch names /dev/null on both sides")
        if old_rel is not None and new_rel is not None and old_rel != new_rel:
            raise SyncError("rename patches are not supported: %s -> %s" % (old_rel, new_rel))
        relative = new_rel if new_rel is not None else old_rel
        assert relative is not None
        if relative in seen:
            raise SyncError("patch changes the same file twice: %s" % relative)
        seen.add(relative)
        shown = patch.new_path if new_rel is not None else patch.old_path
        target = resolve_target(root, relative, shown)
        if old_rel is None:
            kind = "create"
        elif new_rel is None:
            kind = "delete"
        else:
            kind = "modify"
        operations.append({
            "relative": relative,
            "target": target,
            "kind": kind,
            "hunks": patch.hunks,
        })
    return operations


def read_operation(operation: dict) -> tuple[bytes, str]:
    target: Path = operation["target"]
    relative = operation["relative"]
    kind = operation["kind"]
    if kind == "create":
        if target.exists():
            raise SyncError("file already exists: %s" % relative)
        if not target.parent.is_dir():
            raise SyncError("folder does not exist for %s" % relative)
        return b"", ""
    if not target.is_file():
        raise SyncError("file not found: %s" % relative)
    data = target.read_bytes()
    return data, decode_source(data, relative)


def check_patch(root: Path, operations: list[dict]) -> int:
    """Print what would change; touch nothing, not even a .bak file."""
    results: list[tuple[str, int, int]] = []
    try:
        for operation in operations:
            relative = operation["relative"]
            _original_bytes, original_text = read_operation(operation)
            new_text, added, removed = apply_hunks(
                original_text, operation["hunks"], relative
            )
            if operation["kind"] == "delete" and new_text != "":
                raise SyncError("delete hunk does not remove all of %s" % relative)
            results.append((relative, added, removed))
    except (SyncError, OSError) as exc:
        print("src_sync: %s" % exc, file=sys.stderr)
        return 1
    for relative, added, removed in results:
        print("would change %s: +%d -%d" % (relative, added, removed))
    print("check: %d file(s) would change" % len(results))
    return 0


def rollback(backups: list[tuple[Path, Path]], created: list[Path]) -> list[str]:
    """Restore every backup and remove every newly created file."""
    errors: list[str] = []
    for target, backup in reversed(backups):
        try:
            if backup.exists():
                target.write_bytes(backup.read_bytes())
        except OSError as exc:
            errors.append("could not restore %s: %s" % (target, exc))
    for target in reversed(created):
        try:
            if target.exists():
                target.unlink()
        except OSError as exc:
            errors.append("could not remove %s: %s" % (target, exc))
    for _target, backup in backups:
        try:
            if backup.exists():
                backup.unlink()
        except OSError as exc:
            errors.append("could not remove backup %s: %s" % (backup, exc))
    return errors


def apply_patch(root: Path, patch_text: str, check: bool = False) -> int:
    """Apply a unified diff under root; return 0 on success, 1 on any failure."""
    try:
        patches = parse_patch(patch_text)
    except SyncError as exc:
        print("src_sync: %s" % exc, file=sys.stderr)
        return 1
    if not patches:
        if check:
            print("check: 0 file(s) would change")
        else:
            print("src_sync: no file changes in patch")
        return 0
    try:
        operations = parse_operations(patches, root)
    except SyncError as exc:
        print("src_sync: %s" % exc, file=sys.stderr)
        return 1
    if check:
        return check_patch(root, operations)

    backups: list[tuple[Path, Path]] = []
    created: list[Path] = []
    results: list[tuple[str, int, int]] = []
    try:
        for operation in operations:
            relative = operation["relative"]
            target: Path = operation["target"]
            kind = operation["kind"]
            original_bytes, original_text = read_operation(operation)
            new_text, added, removed = apply_hunks(
                original_text, operation["hunks"], relative
            )
            if kind == "delete" and new_text != "":
                raise SyncError("delete hunk does not remove all of %s" % relative)

            if kind == "create":
                created.append(target)
            else:
                backup = target.with_name(target.name + ".bak")
                backup.write_bytes(original_bytes)
                backups.append((target, backup))

            if kind == "delete":
                target.unlink()
            else:
                target.write_bytes(new_text.encode("utf-8"))
            results.append((relative, added, removed))
    except (SyncError, OSError, UnicodeError) as exc:
        errors = rollback(backups, created)
        print("src_sync: %s" % exc, file=sys.stderr)
        print(
            "src_sync: apply failed; restored %d file(s) from backup"
            % len(backups),
            file=sys.stderr,
        )
        for error in errors:
            print("src_sync: %s" % error, file=sys.stderr)
        return 1

    total_added = sum(added for _rel, added, _removed in results)
    total_removed = sum(removed for _rel, _added, removed in results)
    for relative, added, removed in results:
        print("%s: +%d -%d" % (relative, added, removed))
    print(
        "applied %d file(s): +%d -%d"
        % (len(results), total_added, total_removed)
    )
    for _target, backup in backups:
        if backup.exists():
            backup.unlink()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="src_sync.py",
        description="Apply a unified diff under projects/hidden-gems-beta/src only.",
    )
    sub = parser.add_subparsers(dest="verb", required=True)
    apply_parser = sub.add_parser("apply", help="apply a unified diff under src")
    apply_parser.add_argument("--patch", required=True, help="path to a unified diff file")
    apply_parser.add_argument(
        "--check", action="store_true", help="print what would change and write nothing"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    cwd = Path.cwd()
    root = cwd if (cwd / SRC_REL).is_dir() else REPO_ROOT
    try:
        patch_text = Path(args.patch).read_text(encoding="utf-8")
    except OSError as exc:
        print("src_sync: cannot read patch: %s" % exc, file=sys.stderr)
        return 1
    if args.verb == "apply":
        return apply_patch(root, patch_text, check=args.check)
    print("src_sync: unknown verb %s" % args.verb, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
