"""Pass 12 round 19: PickaxeCarry.clearAttributes survives a destroyed character or tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round19Test(unittest.TestCase):
    def test_clear_attributes_is_safe_on_destroyed_instances(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        block = code[code.index("local function clearAttributes"):code.index("local function disconnectDied")]
        self.assertEqual(2, block.count("pcall(function()"))
        self.assertIn('character:SetAttribute("HG_PickCarry", nil)', block)
        self.assertIn('character:SetAttribute("HG_PickCarryState", nil)', block)
        self.assertIn('tool:SetAttribute("HG_PickCarry", nil)', block)


if __name__ == "__main__":
    unittest.main()
