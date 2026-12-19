"""Pickaxe feel pass 82 round 15: phone hit bar stays capped at 0.62 width and at least 0.012 tall (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass82Round15Test(unittest.TestCase):
    def test_round_15_phone_bar(self):
        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        self.assertIn("barWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)", imp)
        self.assertIn("barHeight = math.max(barHeight, PHONE_LAYOUT.barHeightMin)", imp)
        self.assertLess(imp.index("barHeight = barHeight * (1 + impactBarPop)"), imp.index("barWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)"))
        self.assertLess(imp.index("barWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)"), imp.index("local barSeconds"))
        self.assertLess(imp.index("barHeight = math.max(barHeight, PHONE_LAYOUT.barHeightMin)"), imp.index("local barSeconds"))
        self.assertLess(imp.index("barWidth = barWidth * (1 + impactBarPop)"), imp.index("impactBar.Size = UDim2.new(barWidth * scale, 0, barHeight, 0)"))
        def bar(phone, width, height):
            if phone:
                width = min(width, 0.62)
                height = max(height, 0.012)
            return width, height
        self.assertEqual(bar(False, 1.0, 0.008), (1.0, 0.008))
        self.assertEqual(bar(True, 1.0, 0.008), (0.62, 0.012))
        self.assertEqual(bar(True, 0.4, 0.02), (0.4, 0.02))
        parity(self)
if __name__ == "__main__":
    unittest.main()
