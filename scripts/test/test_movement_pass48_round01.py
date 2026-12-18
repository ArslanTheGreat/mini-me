"""Movement audit pass 48 round 01: StancePoseRunner.applyPose requires table entry fields before indexing (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round01Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        fn = s[s.index("local function applyPose"):s.index("local function readStance")]
        guard = 'if type(entry) ~= "table" or type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" or type(entry.wrote) ~= "table" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(row) ~= "table" then return end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local joints = entry.joints"))
        def apply(entry, row):
            if not isinstance(row, dict):
                return "safe"
            if not isinstance(entry, dict) or not isinstance(entry.get("joints"), dict) or not isinstance(entry.get("baseC0"), dict) or not isinstance(entry.get("wrote"), dict):
                return "safe"
            return "posed"
        self.assertEqual("safe", apply(5, {"torsoPitch": 10}))
        self.assertEqual("safe", apply({"joints": {}}, {"torsoPitch": 10}))
        self.assertEqual("posed", apply({"joints": {}, "baseC0": {}, "wrote": {}}, {"torsoPitch": 10}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
