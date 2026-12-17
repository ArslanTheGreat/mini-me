"""The locked v794 baseline at BETA v794 (complete restore; movement snapshot): verify it, show it, restore it.

    python3 scripts/baseline.py verify
    python3 scripts/baseline.py show
    python3 scripts/baseline.py restore --to baseline/movement-v794

`verify` never touches a file. `restore` copies a snapshot over the working tree only when the
snapshot folder holds all six files; a missing or short snapshot exits 1 and changes nothing.
"""

from __future__ import annotations

import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
NOTE = ROOT / "docs" / "BASELINE-MOVEMENT.md"

# The six files a v794 movement snapshot must hold, keyed by their path from `src`.
EXPECTED = {
    "client/MovePoseRunner.luau": "runner: the tick, the clips, the turn, the lean write and foot dust hooks",
    "client/Locomotion.luau": "starts the runner, picks the clip from the humanoid state, publishes HG_MoveJump",
    "client/PlayerMoves.luau": "walk 18, sprint 26, Shift and phone-stick sprint input",
    "client/FootDust.luau": "one pooled dust emitter; step puffs and the landing cloud capped at 8 studs",
    "shared/MovePose.luau": "the numbers and the pose: LEAN, EASE, BEAT, ANGLES, directionOf, apply",
    "shared/LocomotionSet.luau": "the clip ids (walk 136400383016824, jump 507765000, fall 507767968), rates, order",
}

# The four guarded items: the files and the pattern that select the non-comment lines hashed.
GUARDED = {
    "turn": (("shared/MovePose.luau", "client/MovePoseRunner.luau"),
             re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")),
    "walkReverse": (("client/MovePoseRunner.luau", "client/Locomotion.luau"),
                    re.compile(r"walkReverse|AdjustSpeed|WalkAnim|1\.24")),
    "turnAlign.RigidityEnabled": (("client/MovePoseRunner.luau", "client/Locomotion.luau"),
                                  re.compile(r"turnAlign|RigidityEnabled|AlignOrientation")),
    "walk clip id": (("shared/LocomotionSet.luau",), re.compile(r"^\s*walk\s*=\s*\d+\s*,")),
}

PINNED_ROW = re.compile(r"^\|\s*([^|]+?)\s*\|\s*`([0-9a-f]{12})`\s*\|", re.M)


def sources(src: Path = SRC) -> dict[str, str]:
    """Every Luau file under `src`, keyed by its path from `src`."""
    return {str(path.relative_to(src)).replace("\\", "/"): path.read_text(encoding="utf-8")
            for path in sorted(src.rglob("*.luau"))}


def code(text: str) -> str:
    """The text with every `--` comment cut off each line, so a comment cannot look like code."""
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def guarded_text(files: dict[str, str], item: str) -> str:
    """The non-comment lines of one guarded item, or `absent` when the tree has none yet."""
    names, pattern = GUARDED[item]
    rows = []
    for name in names:
        for number, line in enumerate(code(files.get(name, "")).splitlines(), 1):
            if pattern.search(line):
                rows.append("%s:%d:%s" % (name, number, line.strip()))
    return "\n".join(rows) if rows else "absent"


def fingerprint(files: dict[str, str], item: str) -> str:
    """The first 12 hex digits of the sha256 of one guarded item's text."""
    return hashlib.sha256(guarded_text(files, item).encode("utf-8")).hexdigest()[:12]


def pinned(note_text: str) -> dict[str, str]:
    """The item -> hash rows read from the baseline note."""
    return dict(PINNED_ROW.findall(note_text))


def faults(files: dict[str, str], note_text: str) -> list[str]:
    """One line per guarded item that differs from the note; names the file or files that hold it."""
    recorded = pinned(note_text)
    found = []
    for item, (names, _pattern) in GUARDED.items():
        have = fingerprint(files, item)
        want = recorded.get(item)
        where = ", ".join(names)
        if want is None:
            found.append("docs/BASELINE-MOVEMENT.md does not pin '%s' (%s): add its sha256-12 row"
                         % (item, where))
        elif have != want:
            found.append("baseline differs: '%s' in %s - note says %s, tree reads %s"
                         % (item, where, want, have))
    return found


def show_text(note_text: str) -> str:
    """What `show` prints: the version, the two build-chat commits and the pinned table."""
    version = re.search(r"BETA (v\d+)", note_text)
    commits = re.findall(r"`([0-9a-f]{7})`", note_text)
    rows = [line for line in note_text.splitlines() if PINNED_ROW.match(line)]
    out = ["movement baseline: %s" % (version.group(1) if version else "unknown"),
           "build-chat commits: %s" % (", ".join(commits) if commits else "none named")]
    out.append("pinned:")
    for row in rows:
        m = PINNED_ROW.match(row)
        if m:
            out.append("  %-28s %s" % (m.group(1), m.group(2)))
    return "\n".join(out)


def restore(snapshot: Path, src: Path = SRC) -> tuple[list[str], list[str]]:
    """Copy the six snapshot files over `src`. Returns (replaced paths, refusals)."""
    if not snapshot.is_dir():
        return [], ["snapshot folder missing: %s - nothing was changed" % snapshot]
    missing = [name for name in EXPECTED if not (snapshot / name).is_file()]
    if missing:
        return [], ["snapshot is short: %d of %d files in %s, missing %s - nothing was changed"
                    % (len(EXPECTED) - len(missing), len(EXPECTED), snapshot, ", ".join(missing))]
    replaced = []
    for name in EXPECTED:
        target = src / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(snapshot / name, target)
        replaced.append(str(target))
    return replaced, []


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if args else 2
    verb = args[0]
    if verb == "verify":
        found = faults(sources(SRC), NOTE.read_text(encoding="utf-8"))
        if found:
            print("\n".join(found))
            return 1
        print("BASELINE OK - the four guarded items match docs/BASELINE-MOVEMENT.md")
        return 0
    if verb == "show":
        print(show_text(NOTE.read_text(encoding="utf-8")))
        return 0
    if verb == "restore":
        if len(args) < 3 or args[1] != "--to":
            print("usage: python3 scripts/baseline.py restore --to baseline/movement-v794")
            return 2
        replaced, refused = restore(Path(args[2]), SRC)
        if refused:
            print("\n".join(refused))
            return 1
        for path in replaced:
            print("replaced %s" % path)
        return 0
    print("unknown verb: %s (use verify, show or restore)" % verb)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
