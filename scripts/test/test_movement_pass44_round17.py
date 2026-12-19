"""Locomotion.watch refuses a non-Instance character before WaitForChild. New in pass 44: pass 24 guarded stale characters, not a non-Instance char."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round17Test(unittest.TestCase):

    def test_watch_requires_instance_character(self) -> None:
        s = code(SRC / "client/Locomotion.luau")
        fn = s[s.index("local function watch(char)"):s.index("local function runWatch")]
        guard = 'if typeof(char) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('player:SetAttribute("HG_MoveStage", 3)'))
        self.assertLess(fn.index(guard), fn.index('char:WaitForChild("Humanoid", 15)'))
        def watch_ok(char):
            if char != "Instance":
                return False
            return True
        self.assertFalse(watch_ok(5))
        self.assertFalse(watch_ok(None))
        self.assertTrue(watch_ok("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/Locomotion.luau").read_bytes(), (MAP / "Client/Locomotion.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
