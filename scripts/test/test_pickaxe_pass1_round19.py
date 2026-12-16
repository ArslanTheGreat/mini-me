"""Pass 1 round 19: PickaxeClient Equipped ignores a stale tool no longer in the character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICK = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass1Round19Test(unittest.TestCase):
    def test_equipped_guard_checks_tool_parent_and_current_character(self) -> None:
        code = strip_comments(PICK.read_text(encoding="utf-8"))
        equip = code[code.index("tool.Equipped:Connect(function()"):code.index("tool.Unequipped:Connect(function()")]
        self.assertIn("if tool.Parent ~= char or player.Character ~= char then", equip)
        self.assertLess(equip.index("if tool.Parent ~= char or player.Character ~= char then"), equip.index("fit(tool)"))
        self.assertLess(equip.index("if tool.Parent ~= char or player.Character ~= char then"), equip.index("PickaxeSwing.attach(tool, char)"))


if __name__ == "__main__":
    unittest.main()
