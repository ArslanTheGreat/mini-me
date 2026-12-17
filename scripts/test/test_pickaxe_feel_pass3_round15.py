"""Pickaxe feel pass 3 round 15: shared hit palette tints slash and sparks (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round15HitPalette(unittest.TestCase):
    def test_hit_hot_palette_shared(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitHot(stage): Color3", j)
        fn = j[j.index("function PickaxeJuice.hitHot"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("local row = PickaxeJuice.swingFeel(stage)", fn)
        self.assertIn("local c = if type(row) == \"table\" then row.hot else nil", fn)
        self.assertIn("return Color3.fromRGB(255, 246, 228)", fn)
        self.assertIn("return Color3.fromRGB(channel(c[1], 255), channel(c[2], 246), channel(c[3], 228))", fn)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        self.assertIn("local hotColour = Juice.hitHot(stage)", sl)
        self.assertIn("local hotColour = Juice.hitHot(stage)", sp)
        self.assertNotIn("local hotColour = Color3.fromRGB(255, 250, 236)", sl)
        self.assertNotIn("local hotColour = Color3.fromRGB(255, 250, 236)", sp)
if __name__ == "__main__":
    unittest.main()
