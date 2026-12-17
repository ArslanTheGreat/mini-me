"""Pass 18 round 17: ToolOwn.equip refuses a non-finite or non-number Health body after the wait."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round17Test(unittest.TestCase):
    def test_equip_rechecks_invalid_health_after_wait(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        old = 'if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then'
        guard = 'if type(liveHum.Health) ~= "number" or liveHum.Health == math.huge or liveHum.Health == -math.huge then'
        after = "local hand = ToolOwn.equipped(player, id)"
        self.assertIn(old, equip)
        self.assertIn(guard, equip)
        self.assertLess(equip.index(old), equip.index(guard))
        self.assertLess(equip.index(guard), equip.index(after))
        block = equip[equip.index(guard):equip.index(after)]
        self.assertIn('return "dead humanoid"', block)


if __name__ == "__main__":
    unittest.main()
