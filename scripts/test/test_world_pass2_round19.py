"""World pass 2 round 19: PlayerMoves movement probes must ignore water."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PlayerMoves.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "PlayerMoves.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class PlayerMovesProbeWaterTest(unittest.TestCase):
    def test_params_for_ignores_water_and_respects_collision(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function paramsFor(")
            end = src.index("\nend", start) + 4
            block = src[start:end]
            self.assertIn("params.RespectCanCollide = true", block, path)
            self.assertIn("params.IgnoreWater = true", block, path)
            self.assertIn("probeParams = params", block, path)

    def test_beta_and_map_movement_copies_stay_identical(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
