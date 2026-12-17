"""Pass 17 round 12: PhysicalMining.strike refuses a body welded to a SeatPart."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round12Test(unittest.TestCase):
    def test_strike_refuses_seat_part(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local tool, pick = toolOf(player)")]
        sit = "if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then"
        guard = "if bodyHum and bodyHum.SeatPart ~= nil then"
        refusal = 'return refuse(player, "a seated or ragdolled hand cannot cut a seam")'
        self.assertIn(sit, strike)
        self.assertIn(guard, strike)
        self.assertLess(strike.index(sit), strike.index(guard))
        block = strike[strike.index(guard):]
        self.assertIn(refusal, block)
        self.assertLess(strike.index(guard), strike.index("local bodyChar = player.Character"))


if __name__ == "__main__":
    unittest.main()
