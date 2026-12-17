"""Pickaxe feel pass 2 round 13: impact frame scales with the three-swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round13ImpactStage(unittest.TestCase):
    def test_impact_frame_scales_by_stage(self):
        c = code(CLIENT)
        fn = c[c.index("local function impactFrameFlash"):c.index("local function shake")]
        self.assertIn("impactTint.Brightness = CONFIG.impactFrameBrightness", fn)
        self.assertIn("impactTint.Enabled = true", fn)
        self.assertIn("state.character:GetAttribute(\"HG_ImpactStage\") or state.character:GetAttribute(\"HG_ComboStage\")", fn)
        self.assertIn("local feel = Juice.stageFeel(stage)", fn)
        self.assertIn("local scale = math.clamp(finiteNumber(feel and feel.impactScale, 1), 0.75, 1.6)", fn)
        self.assertIn("impactTint.Brightness = math.clamp(impactTint.Brightness * scale, 0, 0.6)", fn)
        self.assertIn("impactTint.Contrast = math.clamp(impactTint.Contrast * scale, 0, 0.8)", fn)
        self.assertIn("impactTint.Saturation = math.clamp(impactTint.Saturation * scale, -0.6, 0.1)", fn)
        self.assertIn("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228):Lerp(Color3.fromRGB(255, 228, 176), math.clamp((scale - 1) * 1.6, 0, 0.55))", fn)
        self.assertIn("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)", fn)
        self.assertIn("impactTint.Brightness = impactBase.Brightness", fn)
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)", look)
if __name__ == "__main__":
    unittest.main()
