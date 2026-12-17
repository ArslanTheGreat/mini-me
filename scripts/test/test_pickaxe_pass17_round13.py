"""Pass 17 round 13: PhysicalMining.strike refuses an infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round13Test(unittest.TestCase):
    def test_strike_refuses_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local tool, pick = toolOf(player)")]
        old = 'if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then'
        nan_guard = 'if bodyHum and type(bodyHum.Health) == "number" and not (bodyHum.Health > 0) then'
        guard = 'if bodyHum and type(bodyHum.Health) == "number" and (bodyHum.Health == math.huge or bodyHum.Health == -math.huge) then'
        sit = "if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then"
        self.assertIn(old, strike)
        self.assertIn(nan_guard, strike)
        self.assertIn(guard, strike)
        self.assertLess(strike.index(old), strike.index(nan_guard))
        self.assertLess(strike.index(nan_guard), strike.index(guard))
        self.assertLess(strike.index(guard), strike.index(sit))
        block = strike[strike.index(guard):strike.index(sit)]
        self.assertIn('return refuse(player, "a dead hand cannot cut a seam")', block)


if __name__ == "__main__":
    unittest.main()
