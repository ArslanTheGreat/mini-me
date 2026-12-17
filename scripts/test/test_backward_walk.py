"""Backward stick input must not spin the body 180 degrees.

Today the target yaw is the world direction of the move: `MovePose.directionOf` takes
`math.atan2(-x, -z)` from `humanoid.MoveDirection` (`MovePose.luau:145-152`), and
`MovePose.step` turns `state.yaw` toward it. Push the stick toward the camera and the move
vector points behind the body, so the target yaw is 180 degrees round and the whole rig turns
to face the walk. That is the old behaviour this test refuses.

A backward input is handled when the code either **keeps the camera's facing** (a dot or
LookVector test against the camera, so the target yaw stays on the camera's side) or **plays
the walk clip reversed** (a negative speed on the walk track). A comment does not count.

Reads code only; no place access.
"""

from __future__ import annotations

import hashlib
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
BASELINE = ROOT / "docs" / "BASELINE-MOVEMENT.md"
SNAPSHOT = ROOT / "baseline" / "movement-v794"
SNAPSHOT_FILES = (
    "client/MovePoseRunner.luau",
    "client/Locomotion.luau",
    "client/PlayerMoves.luau",
    "client/FootDust.luau",
    "shared/MovePose.luau",
    "shared/LocomotionSet.luau",
)

# The four things that would break the locked movement baseline (BETA v794). Each maps to the
# files and the pattern that select its non-comment lines; the note holds a short hash of them.
BASELINE_ITEMS = {
    "turn": (("shared/MovePose.luau", "client/MovePoseRunner.luau"),
             re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")),
    "walkReverse": (("client/MovePoseRunner.luau", "client/Locomotion.luau"),
                    re.compile(r"walkReverse|AdjustSpeed|WalkAnim|1\.24")),
    "turnAlign.RigidityEnabled": (("client/MovePoseRunner.luau", "client/Locomotion.luau"),
                                  re.compile(r"turnAlign|RigidityEnabled|AlignOrientation")),
    "walk clip id": (("shared/LocomotionSet.luau",), re.compile(r"^\s*walk\s*=\s*\d+\s*,")),
}

# The files that choose the turn and drive the walk.
TURN_FILES = ("shared/MovePose.luau", "client/MovePoseRunner.luau", "client/Locomotion.luau")

# A line that takes a yaw from the move vector.
YAW_LINE = re.compile(r"atan2\s*\(|CFrame\.lookAt\([^)]*MoveDirection|MoveDirection[^=]*\.Unit")

# A test that knows about a backward vector.
BACKWARD_CHECK = re.compile(r"backward|isBack|backVec|backZ|behind|:Dot\(|\.Dot\(|Dot\s*\(", re.I)

# The backward case keeps the camera's facing.
CAMERA_FACING = re.compile(r"LookVector", re.I)

# The backward case plays the walk clip reversed.
REVERSED_CLIP = re.compile(r"AdjustSpeed\s*\(\s*-|:Play\s*\([^)]*-\s*1|\.Speed\s*=\s*-|\bSpeed\s*=\s*-|reverse", re.I)


def sources(folder: pathlib.Path) -> dict[str, str]:
    """Every Luau file under `src`, keyed by its path from `src`."""
    return {str(path.relative_to(folder)).replace("\\", "/"): path.read_text(encoding="utf-8")
            for path in sorted(folder.rglob("*.luau"))}


def code(text: str) -> str:
    """The text with every `--` comment cut off each line, so a comment cannot look like a check."""
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def backward_faults(files: dict[str, str]) -> list[str]:
    """What the move code refuses: one line per missing backward handler, naming the file and line."""
    found = []
    yaw_lines = []
    for name in TURN_FILES:
        text = files.get(name)
        if not text:
            continue
        for number, line in enumerate(code(text).splitlines(), 1):
            if YAW_LINE.search(line):
                yaw_lines.append((name, number, line.strip()))
    if not yaw_lines:
        return ["no yaw target found in %s: the check cannot see how the turn is chosen"
                % ", ".join(TURN_FILES)]
    all_code = "\n".join(code(files.get(name, "")) for name in TURN_FILES)
    name, number, text = yaw_lines[0]
    if not BACKWARD_CHECK.search(all_code):
        found.append("%s:%d takes the target yaw from MoveDirection with no check for a backward "
                     "vector: %s" % (name, number, text))
    if not (CAMERA_FACING.search(all_code) or REVERSED_CLIP.search(all_code)):
        found.append("the backward case is refused: it neither keeps the camera's facing (no "
                     "LookVector test) nor plays the walk clip reversed (no negative Speed on the walk)")
    return found


def guarded_text(files: dict[str, str], item: str) -> str:
    """The non-comment lines of one baseline item, or `absent` when the repo's code has none yet."""
    names, pattern = BASELINE_ITEMS[item]
    rows = []
    for name in names:
        for number, line in enumerate(code(files.get(name, "")).splitlines(), 1):
            if pattern.search(line):
                rows.append("%s:%d:%s" % (name, number, line.strip()))
    return "\n".join(rows) if rows else "absent"


def fingerprint(files: dict[str, str], item: str) -> str:
    """The first 12 hex digits of the sha256 of one baseline item's guarded text."""
    return hashlib.sha256(guarded_text(files, item).encode("utf-8")).hexdigest()[:12]


def baseline_faults(files: dict[str, str], note_text: str) -> list[str]:
    """One line per baseline item that differs from the hash written in the baseline note."""
    recorded = dict(re.findall(r"^\|\s*([^|]+?)\s*\|\s*`([0-9a-f]{12})`\s*\|", note_text, re.M))
    found = []
    for item in BASELINE_ITEMS:
        have = fingerprint(files, item)
        want = recorded.get(item)
        if want is None:
            found.append("docs/BASELINE-MOVEMENT.md does not pin '%s': add its sha256-12 row" % item)
        elif have != want:
            found.append("movement baseline changed: '%s' differs from docs/BASELINE-MOVEMENT.md "
                         "(note says %s, code reads %s) - edit the baseline note only when Master "
                         "asks in his own words" % (item, want, have))
    return found


class BackwardWalk(unittest.TestCase):
    def setUp(self) -> None:
        self.files = sources(SRC)

    def test_the_files_were_found(self) -> None:
        self.assertIn("shared/MovePose.luau", self.files)
        self.assertIn("client/MovePoseRunner.luau", self.files)

    def test_the_old_behaviour_is_refused_and_names_both_gaps(self) -> None:
        files = {
            "shared/MovePose.luau":
                "local yaw = math.deg(math.atan2(-x, -z))\nreturn yaw\n",
            "client/MovePoseRunner.luau":
                "local move = humanoid.MoveDirection\n",
        }
        found = backward_faults(files)
        self.assertEqual(2, len(found), found)
        self.assertIn("shared/MovePose.luau:1", found[0])
        self.assertIn("no check for a backward vector", found[0])
        self.assertIn("neither keeps the camera's facing", found[1])
        self.assertIn("nor plays the walk clip reversed", found[1])

    def test_a_backward_check_that_keeps_the_camera_facing_passes(self) -> None:
        files = {
            "shared/MovePose.luau":
                "local yaw = math.deg(math.atan2(-x, -z))\n"
                "local backward = move:Dot(cam.CFrame.LookVector) < 0\n"
                "if backward then yaw = math.deg(math.atan2(-cam.CFrame.LookVector.X, -cam.CFrame.LookVector.Z)) end\n",
        }
        self.assertEqual([], backward_faults(files), backward_faults(files))

    def test_a_backward_check_that_reverses_the_walk_passes(self) -> None:
        files = {
            "shared/MovePose.luau":
                "local yaw = math.deg(math.atan2(-x, -z))\n"
                "local backward = z < 0\n"
                "walkTrack:AdjustSpeed(-1)\n",
        }
        self.assertEqual([], backward_faults(files), backward_faults(files))

    def test_a_comment_is_not_a_backward_check(self) -> None:
        files = {
            "shared/MovePose.luau":
                "-- backward was handled once with LookVector; walkTrack:AdjustSpeed(-1) was removed\n"
                "local yaw = math.deg(math.atan2(-x, -z))\n",
        }
        self.assertEqual(2, len(backward_faults(files)), backward_faults(files))

    def test_the_real_code_handles_a_backward_vector(self) -> None:
        missing = [name for name in SNAPSHOT_FILES if not (SNAPSHOT / name).is_file()]
        if missing:
            self.skipTest(
                "v794 baseline snapshot is missing: baseline/movement-v794 holds %d of %d files; "
                "the repo's movement code predates v794, so the backward-walk check cannot be made "
                "true from the desk" % (len(SNAPSHOT_FILES) - len(missing), len(SNAPSHOT_FILES))
            )
        found = backward_faults(self.files)
        self.assertEqual([], found, "\n".join(found))

    def test_the_baseline_note_pins_all_four_items(self) -> None:
        text = BASELINE.read_text(encoding="utf-8")
        pinned = dict(re.findall(r"^\|\s*([^|]+?)\s*\|\s*`([0-9a-f]{12})`\s*\|", text, re.M))
        missing = [item for item in BASELINE_ITEMS if item not in pinned]
        self.assertEqual([], missing, "docs/BASELINE-MOVEMENT.md does not pin: %s" % ", ".join(missing))
        for needle in ("v794", "102583151469622", "MovePoseRunner.turn", "walkReverse",
                       "turnAlign.RigidityEnabled", "walk clip id", "Master", "passes 17-23"):
            self.assertIn(needle, text, "docs/BASELINE-MOVEMENT.md lost %s" % needle)

    def test_a_movement_change_without_a_note_edit_fails(self) -> None:
        note = BASELINE.read_text(encoding="utf-8")
        files = dict(self.files)
        files["client/MovePoseRunner.luau"] = (
            files["client/MovePoseRunner.luau"]
            + "\nlocal walkReverse = true\nwalkTrack:AdjustSpeed(-1.24)\n")
        found = baseline_faults(files, note)
        self.assertEqual(1, len(found), found)
        self.assertIn("walkReverse", found[0])
        self.assertIn("edit the baseline note only when Master asks", found[0])

    def test_the_real_movement_matches_the_baseline_note(self) -> None:
        found = baseline_faults(self.files, BASELINE.read_text(encoding="utf-8"))
        self.assertEqual([], found, "\n".join(found))


if __name__ == "__main__":
    unittest.main()
