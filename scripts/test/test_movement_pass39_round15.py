"""MoveFeel.r6Shoulders refuses a non-Instance character before character:FindFirstChild. New in pass 39: pass 27 constrained the Torso search, pass 36 guarded clipPitch and publishArms, not r6Shoulders input. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round15Test(unittest.TestCase):

    def test_r6_shoulders_refuses_non_instance_character(self) -> None:
        s = code(SRC / "client/MoveFeel.luau")
        fn = s[s.index("local function r6Shoulders(character)"):s.index("local function publishArms")]
        guard = 'if typeof(character) ~= "Instance" then return nil, nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('character:FindFirstChild("Torso")'))
        self.assertLess(fn.index(guard), fn.index("local left, right = nil, nil"))
        def r6(c):
            if c != "Instance":
                return None, None
            return "left", "right"
        self.assertEqual((None, None), r6(5))
        self.assertEqual((None, None), r6(None))
        self.assertEqual(("left", "right"), r6("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveFeel.luau").read_bytes(), (MAP / "Client/MoveFeel.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
