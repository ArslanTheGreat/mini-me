"""Guard: the place diff says what a save changed, and says what it could not read.

`scripts/place_diff.py` compares two place files. This test runs it the way a save gate
would: real files on disk, the real exit code, no mocks.

- two matching places print `nothing changed` and exit 0;
- a part added, removed, moved and resized is each counted and shown, with the move in studs;
- a changed script and a changed attribute are named;
- a file that is not a place is refused with exit 1 and a message that names it;
- a file it can read only in part exits 3 and prints an `UNREAD` line, never `nothing changed`.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "scripts" / "place_diff.py"


def place(items: str) -> str:
    return ('<roblox version="4">\n%s\n</roblox>\n' % items)


def part(name: str, x: float, y: float, z: float, size: str = "1, 1, 1") -> str:
    sx, sy, sz = [value.strip() for value in size.split(",")]
    return (
        '  <Item class="Part"><Properties><string name="Name">%s</string>'
        '<CoordinateFrame name="CFrame"><X>%s</X><Y>%s</Y><Z>%s</Z></CoordinateFrame>'
        '<Vector3 name="size"><X>%s</X><Y>%s</Y><Z>%s</Z></Vector3></Properties></Item>'
        % (name, x, y, z, sx, sy, sz))


def script(name: str, source: str, attributes: str = "") -> str:
    return (
        '  <Item class="ModuleScript"><Properties><string name="Name">%s</string>'
        '<ProtectedString name="Source"><![CDATA[%s]]></ProtectedString>'
        '<BinaryString name="AttributesSerialize">%s</BinaryString></Properties></Item>'
        % (name, source, attributes)
    )


class PlaceDiff(unittest.TestCase):
    def setUp(self) -> None:
        self.hold = tempfile.TemporaryDirectory()
        self.dir = Path(self.hold.name)
        self.addCleanup(self.hold.cleanup)

    def write(self, name: str, body: str) -> str:
        path = self.dir / (name + ".rbxlx")
        path.write_text(body, encoding="utf-8")
        return str(path)

    def diff(self, before: str, after: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(TOOL), before, after],
                              capture_output=True, text=True)

    def test_two_matching_places_change_nothing(self) -> None:
        body = place(part("Bench", 1, 2, 3) + script("OreNodes", "return 1"))
        done = self.diff(self.write("a", body), self.write("b", body))
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("nothing changed", done.stdout)
        self.assertIn("1 parts", done.stdout)

    def test_a_new_part_and_a_lost_part_are_named(self) -> None:
        before = self.write("a", place(part("Bench", 1, 2, 3) + part("Sign", 4, 5, 6)))
        after = self.write("b", place(part("Bench", 1, 2, 3) + part("Lamp", 7, 8, 9)))
        done = self.diff(before, after)
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("parts added: 1", done.stdout)
        self.assertIn("Lamp", done.stdout)
        self.assertIn("parts removed: 1", done.stdout)
        self.assertIn("Sign", done.stdout)

    def test_a_moved_part_reports_its_distance_in_studs(self) -> None:
        before = self.write("a", place(part("Bench", 0, 0, 0)))
        after = self.write("b", place(part("Bench", 3, 4, 0)))
        done = self.diff(before, after)
        self.assertIn("parts moved: 1", done.stdout)
        self.assertIn("Bench 5.00 studs", done.stdout)
        self.assertIn("parts resized: 0", done.stdout)

    def test_a_resized_part_reports_both_sizes(self) -> None:
        before = self.write("a", place(part("Bench", 0, 0, 0, "1, 1, 1")))
        after = self.write("b", place(part("Bench", 0, 0, 0, "2, 1, 1")))
        done = self.diff(before, after)
        self.assertIn("parts resized: 1", done.stdout)
        self.assertIn("1.00 x 1.00 x 1.00 -> 2.00 x 1.00 x 1.00", done.stdout)

    def test_a_changed_script_and_attribute_are_named(self) -> None:
        before = self.write("a", place(script("OreNodes", "return 1", "AAAA")))
        after = self.write("b", place(script("OreNodes", "return 2", "BBBB")))
        done = self.diff(before, after)
        self.assertIn("scripts changed: 1", done.stdout)
        self.assertIn("attributes changed: 1", done.stdout)
        self.assertIn("OreNodes", done.stdout)

    def test_a_file_that_is_not_a_place_is_refused(self) -> None:
        bad = self.dir / "notes.txt"
        bad.write_text("this is not a place", encoding="utf-8")
        done = self.diff(str(bad), str(bad))
        self.assertEqual(1, done.returncode)
        self.assertIn("not a place file this tool knows", done.stderr)
        self.assertIn("notes.txt", done.stderr)

    def test_a_part_read_refuses_to_call_the_diff_clean(self) -> None:
        before = self.write("a", place(part("Bench", 0, 0, 0)))
        unnamed = (
            '  <Item class="Part"><Properties>'
            '<CoordinateFrame name="CFrame"><X>0</X><Y>0</Y><Z>0</Z></CoordinateFrame>'
            '<Vector3 name="size"><X>1</X><Y>1</Y><Z>1</Z></Vector3></Properties></Item>')
        after = self.write("b", place(unnamed))
        done = self.diff(before, after)
        self.assertEqual(3, done.returncode, "an unreadable part must not pass as a clean diff")
        self.assertIn("UNREAD after:", done.stdout)
        self.assertIn("has no Name property", done.stdout)
        self.assertIn("INCOMPLETE", done.stdout)
        self.assertNotIn("nothing changed", done.stdout)


if __name__ == "__main__":
    unittest.main()
