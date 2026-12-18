"""StancePoseRunner.restorePose refuses a non-table entry before pairs over wrote. New in pass 46: pass 44 guarded capture character; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round11Test(unittest.TestCase):

    def test_restore_pose_requires_table_entry(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        fn = s[s.index("local function restorePose"):s.index("local function pivotRotate")]
        guard = 'if type(entry) ~= "table" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("for key in pairs(entry.wrote)"))
        def restore(entry):
            if not isinstance(entry, dict):
                return "safe"
            return "ok"
        self.assertEqual("safe", restore("bad"))
        self.assertEqual("safe", restore(None))
        self.assertEqual("ok", restore({}))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
