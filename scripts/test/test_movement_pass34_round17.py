"""PlayerMoves.bindJump refuses a non-Instance character before FindFirstChildOfClass. New in pass 34: pass 17 guarded the binding's connection cleanup and pass 16 guarded stale patients, not a non-Instance character passed to bindJump; a number or string errored on FindFirstChildOfClass. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round17Test(unittest.TestCase):
    def test_bind_jump_guards_character_instance(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        start = m.index("local function bindJump(character)")
        end = m.index("local function forwardHeld(hum)", start)
        fn = m[start:end]
        guard = 'if typeof(character) ~= "Instance" then return end'
        pinned = 'local hum = character and character:FindFirstChildOfClass("Humanoid")'
        self.assertIn(guard, fn)
        self.assertIn(pinned, fn)
        self.assertLess(fn.index(guard), fn.index(pinned))

        def accept(character):
            return isinstance(character, dict)

        self.assertFalse(accept(5))
        self.assertFalse(accept("bad"))
        self.assertFalse(accept(None))
        self.assertTrue(accept({"Name": "Dummy"}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
