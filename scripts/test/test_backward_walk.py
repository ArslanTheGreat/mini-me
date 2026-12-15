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

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"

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
        found = backward_faults(self.files)
        self.assertEqual([], found, "\n".join(found))


if __name__ == "__main__":
    unittest.main()
