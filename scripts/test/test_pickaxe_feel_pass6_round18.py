"""Pickaxe feel pass 6 round 18: unequipping clears the hit moment window and frame (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round18UnequipCleanup(unittest.TestCase):
    def test_release_tool_clears_hit_window(self):
        c = code(JCLIENT)
        rt = c[c.index("local function releaseTool()"):c.index("local function watchCharacter(character)")]
        for s in ("state.impactToken += 1", "state.nextSlash = 0", "table.clear(impactTimes)",
                  "state.hitHeat = 0", "state.hitStreak = 0", "state.lastHitClock = nil",
                  "impactFrame.Visible = false", "impactBar.Visible = false", "impactTint.Enabled = false"):
            self.assertIn(s, rt)
        self.assertIn("releaseTool()", c[c.index("local function watchCharacter(character)"):])
if __name__ == "__main__":
    unittest.main()
