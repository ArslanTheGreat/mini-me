"""Pass 13 round 16: PickaxeSwing.attach requires the pickaxe to be equipped in the character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round16Test(unittest.TestCase):
    def test_attach_requires_equipped_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        self.assertIn("if tool.Parent ~= character then", fn)
        self.assertIn("return nil", fn[fn.index("if tool.Parent ~= character then"):])
        self.assertLess(fn.index("if tool.Parent ~= character then"), fn.index('local handle = tool:FindFirstChild("Handle")'))


if __name__ == "__main__":
    unittest.main()
