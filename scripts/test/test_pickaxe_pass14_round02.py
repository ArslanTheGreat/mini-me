"""Pass 14 round 2: PickaxeCarry.attach refuses a disabled or locked pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round02Test(unittest.TestCase):
    def test_attach_refuses_disabled_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        self.assertIn("if tool.Enabled == false then", fn)
        self.assertLess(fn.index("if tool.Enabled == false then"), fn.index('local handle = tool:FindFirstChild("Handle")'))
        self.assertIn("return nil", fn[fn.index("if tool.Enabled == false then"):])


if __name__ == "__main__":
    unittest.main()
