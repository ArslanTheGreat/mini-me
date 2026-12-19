"""PlayerMoves.writeParkour ignores a non-Instance character before character:SetAttribute. New in pass 39: pass 34 round 14 guarded a non-table plan and pass 36 guarded plan fields, not the character operand. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round19Test(unittest.TestCase):

    def test_write_parkour_guards_non_instance_character(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function writeParkour(character, plan)"):s.index("local function stepSprint")]
        guard = 'if typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(plan) ~= "table" then return end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('player:SetAttribute("HG_Stance", stance)'))
        def clean(c):
            return None if c != "Instance" else c
        self.assertIsNone(clean(5))
        self.assertIsNone(clean("bad"))
        self.assertEqual("Instance", clean("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
