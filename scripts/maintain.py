#!/usr/bin/env python3
"""Keep the repo's outward-facing truth in sync and catch documentation drift.

This is the routine-upkeep command the agent should run on its own after a change:

    python3 scripts/maintain.py --check   # CI / before finishing; never writes
    python3 scripts/maintain.py --write   # run tests, then sync the mirrored count

``--check`` runs the full stdlib suite and validates the progress feed, its rendered report,
the test-count mirror in README.md, the game source/assets digest, the feature/nature content
digest, and first-party local Markdown links. ``--write`` runs the same suite and updates the
mirrored count; ``--ack-source`` records source/content only after the feed prose changes.
``--tests N`` skips the run when CI already captured the count. It intentionally does not write
feature prose: those claims must come from the change, not from a formatter.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import progress_report  # noqa: E402

TEST_COUNT_RE = re.compile(r"Ran (\d+) tests? in")
CHECK_COUNT_RE = re.compile(r"\b(\d+)\s+Python tests\b")
README_COUNT_RE = re.compile(r"(#\s*)(\d+)(\s+tests,\s*stdlib only)")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
REF_LINK_RE = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.MULTILINE)
LOCAL_LINK_PREFIXES = ("#", "http://", "https://", "mailto:", "tel:")


class MaintainError(Exception):
    """The checked files cannot be kept in sync safely."""


def _paths(root: Path) -> dict[str, Path]:
    return {
        "feed": root / "projects" / "hidden-gems" / "progress.json",
        "readme": root / "README.md",
        "project_readme": root / "projects" / "hidden-gems" / "README.md",
        "boot": root / "projects" / "hidden-gems" / "src" / "server" / "Boot.luau",
        "db": root / "journal" / "ledger.db",
    }


def _load(root: Path) -> progress_report.Progress:
    paths = _paths(root)
    return progress_report.load(
        paths["feed"],
        db_path=paths["db"],
        readme_path=paths["project_readme"],
        boot_path=paths["boot"],
    )


def source_hash(root: Path) -> str:
    """A deterministic digest of game source and user-visible asset inventory."""
    project = root / "projects" / "hidden-gems"
    digest = hashlib.sha256()
    source = project / "src"
    if source.is_dir():
        files = sorted(
            path
            for path in source.rglob("*")
            if path.is_file() and path.suffix.lower() in {".luau", ".lua", ".json"}
        )
        for path in files:
            try:
                data = path.read_bytes()
            except OSError as exc:
                raise MaintainError(f"cannot read source {path}: {exc}") from exc
            digest.update(path.relative_to(project).as_posix().encode("utf-8"))
            digest.update(b"\0")
            # Normalize line endings so a Windows checkout does not require a new ack.
            digest.update(data.replace(b"\r\n", b"\n"))
            digest.update(b"\0")
    assets = project / "assets"
    if assets.is_dir():
        # Asset contents can be large; path + size catches additions/renames and most edits
        # without hashing tens of megabytes on every check. Source text is hashed above.
        # Blender autosaves are local working copies, not authored assets: they are gitignored,
        # so hashing them made a fresh clone of the repo fail its own gate. Skip them.
        for path in sorted(
            item
            for item in assets.rglob("*")
            if item.is_file() and not item.name.endswith(".blend1")
        ):
            try:
                stat = path.stat()
            except OSError as exc:
                raise MaintainError(f"cannot stat asset {path}: {exc}") from exc
            digest.update(path.relative_to(project).as_posix().encode("utf-8"))
            digest.update(b"\0")
            digest.update(str(stat.st_size).encode("ascii"))
            digest.update(b"\0")
    if not source.is_dir() and not assets.is_dir():
        digest.update(b"<missing source>")
    return digest.hexdigest()


def content_hash(raw: dict[str, object]) -> str:
    """Digest the human-written feature/nature prose that an ack must change."""

    def entries(key: str) -> list[dict[str, str]]:
        value = raw.get(key)
        if not isinstance(value, list):
            return []
        return [
            {
                "title": str(item.get("title") or ""),
                "detail": str(item.get("detail") or ""),
            }
            for item in value
            if isinstance(item, dict)
        ]

    body = json.dumps(
        {"features": entries("features"), "nature": entries("nature")},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(body.encode("utf-8")).hexdigest()


def feed_content_hash(root: Path) -> str | None:
    try:
        raw = json.loads(_paths(root)["feed"].read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(raw, dict):
        return None
    value = str(raw.get("content_hash") or "").strip()
    return value or None


def feed_source_hash(root: Path) -> str | None:
    try:
        raw = json.loads(_paths(root)["feed"].read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(raw, dict):
        return None
    value = str(raw.get("source_hash") or "").strip()
    return value or None


def ack_source(root: Path) -> str:
    """Record the current source digest after the feature/nature prose was updated."""
    path = _paths(root)["feed"]
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise MaintainError(f"cannot read {path} for --ack-source: {exc}") from exc
    if not isinstance(raw, dict):
        raise MaintainError(f"{path} is not a JSON object")
    current_content = content_hash(raw)
    if str(raw.get("content_hash") or "") == current_content:
        raise MaintainError(
            "refusing --ack-source: feature/nature prose is unchanged; update the feed "
            "prose first, or the source gate would be a rubber stamp"
        )
    digest = source_hash(root)
    raw["source_hash"] = digest
    raw["content_hash"] = current_content
    temporary = path.with_suffix(path.suffix + ".tmp")
    try:
        temporary.write_text(
            json.dumps(raw, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        temporary.replace(path)
    except OSError as exc:
        raise MaintainError(f"cannot write {path} for --ack-source: {exc}") from exc
    return digest


def listener_health(root: Path) -> str | None:
    """Return a reason the local listener is unhealthy, or None when it is running fresh."""
    path = root / "state" / "discord" / "heartbeat.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return "Discord listener has no readable heartbeat"
    if not isinstance(data, dict) or data.get("state") != "running":
        return "Discord listener is not running"
    try:
        pid = int(data.get("pid") or 0)
        stamp = str(data.get("ts") or "")
        age = time.time() - datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=timezone.utc
        ).timestamp()
    except (TypeError, ValueError):
        return "Discord listener heartbeat is malformed"
    if pid <= 0:
        return "Discord listener heartbeat has no process id"
    try:
        os.kill(pid, 0)
    except OSError:
        return f"Discord listener process {pid} is gone"
    if age > 120:
        return f"Discord listener heartbeat is stale ({age:.0f}s old)"
    return None


OPTIONAL_LIBRARIES = {"PIL": "Pillow"}


def missing_optional_libraries() -> list[str]:
    """Name the optional libraries this machine lacks, so a skipped test is not read as a failed one."""
    missing: list[str] = []
    for module, name in OPTIONAL_LIBRARIES.items():
        try:
            __import__(module)
        except ImportError:
            missing.append(name)
    return missing


def parse_test_count(output: str) -> int:
    matches = [int(value) for value in TEST_COUNT_RE.findall(output)]
    if not matches:
        raise MaintainError("test output did not contain a 'Ran N tests' line")
    return matches[-1]


def run_tests(root: Path = ROOT) -> int:
    """Run the full suite and return its count; a failure is never rounded up to a pass."""
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "scripts/test"],
        cwd=root,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "no output").strip().splitlines()
        tail = "\n".join(detail[-12:])
        raise MaintainError(f"test suite failed:\n{tail}")
    return parse_test_count(result.stderr + "\n" + result.stdout)


def owned_check_index(checks: list[object]) -> int | None:
    """The one feed check line whose count this tool owns - the first one `check_root` reads."""
    for index, line in enumerate(checks):
        if isinstance(line, str) and CHECK_COUNT_RE.search(line):
            return index
    return None


def update_counts(root: Path, count: int) -> list[str]:
    """Update the two mirrored count strings, and not one other line.

    Each mirror has exactly one line this tool owns: the README's `# <n> tests, stdlib only`
    header, and the first `<n> Python tests` entry in the feed's checks - the same line
    `check_root` reads as the mirror. Every other mention is history: a feature line that says what
    the suite held on an older day stays exactly as it was written, so a count update cannot restyle
    the record. If rewriting the feed would move any line but its own, the tool refuses.
    """
    paths = _paths(root)
    try:
        feed_text = paths["feed"].read_text(encoding="utf-8")
        readme_text = paths["readme"].read_text(encoding="utf-8")
    except OSError as exc:
        raise MaintainError(f"cannot read the count mirrors: {exc}") from exc

    readme_new, readme_hits = README_COUNT_RE.subn(
        rf"\g<1>{count}\g<3>", readme_text, count=1
    )
    if readme_hits == 0:
        raise MaintainError(
            f"{paths['readme']} has no '# <number> tests, stdlib only' line to mirror"
        )

    try:
        raw = json.loads(feed_text)
    except json.JSONDecodeError as exc:
        raise MaintainError(f"cannot read {paths['feed']}: {exc}") from exc
    checks = raw.get("checks") if isinstance(raw, dict) else None
    if not isinstance(checks, list):
        raise MaintainError(f"{paths['feed']} has no checks list")
    owned = owned_check_index(checks)
    if owned is None:
        raise MaintainError(
            f"{paths['feed']} has no '<number> Python tests' check line to mirror"
        )
    new_check = CHECK_COUNT_RE.sub(f"{count} Python tests", checks[owned], count=1)
    # Replace the owned entry's own text, so no other byte of the feed can move. Reserialising the
    # whole file would restyle every line; this touches one entry and nothing else.
    old_entry = json.dumps(checks[owned], ensure_ascii=False)
    new_entry = json.dumps(new_check, ensure_ascii=False)
    if feed_text.count(old_entry) != 1:
        raise MaintainError(
            f"refusing to rewrite {paths['feed']}: its mirrored check line does not appear as "
            "exactly one entry, so the count cannot be changed in place"
        )
    feed_new = feed_text.replace(old_entry, new_entry, 1)

    # Prove it: every other check line and every other key reads back as it was.
    try:
        after = json.loads(feed_new)
    except json.JSONDecodeError as exc:  # pragma: no cover - replace() above cannot corrupt JSON
        raise MaintainError(f"refusing to rewrite {paths['feed']}: {exc}") from exc
    expected = list(checks)
    expected[owned] = new_check
    if after != {**raw, "checks": expected}:
        raise MaintainError(
            f"refusing to rewrite {paths['feed']}: a line other than the mirrored count would change"
        )

    changed: list[str] = []

    def atomic_write(path: Path, text: str) -> None:
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(text, encoding="utf-8")
        temporary.replace(path)

    # README first, feed last: the listener watches the feed, so it must never see a
    # half-updated mirror. Roll the README back if the feed write fails.
    readme_written = False
    try:
        if readme_new != readme_text:
            atomic_write(paths["readme"], readme_new)
            readme_written = True
            changed.append(str(paths["readme"].relative_to(root)))
        if feed_new != feed_text:
            atomic_write(paths["feed"], feed_new)
            changed.append(str(paths["feed"].relative_to(root)))
    except OSError as exc:
        if readme_written:
            try:
                atomic_write(paths["readme"], readme_text)
            except OSError:
                pass
        raise MaintainError(f"cannot write the count mirrors: {exc}") from exc
    return changed


def _first_doc(root: Path) -> list[Path]:
    paths = [
        root / "README.md",
        root / "AGENTS.md",
        root / "CLAUDE.md",
        root / "projects" / "hidden-gems" / "README.md",
    ]
    paths += sorted((root / "docs").glob("*.md"))
    paths += sorted((root / "playbooks").glob("*.md"))
    return [path for path in paths if path.is_file()]


def check_local_links(root: Path) -> list[str]:
    """Return broken relative Markdown links in first-party docs only."""
    errors: list[str] = []
    for path in _first_doc(root):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"cannot read {path.relative_to(root)}: {exc}")
            continue
        targets = LINK_RE.findall(text) + REF_LINK_RE.findall(text)
        for target in targets:
            target = target.strip().strip("<>")
            if not target or target.startswith(LOCAL_LINK_PREFIXES):
                continue
            target = target.split("#", 1)[0]
            if not target or target.startswith("/"):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(
                    f"{path.relative_to(root)} -> missing local link {target!r}"
                )
    return errors


def check_root(root: Path = ROOT, *, expected_tests: int | None = None) -> list[str]:
    """Return every consistency problem; an empty list means the outward truth is aligned.

    ``expected_tests`` is the count observed from a real test run. When supplied, a stale
    mirror is a failure even if README and the feed agree with each other.
    """
    errors: list[str] = []
    paths = _paths(root)
    recorded_source = feed_source_hash(root)
    recorded_content = feed_content_hash(root)
    try:
        current_source = source_hash(root)
        raw_feed = json.loads(paths["feed"].read_text(encoding="utf-8"))
        current_content = content_hash(raw_feed if isinstance(raw_feed, dict) else {})
    except (MaintainError, OSError, json.JSONDecodeError) as exc:
        current_source = ""
        current_content = ""
        errors.append(str(exc))
    if not recorded_source:
        errors.append(
            f"{paths['feed']} has no source_hash; update the feature/nature prose, then "
            "run python3 scripts/maintain.py --ack-source"
        )
    elif recorded_source != current_source:
        errors.append(
            "source changed without an acknowledged progress update; update the "
            "feature/nature prose, then run python3 scripts/maintain.py --ack-source"
        )
    if not recorded_content:
        errors.append(
            f"{paths['feed']} has no content_hash; update the feature/nature prose, then "
            "run python3 scripts/maintain.py --ack-source"
        )
    elif recorded_content != current_content:
        errors.append(
            "feature/nature prose changed without an acknowledged source update; run "
            "python3 scripts/maintain.py --ack-source"
        )

    try:
        progress = _load(root)
    except progress_report.ProgressError as exc:
        return errors + [f"progress feed: {exc}"]

    feed_counts = [
        int(value)
        for value in CHECK_COUNT_RE.findall("\n".join(progress.checks))
    ]
    if not feed_counts:
        errors.append(f"{paths['feed']} has no '<number> Python tests' check line")
    else:
        feed_count = feed_counts[0]
        try:
            readme_text = paths["readme"].read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"cannot read {paths['readme']}: {exc}")
        else:
            match = README_COUNT_RE.search(readme_text)
            if match is None:
                errors.append(
                    f"{paths['readme']} has no '# <number> tests, stdlib only' line"
                )
            elif int(match.group(2)) != feed_count:
                errors.append(
                    f"test count drift: {paths['readme']} says {match.group(2)}, "
                    f"{paths['feed']} says {feed_count}"
                )
        if expected_tests is not None and feed_count != expected_tests:
            errors.append(
                f"test count stale: mirrors say {feed_count}, the suite ran "
                f"{expected_tests}; run python3 scripts/maintain.py --write"
            )

    try:
        report = progress_report.render(progress)
    except progress_report.ProgressError as exc:
        errors.append(f"progress report: {exc}")
    else:
        if progress.project not in report or "Build **" not in report:
            errors.append("progress report is missing its project/build header")

    errors.extend(check_local_links(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="maintain",
        description="Check or sync the repo's progress feed, docs and mirrored test count",
    )
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--check",
        action="store_true",
        help="run tests, verify feed/report/counts/local links (default)",
    )
    modes.add_argument(
        "--write",
        action="store_true",
        help="run tests, sync the mirrored test count, then check",
    )
    parser.add_argument(
        "--tests",
        type=int,
        help="use this verified count instead of running the suite",
    )
    parser.add_argument(
        "--ack-source",
        action="store_true",
        help="record the current game-source digest after updating the feed prose",
    )
    parser.add_argument(
        "--listener",
        action="store_true",
        help="also fail when the local Discord listener heartbeat is stopped or stale",
    )
    args = parser.parse_args(argv)
    if args.tests is not None and args.tests <= 0:
        parser.error("--tests must be positive")

    missing = missing_optional_libraries()
    if missing:
        print(
            f"maintain: optional library missing: {', '.join(missing)} "
            "- any test that needs it stops at import, so read those as a missing library, not as broken code. "
            "Install it with: pip install --user " + " ".join(name.lower() for name in missing),
            file=sys.stderr,
        )

    try:
        count = args.tests if args.tests is not None else run_tests()
        if args.ack_source:
            digest = ack_source(ROOT)
            print(f"acknowledged source {digest[:12]}")
        if args.write:
            changed = update_counts(ROOT, count)
            print(f"mirrored {count} tests" + (f" in {', '.join(changed)}" if changed else ""))
        errors = check_root(ROOT, expected_tests=count)
        if args.listener:
            problem = listener_health(ROOT)
            if problem:
                errors.append(problem)
    except (MaintainError, progress_report.ProgressError) as exc:
        print(f"maintain: {exc}", file=sys.stderr)
        return 1

    if errors:
        for error in errors:
            print(f"maintain: {error}", file=sys.stderr)
        return 1
    print(f"maintain: {count} tests; progress feed, docs and links are consistent")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
