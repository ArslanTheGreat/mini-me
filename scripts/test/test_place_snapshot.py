"""Guard: a snapshot diff tells a normal edit from a wipe.

`scripts/place_snapshot.py take` stores a part list, and `diff` compares two of them. This test
runs the tool the way a save gate runs it: real files, real exit code, no mocks.

- an identical place is SAFE and exits 0;
- a part moved is reported and is still SAFE;
- one part lost of forty is WATCH, and twenty of forty is WIPE with exit 1;
- a parts export with a nameless part is refused with exit 2.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "scripts" / "place_snapshot.py"


def parts(count: int, prefix: str = "Part") -> list[dict]:
    return [{"path": "Workspace.HG_Test.%s%02d" % (prefix, index), "name": "%s%02d" % (prefix, index),
             "pos": [float(index), 0.0, 0.0], "size": [1.0, 1.0, 1.0]}
            for index in range(count)]


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)


class PlaceSnapshot(unittest.TestCase):
    def setUp(self) -> None:
        self.hold = tempfile.TemporaryDirectory()
        self.dir = Path(self.hold.name)
        self.addCleanup(self.hold.cleanup)

    def export(self, name: str, rows: list[dict]) -> str:
        path = self.dir / (name + "-parts.json")
        path.write_text(json.dumps(rows), encoding="utf-8")
        return str(path)

    def take(self, name: str, rows: list[dict]) -> None:
        done = run("take", name, "--parts", self.export(name, rows), "--dir", str(self.dir))
        self.assertEqual(0, done.returncode, done.stderr)

    def diff(self, before: str = "before", after: str = "after") -> subprocess.CompletedProcess:
        return run("diff", before, after, "--dir", str(self.dir))

    def test_take_stores_the_part_list(self) -> None:
        self.take("before", parts(3))
        stored = json.loads((self.dir / "before.json").read_text(encoding="utf-8"))
        self.assertEqual(3, stored["count"])
        self.assertEqual(3, len(stored["parts"]))
        self.assertIn("taken", stored)

    def test_an_identical_place_is_safe(self) -> None:
        self.take("before", parts(40))
        self.take("after", parts(40))
        done = self.diff()
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("removed: 0", done.stdout)
        self.assertIn("verdict: SAFE", done.stdout)

    def test_a_moved_part_is_reported_and_still_safe(self) -> None:
        self.take("before", parts(40))
        moved = parts(40)
        moved[3]["pos"] = [3.0, 2.15, 776.0]
        self.take("after", moved)
        done = self.diff()
        self.assertIn("moved: 1", done.stdout)
        self.assertIn("Part03", done.stdout)
        self.assertIn("verdict: SAFE", done.stdout)

    def test_one_lost_part_is_a_watch(self) -> None:
        self.take("before", parts(40))
        self.take("after", parts(40)[1:])
        done = self.diff()
        self.assertEqual(0, done.returncode, "a small removal must not stop a save")
        self.assertIn("removed: 1", done.stdout)
        self.assertIn("verdict: WATCH", done.stdout)

    def test_a_lost_half_is_a_wipe(self) -> None:
        self.take("before", parts(40))
        self.take("after", parts(40)[20:])
        done = self.diff()
        self.assertEqual(1, done.returncode, "a wipe must stop a save with a non-zero exit")
        self.assertIn("removed: 20", done.stdout)
        self.assertIn("verdict: WIPE", done.stdout)
        self.assertIn("wipe line of 10", done.stdout)

    def test_a_small_place_needs_ten_parts_to_be_a_wipe(self) -> None:
        self.take("before", parts(4))
        self.take("after", parts(4)[1:])
        self.assertIn("verdict: WATCH", self.diff().stdout,
                      "3 lost of 4 is under the floor of 10, so it is a watch")

    def test_a_nameless_part_is_refused(self) -> None:
        path = self.dir / "bad-parts.json"
        path.write_text(json.dumps([{"pos": [0, 0, 0]}]), encoding="utf-8")
        done = run("take", "bad", "--parts", str(path), "--dir", str(self.dir))
        self.assertEqual(2, done.returncode)
        self.assertIn("has no name or path", done.stderr)
        self.assertFalse((self.dir / "bad.json").exists(), "nothing is stored from a bad export")

    def test_two_parts_with_one_name_are_refused(self) -> None:
        self.take("before", parts(38))
        twice = parts(38) + [parts(38)[0]]
        self.take("after", twice)
        done = self.diff()
        self.assertEqual(2, done.returncode)
        self.assertIn("share the name", done.stderr)

    def test_a_missing_snapshot_says_so(self) -> None:
        self.take("before", parts(2))
        done = self.diff(after="nowhere")
        self.assertEqual(2, done.returncode)
        self.assertIn("no snapshot called nowhere", done.stderr)


if __name__ == "__main__":
    unittest.main()
