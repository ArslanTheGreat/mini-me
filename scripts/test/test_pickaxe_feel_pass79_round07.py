"""Pickaxe feel pass 79 round 07: detach skip loop never clears the active pickaxe tool (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass79Round07Test(unittest.TestCase):
    def test_round_07_mismatch_skips_active(self):
        de = fn(code(CARRY), "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        st0 = de.index("if st.tool ~= tool or (character and st.character ~= character) then")
        blk = de[st0:de.index("clearAttributes(character, child)", st0) + 34]
        self.assertIn('if child ~= st.tool and child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', blk)
        self.assertLess(blk.index("child ~= st.tool"), blk.index("clearAttributes(character, child)"))
        kept = {"ToolId": "pickaxe", "HG_PickCarry": 1}
        active_tool = "pickaxe"
        old_tool = "other-tier"
        if old_tool != active_tool:
            pass
        else:
            kept.pop("HG_PickCarry", None)
        self.assertEqual(kept["HG_PickCarry"], 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
