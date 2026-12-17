"""Pass 17 round 14: PhysicalMining.strike rejects an aim whose Magnitude overflows to infinity."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round14Test(unittest.TestCase):
    def test_strike_rejects_overflowed_aim(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local function ensureStarterRock")]
        inf_guard = "if aim.X == math.huge or aim.X == -math.huge or aim.Y == math.huge or aim.Y == -math.huge or aim.Z == math.huge or aim.Z == -math.huge then"
        guard = "if not (aimMag >= 0.1) or aimMag == math.huge or aimMag ~= aimMag then"
        self.assertIn(inf_guard, strike)
        self.assertIn("local aimMag = aim.Magnitude", strike)
        self.assertIn(guard, strike)
        self.assertLess(strike.index(inf_guard), strike.index("local aimMag = aim.Magnitude"))
        self.assertLess(strike.index(guard), strike.index("aim = aim.Unit"))
        block = strike[strike.index(guard):strike.index("aim = aim.Unit")]
        self.assertIn("aim = Vector3.new(0, 0, -1)", block)


if __name__ == "__main__":
    unittest.main()
