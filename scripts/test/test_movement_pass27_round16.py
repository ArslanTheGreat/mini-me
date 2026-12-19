"""Movement audit pass 27 round 16: PlayerMoves.probeVault scales huge finite move and look vectors before Unit (TEST ONLY).

New in pass 27: PlayerMoves.probeVault now normalizes huge finite move or look vectors with max-component scaling before Unit and returns nil for non-finite input.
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


class MovementPass27Round16Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        self.assertIn("local function flatUnit(vx, vz)", m)
        hstart = m.index("local function flatUnit(vx, vz)")
        hend = m.index("local function probeVault", hstart)
        helper = m[hstart:hend]
        for token in [
            'if type(vx) ~= "number" or type(vz) ~= "number" or vx ~= vx or vz ~= vz then',
            "local scale = math.max(ax, az)",
            "return Vector3.new(vx / scale, 0, vz / scale).Unit",
        ]:
            self.assertIn(token, helper)
        pstart = m.index("local function probeVault")
        probe = m[pstart:m.index("UserInputService.JumpRequest:Connect")]
        self.assertIn("flatUnit(move.X, move.Z)", probe)
        self.assertIn("flatUnit(look.X, look.Z)", probe)

        def flat_unit(vx, vz):
            if not isinstance(vx, (int, float)) or not isinstance(vz, (int, float)) or vx != vx or vz != vz:
                return None
            ax, az = abs(vx), abs(vz)
            if ax == math.inf or az == math.inf:
                return None
            scale = max(ax, az)
            if scale < 0.01:
                return None
            nx, nz = vx / scale, vz / scale
            mag = math.hypot(nx, nz)
            return (nx / mag, nz / mag)

        u = flat_unit(1e308, 1e308)
        self.assertIsNotNone(u)
        self.assertAlmostEqual(2 ** -0.5, u[0], places=9)
        self.assertAlmostEqual(2 ** -0.5, u[1], places=9)
        u2 = flat_unit(-1e308, 1e308)
        self.assertAlmostEqual(-2 ** -0.5, u2[0], places=9)
        self.assertIsNone(flat_unit(float("nan"), 1.0))
        self.assertIsNone(flat_unit(math.inf, 1.0))
        self.assertIsNone(flat_unit(0.0, 0.005))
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
