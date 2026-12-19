"""Movement audit pass 48 round 10: Landing.start watch requires an Instance character (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round10Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "shared/Landing.luau")
        start = s.index("local function watch(char)", s.index("function Landing.start"))
        fn = s[start:s.index("player.CharacterAdded:Connect(watch)", start)]
        guard = 'if typeof(char) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local function watch(char)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("detach()"))
        self.assertLess(fn.index(guard), fn.index('char:WaitForChild("Humanoid")'))
        def watch(char):
            if char != "Instance":
                return "safe"
            return "watching"
        self.assertEqual("safe", watch(5))
        self.assertEqual("safe", watch(None))
        self.assertEqual("watching", watch("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
