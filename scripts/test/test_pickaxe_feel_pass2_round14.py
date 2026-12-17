"""Pickaxe feel pass 2 round 14: pooled impact frame accent bar (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round14ImpactBar(unittest.TestCase):
    def test_accent_bar_shows_scales_and_clears(self):
        j = code(JUICE)
        for key in ("impactBar = true,", "impactBarSeconds = 0.14,", "impactBarHeight = 0.012,", "impactBarWidth = 0.72,", "impactBarColour = Color3.fromRGB(255, 238, 196),"):
            self.assertIn(key, j)
        c = code(CLIENT)
        top = c[c.index("gui.Parent = playerGui"):c.index("local function fxFolder")]
        self.assertIn('local impactBar = Instance.new("Frame")', top)
        self.assertIn('impactBar.Name = "HG_ImpactFrameBar"', top)
        self.assertIn("impactBar.AnchorPoint = Vector2.new(0.5, 0.5)", top)
        self.assertIn("impactBar.Position = UDim2.fromScale(0.5, 0.5)", top)
        self.assertIn("impactBar.Visible = false", top)
        self.assertIn("impactBar.Parent = gui", top)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        self.assertIn('if Juice.on("impactBar") then', fn)
        self.assertIn("finiteNumber(feel and feel.barWidth, finiteNumber(CONFIG.impactBarWidth, 0.72))", fn)
        self.assertIn("local barSeconds = Juice.linger(\"impactBarSeconds\", 0.14)", fn)
        self.assertIn("impactBar.Visible = true", fn)
        self.assertIn("Size = UDim2.new(barWidth * 1.15 * scale, 0, barHeight * 0.35, 0),", fn)
        self.assertIn("impactBar.Visible = false", fn)
        self.assertIn("impactBar.BackgroundTransparency = 1", fn)
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("impactBar.Visible = false", look)
        self.assertIn("impactBar.BackgroundTransparency = 1", look)
if __name__ == "__main__":
    unittest.main()
