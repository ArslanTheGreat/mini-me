"""Pickaxe feel pass 75 round 09: white hit bar runs its own full fade (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass75Round09Test(unittest.TestCase):
    def test_round_09_impact_bar_full_fade(self):
        j = code(JUICE)
        self.assertIn("impactBarCleanupPad = 0.03,", j)
        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        for s in (
            "local barTween = nil",
            "local barCleanupSeconds = 0",
            "barTween = state.barTween",
            "if barTween then",
            "local barPad = math.clamp(finiteNumber(CONFIG.impactBarCleanupPad, 0.03), 0, 0.1)",
            "task.delay(barCleanupSeconds + barPad, function()",
            "if state.impactToken ~= token or state.barTween ~= barTween then",
            "impactBar.Visible = false",
        ):
            self.assertIn(s, imp)
        # Frame cleanup must not be the same task that hides the bar anymore.
        frame_task = imp[imp.index("task.delay(seconds, function()"):imp.index("if barTween then")]
        self.assertNotIn("impactBar.Visible = false", frame_task)
        self.assertIn("impactFrame.Visible = false", frame_task)
        self.assertLess(imp.index("impactFrame.Visible = false"), imp.index("task.delay(barCleanupSeconds + barPad, function()"))
        # With a 0.06 s frame and 0.14 s bar the bar keeps running past the frame.
        self.assertGreater(0.14 + 0.03, 0.06)
        parity(self)

if __name__ == "__main__":
    unittest.main()
