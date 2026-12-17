"""Pass 7 round 5: ToolOwn.equip rechecks the body after the 0.05 s wait."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round05Test(unittest.TestCase):
    def test_equip_rechecks_body_after_wait(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau").read_text(encoding="utf-8"))
        equip = code[code.index("function ToolOwn.equip(player, id): string"):code.index("local started = false")]
        self.assertIn("if player.Character ~= char or not char.Parent then", equip)
        self.assertIn('return "body changed"', equip)
        self.assertIn('local liveHum = char:FindFirstChildOfClass("Humanoid")', equip)
        self.assertIn('if not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then', equip)
        self.assertLess(equip.index("task.wait(0.05)"), equip.index("if player.Character ~= char or not char.Parent then"))
        self.assertLess(equip.index("if not liveHum or"), equip.index("local hand = ToolOwn.equipped(player, id)"))


if __name__ == "__main__":
    unittest.main()
