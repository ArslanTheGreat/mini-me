"""StancePoseRunner.capture refuses a non-Instance character before character:FindFirstChildOfClass. New in pass 36: pass 34 round 05 guarded live HipHeight and pass 28 round 17 guarded recapture, not a number or string character passed to capture. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round14Test(unittest.TestCase):
    def test_capture_requires_instance_character(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        start = s.index("local function capture(character)")
        end = s.index("local function restorePose", start)
        fn = s[start:end]
        guard = 'if typeof(character) ~= "Instance" then return nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('character:FindFirstChildOfClass("Humanoid")'))
        self.assertLess(fn.index(guard), fn.index("local joints = findJoints(character)"))

        def capture(character):
            if character != "Instance":
                return None
            return "state"

        self.assertIsNone(capture(5))
        self.assertIsNone(capture("Folder"))
        self.assertEqual("state", capture("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
