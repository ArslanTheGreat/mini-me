"""Pass 13 round 11: PickaxeSwing.toolOf refuses a disabled pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round11Test(unittest.TestCase):
    def test_tool_of_refuses_disabled_pickaxe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function toolOf(character)"):code.index("local function shakeOn(character)")]
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" and child.Enabled ~= false then', fn)
        self.assertIn('if handle and handle:IsA("BasePart") then', fn)


if __name__ == "__main__":
    unittest.main()
