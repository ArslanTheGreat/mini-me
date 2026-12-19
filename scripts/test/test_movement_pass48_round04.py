"""Movement audit pass 48 round 04: MoveStride.legAnchor requires CFrame C0 and C1 before multiplying (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round04Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        fn = s[s.index("local function legAnchor"):s.index("local function pivotApply")]
        guard = 'if typeof(joint.C0) ~= "CFrame" or typeof(joint.C1) ~= "CFrame" then return Vector3.zero end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if typeof(joint) ~= "Instance" or not joint:IsA("Motor6D") then return Vector3.zero end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local center ="))
        def anchor(joint, c0, c1):
            if joint != "Motor6D" or c0 != "CFrame" or c1 != "CFrame":
                return "zero"
            return "anchor"
        self.assertEqual("zero", anchor("Motor6D", "Part", "CFrame"))
        self.assertEqual("zero", anchor("Motor6D", "CFrame", None))
        self.assertEqual("anchor", anchor("Motor6D", "CFrame", "CFrame"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
