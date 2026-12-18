"""PlayerMoves.probeClimbWall rejects non-finite root, move, ray-hit, floor and result values (TEST ONLY). New in pass 29: pass 27 round 17 guarded probeVault ray-hit values, not the climb wall probe. (TEST ONLY)."""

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


class MovementPass29Round14Test(unittest.TestCase):
    def test_probe_climb_wall_rejects_non_finite_geometry(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        climb = m[m.index("local function probeClimbWall"):m.index("local function writeParkour")]
        for needle in (
            "local function finiteNumber(n)",
            "local function finiteVector(v)",
            "if not finiteVector(root.Position) then return nil end",
            "if not finiteVector(move) then return nil end",
            "if hit and (not finiteVector(hit.Position) or not finiteVector(hit.Normal)) then return nil end",
            "if floor and not finiteVector(floor.Position) then return nil end",
            "if not (finiteNumber(distance) and finiteNumber(topY) and finiteNumber(feetY) and finiteNumber(dir.X) and finiteNumber(dir.Z)) then",
        ):
            self.assertIn(needle, climb)

        def finite(n):
            return isinstance(n, (int, float)) and n == n and abs(n) != math.inf

        def finite_vec(v):
            return v is not None and finite(v[0]) and finite(v[1]) and finite(v[2])

        def probe_ok(root, move, hit, normal, floor):
            if not finite_vec(root) or not finite_vec(move):
                return None
            if hit is not None and (not finite_vec(hit) or not finite_vec(normal)):
                return None
            if floor is not None and not finite_vec(floor):
                return None
            return "ok"

        self.assertIsNone(probe_ok((float("nan"), 0, 0), (1, 0, 0), (1, 0, 0), (-1, 0, 0), None))
        self.assertIsNone(probe_ok((0, 0, 0), (1, 0, 0), (float("nan"), 0, 0), (-1, 0, 0), None))
        self.assertIsNone(probe_ok((0, 0, 0), (1, 0, 0), (1, 0, 0), (-1, 0, 0), (0, math.inf, 0)))
        self.assertEqual("ok", probe_ok((0, 0, 0), (0, 0, -1), (0, 1, -2), (0, 0, 1), (0, 0, 0)))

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
