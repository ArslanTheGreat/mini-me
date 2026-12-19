"""MoveStride.stanceAllows accepts a nil or non-Instance character instead of calling character:GetAttribute. New in pass 39: pass 29 trimmed the stance string, pass 36 guarded capture and publish, not stanceAllows. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round14Test(unittest.TestCase):

    def test_stance_allows_guards_non_instance_character(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        fn = s[s.index("local function stanceAllows"):s.index("local function writeLeg")]
        guard = 'if typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertIn('if type(raw) ~= "string" and character then', fn)
        self.assertIn('(character and character:GetAttribute("HG_Climb") == true)', fn)
        self.assertIn('(character and character:GetAttribute("HG_Vault") == true)', fn)
        self.assertLess(fn.index(guard), fn.index('player:GetAttribute("HG_Stance")'))
        def climb(c):
            inst = c == "Instance"
            return False or (inst and False)
        self.assertFalse(climb(5))
        self.assertFalse(climb(None))
        self.assertFalse(climb("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
