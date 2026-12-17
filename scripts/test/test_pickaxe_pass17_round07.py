"""Pass 17 round 7: ToolOwn.equip refuses an infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round07Test(unittest.TestCase):
    def test_equip_refuses_infinite_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        nan_guard = 'if type(humanoid.Health) == "number" and not (humanoid.Health > 0) then'
        guard = 'if type(humanoid.Health) == "number" and (humanoid.Health == math.huge or humanoid.Health == -math.huge) then'
        self.assertIn(nan_guard, equip)
        self.assertIn(guard, equip)
        self.assertLess(equip.index(nan_guard), equip.index(guard))
        self.assertLess(equip.index(guard), equip.index("local tool = findOne(player, id)"))
        block = equip[equip.index(guard):]
        self.assertIn('return "dead humanoid"', block)


if __name__ == "__main__":
    unittest.main()
