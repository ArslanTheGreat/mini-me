"""Pickaxe feel pass 84 round 16: break flash reads stronger on desktop and stays capped on phone (TEST ONLY)."""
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
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round16Test(unittest.TestCase):
    def test_round_16_break_flash(self):
        c = code(CLIENT)
        f = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("BREAK_FLASH_ALPHA_GAIN", f)
        self.assertIn("impactFrame.BackgroundTransparency = math.max(0.02, impactFrame.BackgroundTransparency - BREAK_FLASH_ALPHA_GAIN)", f)
        self.assertLess(f.index("BREAK_FLASH_ALPHA_GAIN"), f.index("impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, PHONE_LAYOUT.flashTransparencyMin)"))
        self.assertIn("breakImpactFrameHold, 1.15", f)
        def flash(alpha, breaking, phone):
            if breaking:
                alpha = max(0.02, alpha - 0.06)
            if phone:
                alpha = max(alpha, 0.62)
            return alpha
        base = 0.24
        self.assertLess(flash(base, True, False), flash(base, False, False))
        self.assertEqual(flash(base, True, True), 0.62)
        self.assertLessEqual(flash(0.04, True, True), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
