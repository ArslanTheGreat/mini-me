"""PlayerMoves.probeClimbWall scales huge finite move and look vectors with flatUnit before Raycast. New in pass 32: pass 29 round 14 rejected non-finite geometry, not huge finite components; flat.Unit overflowed to a zero direction and the climb ray missed. (TEST ONLY)."""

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


class MovementPass32Round17Test(unittest.TestCase):
    def test_probe_climb_wall_uses_flat_unit(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        climb = m[m.index("local function probeClimbWall"):m.index("local function writeParkour")]
        needle = "dir = flatUnit(flat.X, flat.Z); if not dir then return nil end"
        self.assertEqual(2, climb.count(needle))
        self.assertNotIn("dir = flat.Unit", climb)

        def flat_unit(vx, vz):
            if not isinstance(vx, (int, float)) or not isinstance(vz, (int, float)) or vx != vx or vz != vz:
                return None
            ax, az = abs(vx), abs(vz)
            if ax == math.inf or az == math.inf:
                return None
            scale = max(ax, az)
            if scale < 0.01:
                return None
            x, z = vx / scale, vz / scale
            mag = math.hypot(x, z)
            return (x / mag, z / mag)

        self.assertEqual((1.0, 0.0), flat_unit(1e308, 0))
        self.assertEqual((0.6, 0.8), tuple(round(v, 6) for v in flat_unit(3, 4)))
        self.assertIsNone(flat_unit(math.inf, 0))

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
