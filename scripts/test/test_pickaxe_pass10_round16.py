"""Pass 10 round 16: PhysicalMining.strike refuses a NaN-health Humanoid."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round16Test(unittest.TestCase):
    def test_strike_refuses_nan_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike"):code.index("local tool, pick = toolOf(player)")]
        old = 'if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then'
        guard = 'if bodyHum and type(bodyHum.Health) == "number" and not (bodyHum.Health > 0) then'
        self.assertIn(old, strike)
        self.assertIn(guard, strike)
        self.assertLess(strike.index(old), strike.index(guard))
        self.assertLess(strike.index(guard), strike.index("if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then"))
        self.assertGreaterEqual(strike.count('return refuse(player, "a dead hand cannot cut a seam")'), 2)


if __name__ == "__main__":
    unittest.main()
