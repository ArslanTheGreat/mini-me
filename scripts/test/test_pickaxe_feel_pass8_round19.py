"""Pickaxe feel pass 8 round 19: unequip calls clearLook to cancel slash and spark tweens (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19UnequipClearLook(unittest.TestCase):
    def test_release_tool_uses_clear_look(self):
        c = code(JCLIENT)
        clear = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        for s in ("for _, slot in ipairs(p.slash or {}) do", "table.clear(slot.tweens)", "for _, slot in ipairs(p.sparks or {}) do", "slot.token += 1"):
            self.assertIn(s, clear)
        rt = c[c.index("local function releaseTool()"):c.index("local function watchCharacter(character)")]
        self.assertIn("clearLook()", rt)
        self.assertLess(rt.index("clearLook()"), rt.index("state.tool = nil"))
        self.assertLess(c.index("local function clearLook()"), c.index("local function releaseTool()"))
if __name__ == "__main__":
    unittest.main()
