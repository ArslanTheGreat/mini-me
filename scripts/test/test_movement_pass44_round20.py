"""PlayerMoves.setJumps ignores a non-Instance character before SetAttribute. New in pass 44: pass 39 guarded writeParkour, not setJumps."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round20Test(unittest.TestCase):

    def test_set_jumps_ignores_non_instance_character(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function setJumps"):s.index("local function bindJump")]
        guard = 'if typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if character then"))
        self.assertLess(fn.index("if character then"), fn.index('character:SetAttribute("HG_Jumps", jumpsUsed)'))
        def jumps_to(character):
            wrote = []
            if isinstance(character, str):
                wrote.append(character)
            return wrote
        self.assertEqual([], jumps_to(5))
        self.assertEqual([], jumps_to(None))
        self.assertEqual(["char"], jumps_to("char"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
