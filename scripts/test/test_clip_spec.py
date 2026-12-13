"""The numbers in the game code against `plans/CLIP-SPEC-v2.md`.

The owner's complaint: the movement does not match his clips. The walk and sprint gait is a 20-row
table in the spec, but the legs are played by a Roblox animation asset (`LocomotionSet`), so there
are no per-frame leg numbers in this repo to compare. The closest numbers that **do** exist are the
ones `Shared/MovePose` feeds to the waist and shoulders (the eight directions) and the five keys in
`Shared/PickaxeClip` (the swing). This test reads both from the code and from the spec, and fails
when a number differs, naming the joint, both values and the table row.

What it cannot check, and says so rather than faking: the walk and sprint leg/keyframe tables, the
lean's three-joint chain (the code holds one waist angle, not `LowerTorso + UpperTorso + Head`), and
anything that only renders in Studio. Those stay unproven, as the spec itself says.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
MOVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MovePose.luau"
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"

DIRECTION_CELLS = ("direction", "yaw", "bank", "waist twist", "shoulder z", "stride kept")
SWING_CELLS = ("row", "shoulder pitch", "shoulder roll", "elbow", "wrist", "torso twist")
ANGLE_ROW = re.compile(
    r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
    r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
    re.MULTILINE,
)
KEY_ROW = re.compile(
    r"\{\s*frame = (\d+), RightShoulder = (-?\d+), RightShoulderRoll = (-?\d+), "
    r"RightElbow = (-?\d+), Waist = (-?\d+) \}"
)

# The table columns that must equal the code, by the name each one carries in the code.
DIRECTION_COLUMNS = (("yaw", "yaw"), ("bank", "bank"), ("waist", "waist twist"),
                     ("armOpen", "shoulder z"), ("stride", "stride kept"))
SWING_COLUMNS = (("RightShoulder", "shoulder pitch"), ("RightShoulderRoll", "shoulder roll"),
                 ("RightElbow", "elbow"), ("Waist", "torso twist"))


def number(cell: str) -> float:
    """A table cell as a number: `+30`, `−8`, `+8°`, `**4**` and `1.00` all read."""
    return float(cell.replace("−", "-").replace("°", "").replace("+", "").replace("*", "").strip())


def cells_of(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def table(text: str, wanted: tuple[str, ...]) -> tuple[list[str], list[list[str]]]:
    """The header and rows of the first table that has every `wanted` column, by name.

    A renamed or removed column is an error here, not a table with no rows: a check that reads nothing
    must never pass.
    """
    header: list[str] = []
    rows: list[list[str]] = []
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            if header:
                break
            continue
        cells = cells_of(line)
        if not header:
            names = [cell.lower().replace("*", "").strip() for cell in cells]
            if set(wanted) <= set(names):
                header = cells
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        rows.append(cells)
    if not header:
        raise AssertionError("no table with the columns %s" % ", ".join(wanted))
    if not rows:
        raise AssertionError("the table %s has no rows" % ", ".join(wanted))
    return header, rows


def code_directions(text: str) -> dict[str, dict[str, float]]:
    out = {}
    for name, yaw, _lean, bank, waist, arm_open, stride in ANGLE_ROW.findall(text):
        out[name] = {"yaw": float(yaw), "bank": float(bank), "waist": float(waist),
                     "armOpen": float(arm_open), "stride": float(stride)}
    return out


def code_keys(text: str) -> dict[int, dict[str, float]]:
    out = {}
    for frame, shoulder, roll, elbow, waist in KEY_ROW.findall(text):
        out[int(frame)] = {"RightShoulder": float(shoulder), "RightShoulderRoll": float(roll),
                           "RightElbow": float(elbow), "Waist": float(waist)}
    return out


def direction_faults(spec: str, directions: dict[str, dict[str, float]]) -> list[str]:
    """One line per direction column where the spec row and the code disagree."""
    found: list[str] = []
    header, rows = table(spec, DIRECTION_CELLS)
    index = {cell.lower().replace("*", "").strip(): place for place, cell in enumerate(header)}
    for row in rows:
        name = row[0]
        if name not in directions:
            found.append("MovePose.ANGLES has no row %r, the table does" % name)
            continue
        for joint, column in DIRECTION_COLUMNS:
            wanted, got = number(row[index[column]]), directions[name][joint]
            if abs(wanted - got) > 0.001:
                found.append("MovePose.ANGLES.%s.%s: table row %r says %g, the code says %g"
                             % (name, joint, name, wanted, got))
    return found


def swing_faults(spec: str, keys: dict[int, dict[str, float]]) -> list[str]:
    """One line per swing key column where the spec row and the code disagree. Key 20 is table row 0."""
    found: list[str] = []
    header, body = table(spec, SWING_CELLS)
    index = {cell.lower().replace("*", "").strip(): place for place, cell in enumerate(header)}
    rows = {int(number(row[0])): row for row in body}
    for frame, key in sorted(keys.items()):
        row_index = 0 if frame == 20 else frame
        row = rows.get(row_index)
        if row is None:
            found.append("the table has no row %d for PickaxeClip.KEYS frame %d" % (row_index, frame))
            continue
        for joint, column in SWING_COLUMNS:
            wanted, got = number(row[index[column]]), key[joint]
            if abs(wanted - got) > 0.001:
                found.append("PickaxeClip.KEYS[frame=%d].%s: table row %d says %g, the code says %g"
                             % (frame, joint, row_index, wanted, got))
    return found


class ClipSpec(unittest.TestCase):
    def setUp(self) -> None:
        self.spec = SPEC.read_text(encoding="utf-8")
        self.move = MOVE.read_text(encoding="utf-8")
        self.clip = CLIP.read_text(encoding="utf-8")

    def test_the_eight_directions_match_the_table(self) -> None:
        found = direction_faults(self.spec, code_directions(self.move))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_the_swing_keys_match_the_table(self) -> None:
        found = swing_faults(self.spec, code_keys(self.clip))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_the_swing_timing_is_the_table_timing(self) -> None:
        for line in ("PickaxeClip.FPS = 30", "PickaxeClip.LENGTH_FRAMES = 20",
                     "PickaxeClip.CONTACT_FRAME = 7", "PickaxeClip.CONTACT_TIME = 7 / 30"):
            self.assertIn(line, self.clip, "%s is not the spec's timing" % line)
        self.assertIn("20 frames at 30 fps, 0.667 s, contact on frame 7 (0.2333 s)", self.spec)

    def test_a_wrong_number_is_named_with_both_values_and_the_row(self) -> None:
        directions = code_directions(self.move)
        name = sorted(directions)[0]
        directions[name]["yaw"] = directions[name]["yaw"] + 7
        found = direction_faults(self.spec, directions)
        self.assertEqual(1, len(found), found)
        self.assertIn(name, found[0])
        self.assertIn("yaw", found[0])
        self.assertIn("table row '%s'" % name, found[0])
        self.assertIn("%g" % (directions[name]["yaw"] - 7), found[0])
        self.assertIn("%g" % directions[name]["yaw"], found[0])

    def test_a_wrong_swing_key_is_named_the_same_way(self) -> None:
        keys = code_keys(self.clip)
        keys[7]["Waist"] = keys[7]["Waist"] + 1
        found = swing_faults(self.spec, keys)
        self.assertEqual(1, len(found), found)
        self.assertIn("frame=7", found[0])
        self.assertIn("Waist", found[0])
        self.assertIn("%g" % (keys[7]["Waist"] - 1), found[0])
        self.assertIn("%g" % keys[7]["Waist"], found[0])
        self.assertIn("table row 7", found[0])


if __name__ == "__main__":
    unittest.main()
