"""Guard: a snapshot diff tells a normal edit from a wipe.

`scripts/place_snapshot.py take` stores a part list, and `diff` compares two of them. This test
runs the tool the way a save gate runs it: real files, real exit code, no mocks.

- an identical place is SAFE and exits 0;
- a part moved is reported and is still SAFE;
- one part lost of forty is WATCH, and twenty of forty is WIPE with exit 1;
- a parts export with a nameless part is refused with exit 2;
- a `take` with no `--parts` reads `<dir>/parts.json`, and is refused when that export is not there.

`gate` is the save lock's half: `SAVE ACK` only with the lock in your name, a before snapshot
taken after its `SINCE`, and a diff that is not a wipe. A save with no before snapshot, or no
after one, is refused by name - it cannot be called passed.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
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

    def test_two_parts_in_one_place_are_two_parts(self) -> None:
        """A part that sits in the same place twice is counted twice: one more copy is one addition."""
        self.take("before", parts(38))
        self.take("after", parts(38) + [parts(38)[0]])
        done = self.diff()
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("added: 1", done.stdout)
        self.assertIn("removed: 0", done.stdout)

    def test_a_copy_that_goes_is_one_removal(self) -> None:
        self.take("before", parts(38) + [parts(38)[0]])
        self.take("after", parts(38))
        done = self.diff()
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("removed: 1", done.stdout)

    def test_a_removal_does_not_shift_the_parts_after_it(self) -> None:
        """The bug this fixes: identity is the name and the position, not the place in the list."""
        self.take("before", parts(38))
        self.take("after", parts(38)[1:])
        done = self.diff()
        self.assertIn("removed: 1", done.stdout)
        self.assertIn("added: 0", done.stdout)
        self.assertIn("moved: 0", done.stdout)

    def test_a_take_with_no_parts_flag_reads_the_default_export(self) -> None:
        (self.dir / "parts.json").write_text(json.dumps(parts(3)), encoding="utf-8")
        done = run("take", "before", "--dir", str(self.dir))
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("from %s" % (self.dir / "parts.json"), done.stdout)
        stored = json.loads((self.dir / "before.json").read_text(encoding="utf-8"))
        self.assertEqual(3, stored["count"])

    def test_a_take_with_no_export_is_refused_and_stores_nothing(self) -> None:
        self.take("before", parts(3))
        (self.dir / "before.json").unlink()
        done = run("take", "before", "--dir", str(self.dir))
        self.assertEqual(2, done.returncode, "a take with no part list must not pass quietly")
        self.assertIn("REFUSED", done.stderr)
        self.assertIn("parts.json", done.stderr)
        self.assertIn("nothing was stored", done.stderr)
        self.assertFalse((self.dir / "before.json").exists())

    def test_a_missing_snapshot_says_so(self) -> None:
        self.take("before", parts(2))
        done = self.diff(after="nowhere")
        self.assertEqual(2, done.returncode)
        self.assertIn("no snapshot called nowhere", done.stderr)

    # The save lock's half.

    def lock(self, holder: str = "PARTNER", since: int = -5, expires: int = 15) -> Path:
        now = datetime.now()
        path = self.dir / "SAVE-LOCK.md"
        path.write_text(
            "HOLDER: %s\nSINCE: %s local\nEXPIRES: %s local\nNOTE: test\n" % (
                holder,
                (now + timedelta(minutes=since)).strftime("%Y-%m-%d %H:%M"),
                (now + timedelta(minutes=expires)).strftime("%Y-%m-%d %H:%M")),
            encoding="utf-8")
        return path

    def store(self, name: str, rows: list[dict], taken: str | None = None) -> None:
        payload = {"taken": taken or datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
                   "count": len(rows), "parts": rows}
        (self.dir / (name + ".json")).write_text(json.dumps(payload), encoding="utf-8")

    def gate(self, before: str = "before", after: str = "after",
             holder: str = "PARTNER") -> subprocess.CompletedProcess:
        return run("gate", before, after, "--holder", holder,
                   "--lock", str(self.dir / "SAVE-LOCK.md"), "--dir", str(self.dir))

    def test_the_gate_acknowledges_a_clean_save(self) -> None:
        self.lock()
        self.take("before", parts(40))
        self.store("after", parts(40))
        done = self.gate()
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("SAVE ACK", done.stdout)
        self.assertIn("nothing removed", done.stdout)

    def test_the_gate_refuses_a_wipe(self) -> None:
        self.lock()
        self.take("before", parts(40))
        self.store("after", parts(40)[20:])
        done = self.gate()
        self.assertEqual(1, done.returncode)
        self.assertIn("SAVE REFUSED", done.stdout)
        self.assertIn("The save does not stand", done.stdout)

    def test_the_gate_watches_a_small_removal(self) -> None:
        self.lock()
        self.take("before", parts(40))
        self.store("after", parts(40)[1:])
        done = self.gate()
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("SAVE ACK", done.stdout)
        self.assertIn("under the wipe line", done.stdout)

    def test_the_gate_refuses_a_save_with_no_before_snapshot(self) -> None:
        # the v369 hole: an after snapshot alone was taken and the save was called passed
        self.lock()
        self.store("after", parts(40))
        done = self.gate()
        self.assertEqual(2, done.returncode, "a save with no before half must not be acknowledged")
        self.assertIn("SAVE REFUSED", done.stdout)
        self.assertIn("no before snapshot", done.stdout)
        self.assertNotIn("SAVE ACK", done.stdout)

    def test_the_gate_refuses_a_save_with_no_after_snapshot(self) -> None:
        self.lock()
        self.take("before", parts(40))
        done = self.gate()
        self.assertEqual(2, done.returncode)
        self.assertIn("SAVE REFUSED", done.stdout)
        self.assertIn("no after snapshot", done.stdout)

    def test_the_gate_refuses_a_lock_in_another_name(self) -> None:
        self.lock(holder="BOOFY")
        self.take("before", parts(40))
        self.store("after", parts(40))
        done = self.gate()
        self.assertEqual(2, done.returncode)
        self.assertIn("held by BOOFY, not PARTNER", done.stdout)

    def test_the_gate_refuses_an_expired_lock(self) -> None:
        self.lock(expires=-1)
        self.take("before", parts(40))
        self.store("after", parts(40))
        done = self.gate()
        self.assertEqual(2, done.returncode)
        self.assertIn("the lock expired", done.stdout)

    def test_the_gate_refuses_a_snapshot_from_before_the_lock(self) -> None:
        self.lock()
        self.store("before", parts(40), taken="2026-01-01T00:00:00")
        self.store("after", parts(40))
        done = self.gate()
        self.assertEqual(2, done.returncode)
        self.assertIn("before the lock's SINCE", done.stdout)

    def test_the_gate_refuses_snapshots_with_no_time(self) -> None:
        self.lock()
        (self.dir / "before.json").write_text(json.dumps(parts(40)), encoding="utf-8")
        self.store("after", parts(40))
        done = self.gate()
        self.assertEqual(2, done.returncode)
        self.assertIn("has no 'taken' time", done.stdout)


if __name__ == "__main__":
    unittest.main()
