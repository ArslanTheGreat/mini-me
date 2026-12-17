"""Pickaxe feel pass 7 round 19: unequip cancels the impact bar tween and resets the bar (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19UnequipBarCleanup(unittest.TestCase):
    def test_release_tool_cancels_bar_tween_and_resets_bar(self):
        c = code(JCLIENT)
        rt = c[c.index("local function releaseTool()"):c.index("local function watchCharacter(character)")]
        for s in ("if state.barTween then", "state.barTween:Cancel()", "state.barTween = nil",
                  "impactBar.Size = UDim2.new(0, 0, 0, 0)",
                  "impactBar.Position = UDim2.fromScale(0.5, 0.5)",
                  "impactBar.BackgroundColor3 = Color3.fromRGB(255, 238, 196)",
                  "impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)"):
            self.assertIn(s, rt)
        self.assertLess(rt.index("state.barTween:Cancel()"), rt.index("impactBar.Visible = false"))
if __name__ == "__main__":
    unittest.main()
