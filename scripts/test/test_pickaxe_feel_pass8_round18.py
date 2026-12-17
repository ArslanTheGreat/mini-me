"""Pickaxe feel pass 8 round 18: detach clears attributes on every pickaxe tool (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round18DetachCleanup(unittest.TestCase):
    def test_detach_clears_every_pickaxe_tool(self):
        c = code(CARRY)
        det = c[c.index("function PickaxeCarry.detach(tool, character)"):c.index("function PickaxeCarry.reset()")]
        for s in ("for _, child in ipairs(st.character:GetChildren()) do",
                  "clearAttributes(st.character, child)",
                  "for _, child in ipairs(character:GetChildren()) do",
                  "clearAttributes(character, child)"):
            self.assertIn(s, det)
        self.assertLess(det.index('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then'), det.index("clearAttributes(st.character, child)"))
        self.assertIn("clearAttributes(character, tool)", det)
if __name__ == "__main__":
    unittest.main()
