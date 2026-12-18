"""Movement audit pass 47 round 11: PlayerMoves.humanoid rejects a non-Instance character (TEST ONLY).

New in pass 11: PlayerMoves.humanoid reads player.Character and calls FindFirstChildOfClass; a non-Instance Character value errors before the frame guards can run.
"""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass47Round11Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/PlayerMoves.luau')
        start = p.index('local function humanoid()')
        end = p.index('local function setJumps', start)
        fn = p[start:end]
        guard = 'if typeof(c) ~= "Instance" then return nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("return c and c:FindFirstChildOfClass(\"Humanoid\")"))
        def humanoid(character):
            if character is None or character != "Instance":
                return None
            return "Humanoid"
        self.assertIsNone(humanoid("bad"))
        self.assertEqual("Humanoid", humanoid("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/PlayerMoves.luau').read_bytes(), (MAP / 'Client/PlayerMoves.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
