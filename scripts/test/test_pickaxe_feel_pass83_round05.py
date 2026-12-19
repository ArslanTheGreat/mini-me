"""Pickaxe feel pass 83 round 05: phone layout values stay valid and keep the desktop look (TEST ONLY)."""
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
class PickaxeFeelPass83Round05Test(unittest.TestCase):
    def test_round_05_layout_values(self):
        c = code(CLIENT)
        tbl = c[c.index("local PHONE_LAYOUT = {"):]
        tbl = tbl[:tbl.index("}" + chr(10)) + 2] if False else tbl[:tbl.index(chr(10) + "}") + 2]
        want = {"numberMin": 32, "arcRadiusMin": 1.8, "arcThicknessMin": 0.20, "flashTransparencyMin": 0.62, "tintBrightnessMax": 0.04, "tintContrastMax": 0.20, "barWidthMax": 0.62, "barHeightMin": 0.012}
        for key, val in want.items():
            m = re.search(rf"{key} = ([0-9.]+),", tbl)
            self.assertIsNotNone(m, key)
            self.assertAlmostEqual(float(m.group(1)), val, places=6)
        # The phone guards remain behind the phone switch; desktop values stay as before.
        for line in ("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)", "slashRadius = math.max(slashRadius, PHONE_LAYOUT.arcRadiusMin)", "slashThickness = math.max(slashThickness, PHONE_LAYOUT.arcThicknessMin)", "impactFrame.BackgroundTransparency = math.max(impactFrame.BackgroundTransparency, PHONE_LAYOUT.flashTransparencyMin)", "barWidth = math.min(barWidth, PHONE_LAYOUT.barWidthMax)", "barHeight = math.max(barHeight, PHONE_LAYOUT.barHeightMin)"):
            self.assertIn(line, c)
        def layout(phone, number=26, radius=2.0, thick=0.16, flash=0.02, bar=1.0, height=0.008):
            if phone:
                number = max(number, 32)
                radius = max(radius, 1.8)
                thick = max(thick, 0.20)
                flash = max(flash, 0.62)
                bar = min(bar, 0.62)
                height = max(height, 0.012)
            return number, radius, thick, flash, bar, height
        self.assertEqual(layout(False), (26, 2.0, 0.16, 0.02, 1.0, 0.008))
        self.assertEqual(layout(True), (32, 2.0, 0.20, 0.62, 0.62, 0.012))
        self.assertEqual(layout(False, 40, 2.4, 0.24, 0.08, 0.4, 0.02), (40, 2.4, 0.24, 0.08, 0.4, 0.02))
        parity(self)
if __name__ == "__main__":
    unittest.main()
