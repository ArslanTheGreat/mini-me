"""Pass 18 round 19: ToolOwn.equip refuses a non-number Health body before the wait."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round19Test(unittest.TestCase):
    def test_equip_rejects_non_number_health_before_wait(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        old = 'if type(humanoid.Health) == "number" and (humanoid.Health == math.huge or humanoid.Health == -math.huge) then'
        guard = 'if type(humanoid.Health) ~= "number" then'
        after = "local tool = findOne(player, id)"
        self.assertIn(old, equip)
        self.assertIn(guard, equip)
        self.assertLess(equip.index(old), equip.index(guard))
        self.assertLess(equip.index(guard), equip.index(after))
        block = equip[equip.index(guard):equip.index(after)]
        self.assertIn('return "dead humanoid"', block)


if __name__ == "__main__":
    unittest.main()
