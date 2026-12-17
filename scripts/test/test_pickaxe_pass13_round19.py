"""Pass 13 round 19: PickaxeCarry.resolve rejects a tool whose ToolId is no longer pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round19Test(unittest.TestCase):
    def test_resolve_requires_pickaxe_tool_id(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        res = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step")]
        self.assertIn('if tool:GetAttribute("ToolId") ~= "pickaxe" then', res)
        self.assertIn("return nil", res[res.index('if tool:GetAttribute("ToolId") ~= "pickaxe" then'):])
        self.assertLess(res.index('if tool:GetAttribute("ToolId") ~= "pickaxe" then'), res.index('local arm = character:FindFirstChild("Right Arm")'))


if __name__ == "__main__":
    unittest.main()
