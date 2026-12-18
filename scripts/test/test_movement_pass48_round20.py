"""Movement audit pass 48 round 20: GaleWind.play requires an Instance player.Character (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round20Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/GaleWind.luau")
        fn = s[s.index("function Gale.play"):s.index("local function finish()")]
        guard = 'if character and typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local character = player.Character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('local root = character and character:FindFirstChild("HumanoidRootPart")'))
        self.assertLess(fn.index(guard), fn.index('character:FindFirstChildOfClass("Humanoid")'))
        def galeable(character):
            if character and character != "Instance":
                character = None
            return character is not None
        self.assertFalse(galeable(5))
        self.assertFalse(galeable(None))
        self.assertTrue(galeable("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/GaleWind.luau").read_bytes(), (MAP / "Client/GaleWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
