"""Pass 10 round 20: ToolOwn.equip and handBack treat NaN health as dead."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round20Test(unittest.TestCase):
    def test_tool_own_rejects_nan_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        handback = code[code.index("local function handBack(player, char)"):code.index("local function hook(player)")]
        old_equip = 'if type(humanoid.Health) == "number" and humanoid.Health <= 0 then'
        nan_guard = 'if type(humanoid.Health) == "number" and not (humanoid.Health > 0) then'
        self.assertIn(old_equip, equip)
        self.assertIn(nan_guard, equip)
        self.assertLess(equip.index(old_equip), equip.index(nan_guard))
        self.assertLess(equip.index(nan_guard), equip.index("local tool = findOne(player, id)"))
        old_live = 'if not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then'
        nan_live = 'if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then'
        self.assertIn(old_live, equip)
        self.assertIn(nan_live, equip)
        self.assertLess(equip.index(old_live), equip.index(nan_live))
        old_back = 'if type(hum.Health) == "number" and hum.Health <= 0 then'
        nan_back = 'if type(hum.Health) == "number" and not (hum.Health > 0) then'
        self.assertIn(old_back, handback)
        self.assertIn(nan_back, handback)
        self.assertLess(handback.index(old_back), handback.index(nan_back))
        self.assertLess(handback.index(nan_back), handback.index("ToolOwn.sync(player)"))


if __name__ == "__main__":
    unittest.main()
