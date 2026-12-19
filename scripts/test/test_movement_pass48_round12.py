"""Movement audit pass 48 round 12: Landing.client CharacterAdded requires an Instance character (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round12Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "shared/Landing.luau")
        fn = s[s.index("function Landing.client"):s.index("return Landing")]
        guard = 'if typeof(char) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("player.CharacterAdded:Connect(function(char)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('local h = char:WaitForChild("Humanoid")'))
        def added(char):
            if char != "Instance":
                return "safe"
            return "watching"
        self.assertEqual("safe", added("bad"))
        self.assertEqual("watching", added("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
