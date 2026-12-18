"""Pass 43 round 05: PlayerMoves.stepSprint wall probe guards MoveDirection X and Z before the flat length. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round05Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/PlayerMoves.luau')
        start = p.index('local function stepSprint(dt)')
        end = p.index('local function press(on)', start)
        fn = p[start:end]
        self.assertIn('local moveDir = hum.MoveDirection; local dirX, dirZ = moveDir.X, moveDir.Z; if type(dirX) ~= "number" and type(dirX) ~= "string" then dirX = 0 end; if type(dirZ) ~= "number" and type(dirZ) ~= "string" then dirZ = 0 end; dirX, dirZ = tonumber(dirX) or 0, tonumber(dirZ) or 0; if dirX ~= dirX or dirZ ~= dirZ or math.abs(dirX) == math.huge or math.abs(dirZ) == math.huge then dirX, dirZ = 0, 0 end', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/PlayerMoves.luau').read_bytes(), (MAP / 'Client/PlayerMoves.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
