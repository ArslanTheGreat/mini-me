"""Pass 43 round 04: PlayerMoves.forwardHeld sanitizes MoveDirection magnitude before the forward check. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round04Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/PlayerMoves.luau')
        start = p.index('local function forwardHeld(hum)')
        end = p.index('local function isGrounded(hum)', start)
        fn = p[start:end]
        self.assertIn('local moveMag = hum.MoveDirection.Magnitude; if type(moveMag) ~= "number" or moveMag ~= moveMag or math.abs(moveMag) == math.huge then moveMag = 0 end', fn)
        self.assertIn('return moveMag > 0.1', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/PlayerMoves.luau').read_bytes(), (MAP / 'Client/PlayerMoves.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
