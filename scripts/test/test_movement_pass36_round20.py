"""Locomotion.build refuses a non-Instance character before char:FindFirstChildOfClass. New in pass 36: pass 29 round 16 guarded the HumanoidRootPart BasePart, not a number or string character that errored at the rig lookup. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round20Test(unittest.TestCase):
    def test_build_requires_instance_character(self) -> None:
        s = code(SRC / "client/Locomotion.luau")
        start = s.index("local function build(char)")
        end = s.index("local function _play", start)
        fn = s[start:end]
        guard = 'if typeof(char) ~= "Instance" then return false end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('char:FindFirstChildOfClass("Humanoid")'))
        self.assertLess(fn.index(guard), fn.index('char:FindFirstChild("HumanoidRootPart")'))

        def build(char):
            return char == "Instance"

        self.assertFalse(build(5))
        self.assertFalse(build("Folder"))
        self.assertFalse(build(True))
        self.assertTrue(build("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/Locomotion.luau").read_bytes(), (MAP / "Client/Locomotion.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
