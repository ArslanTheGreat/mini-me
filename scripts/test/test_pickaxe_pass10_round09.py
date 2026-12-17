"""Pass 10 round 9: PhysicalMining.strike rejects an infinite aim before Unit."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round09Test(unittest.TestCase):
    def test_strike_rejects_infinite_aim(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local function ensureStarterRock")]
        guard = "if aim.X == math.huge or aim.X == -math.huge or aim.Y == math.huge or aim.Y == -math.huge or aim.Z == math.huge or aim.Z == -math.huge then"
        old = "if aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or aim.Magnitude < 0.1 then"
        self.assertIn(old, strike)
        self.assertIn(guard, strike)
        self.assertLess(strike.index(old), strike.index(guard))
        self.assertLess(strike.index(guard), strike.index("aim = aim.Unit"))
        self.assertIn("aim = Vector3.new(0, 0, -1)", strike[strike.index(guard):strike.index("aim = aim.Unit")])


if __name__ == "__main__":
    unittest.main()
