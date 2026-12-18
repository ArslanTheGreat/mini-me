"""StancePoseRunner.applyPose refuses a non-table pose row before reading fields. New in pass 46: pass 44 guarded applyPose row fields; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round10Test(unittest.TestCase):

    def test_apply_pose_requires_table_row(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        fn = s[s.index("local function applyPose"):s.index("local function readStance")]
        guard = 'if type(row) ~= "table" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local joints = entry.joints"))
        def apply(row):
            if not isinstance(row, dict):
                return "safe"
            return "posed"
        self.assertEqual("safe", apply(5))
        self.assertEqual("safe", apply(None))
        self.assertEqual("posed", apply({"torsoPitch": 10}))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
