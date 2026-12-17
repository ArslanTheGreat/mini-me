"""Pass 4 round 9: PickaxeJuiceClient ignores non-pickaxe Tools in ChildAdded."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round09Test(unittest.TestCase):
    def test_juice_child_added_only_pickaxe(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        added = code[code.index("keep(character.ChildAdded:Connect(function(child)"):code.index("keep(character.ChildRemoved:Connect(function(child)")]
        self.assertIn('if child:GetAttribute("ToolId") ~= "pickaxe" then', added)
        self.assertIn("return", added)
        self.assertLess(added.index('if child:GetAttribute("ToolId") ~= "pickaxe" then'), added.index("releaseTool()"))


if __name__ == "__main__":
    unittest.main()
