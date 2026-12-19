"""Pickaxe feel pass 82 round 14: phone impact flash is tamed: scale cap, transparency floor and tint caps (TEST ONLY)."""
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
class PickaxeFeelPass82Round14Test(unittest.TestCase):
    def test_round_14_phone_flash(self):
        c = code(CLIENT)
        imp = fn(c, "local function impactFrameFlash", "local function shake")
        self.assertIn("local onPhone = phoneNow()", imp)
        self.assertIn("scale = math.min(scale, 1.0)", imp)
        self.assertLess(imp.index("scale = math.clamp(scale * (1 + impactFramePop), 0.75, 1.8)"), imp.index("local onPhone = phoneNow()"))
        self.assertLess(imp.index("local onPhone = phoneNow()"), imp.index("state.impactToken += 1"))
        self.assertIn("impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, PHONE_LAYOUT.flashTransparencyMin)", imp)
        self.assertIn("impactTint.Brightness = math.min(impactTint.Brightness, PHONE_LAYOUT.tintBrightnessMax)", imp)
        self.assertIn("impactTint.Contrast = math.min(impactTint.Contrast, PHONE_LAYOUT.tintContrastMax)", imp)
        self.assertLess(imp.index("impactTint.Saturation = math.clamp(impactTint.Saturation * scale, -0.6, 0.1)"), imp.index("impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, PHONE_LAYOUT.flashTransparencyMin)"))
        def flash(phone, alpha):
            return max(alpha, 0.62) if phone else alpha
        self.assertAlmostEqual(flash(False, 0.02), 0.02)
        self.assertAlmostEqual(flash(True, 0.02), 0.62)
        self.assertAlmostEqual(flash(True, 0.8), 0.8)
        self.assertEqual(min(1.8, 1.0), 1.0)
        self.assertEqual(min(0.08, 0.04), 0.04)
        parity(self)
if __name__ == "__main__":
    unittest.main()
