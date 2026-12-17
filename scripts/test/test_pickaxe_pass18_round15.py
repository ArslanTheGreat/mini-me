"""Pass 18 round 15: PhysicalMining.pickaxeInHand ignores a disabled or hidden pickaxe."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round15Test(unittest.TestCase):
    def test_server_pickaxe_in_hand_requires_enabled_visible_pickaxe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickaxeInHand(player: Player): Tool?"):code.index("local function ladderModule()")]
        cond = 'if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" and child.Enabled ~= false then'
        handle = 'if handle and handle:IsA("BasePart") then'
        vis = "if (handle.Transparency or 0) < 1 and (handle.LocalTransparencyModifier or 0) < 1 then"
        self.assertIn(cond, fn)
        self.assertIn(handle, fn)
        self.assertIn(vis, fn)
        self.assertLess(fn.index(handle), fn.index(vis))
        self.assertLess(fn.index(vis), fn.index("return child", fn.index(vis)))


if __name__ == "__main__":
    unittest.main()
