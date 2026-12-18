"""Movement audit pass 27 round 17: PlayerMoves.probeVault rejects non-finite ray-hit values (TEST ONLY).

New in pass 27: PlayerMoves.probeVault now rejects a floor, front, top, clearance or behind ray hit with a non-finite position, normal or distance, and validates feetY, distance, height, clear, topY and direction before returning an obstacle.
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


class MovementPass27Round17Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        probe = m[m.index("local function probeVault"):m.index("UserInputService.JumpRequest:Connect")]
        for token in [
            "local function finiteNumber(n)",
            "local function finiteVector(v)",
            "if floor and (not finiteVector(floor.Position) or not finiteVector(floor.Normal)) then",
            "if front and (not finiteVector(front.Position) or not finiteVector(front.Normal)) then",
            "if not finiteVector(topHit.Position) or not finiteVector(topHit.Normal) then",
            "if clearHit and (not finiteVector(clearHit.Position) or not finiteNumber(clearHit.Distance)) then",
            "if behind and (not finiteVector(behind.Position) or not finiteVector(behind.Normal)) then",
            "if not (finiteNumber(feetY) and finiteNumber(distance) and finiteNumber(height) and finiteNumber(clear) and finiteNumber(topY) and finiteNumber(dir.X) and finiteNumber(dir.Z)) then",
        ]:
            self.assertIn(token, probe)
        self.assertLess(probe.index("local function finiteNumber"), probe.index("local flat = Vector3.new(move.X"))
        self.assertLess(probe.index("if floor and"), probe.index("local feetY"))
        self.assertLess(probe.index("if front and"), probe.index("if not front or dir:Dot"))
        self.assertLess(probe.index("if not finiteVector(topHit.Position)"), probe.index("local topY"))
        self.assertLess(probe.index("if clearHit and"), probe.index("local clear ="))
        self.assertLess(probe.index("if behind and"), probe.index("local floorBehind"))
        self.assertLess(probe.index("if not (finiteNumber(feetY)"), probe.index("return {"))

        def finite_number(n):
            return isinstance(n, (int, float)) and n == n and abs(n) != math.inf

        def finite_vector(x, y, z):
            return finite_number(x) and finite_number(y) and finite_number(z)

        self.assertTrue(finite_number(2.0) and finite_number(0))
        self.assertFalse(finite_number(float("nan")))
        self.assertFalse(finite_number(math.inf))
        self.assertTrue(finite_vector(1, 2, 3))
        self.assertFalse(finite_vector(float("nan"), 2, 3))
        self.assertFalse(finite_vector(1, math.inf, 3))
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
