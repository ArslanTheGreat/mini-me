"""Pass 13 round 4: PickaxeCarry.detach clears fallback flags inside pcall."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round04Test(unittest.TestCase):
    def test_detach_fallback_clears_are_safe(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.detach(tool, character)"):code.index("function PickaxeCarry.reset()")]
        block = fn[fn.index("elseif character then"):]
        self.assertEqual(2, block.count("pcall(function()"))
        self.assertIn('character:SetAttribute("HG_PickCarry", nil)', block)
        self.assertIn('character:SetAttribute("HG_PickCarryState", nil)', block)
        self.assertIn('tool:SetAttribute("HG_PickCarry", nil)', block)


if __name__ == "__main__":
    unittest.main()
