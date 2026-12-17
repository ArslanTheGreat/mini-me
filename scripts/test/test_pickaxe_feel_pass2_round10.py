"""Pickaxe feel pass 2 round 10: slash arc shape follows the three-swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10SlashShape(unittest.TestCase):
    def test_slash_uses_stage_feel_shape(self):
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        self.assertIn("local feel = Juice.stageFeel(stage)", sl)
        self.assertIn("span = span * feel.spanScale", sl)
        self.assertIn("local tiltDeg = if stage == 2 then -25 elseif stage == 3 then 25 else 0", sl)
        self.assertIn("tiltDeg = tiltDeg + feel.extraTilt", sl)
        self.assertIn("local radius = CONFIG.slashRadius * feel.radiusScale", sl)
        self.assertIn("local length = CONFIG.slashLength * feel.lengthScale", sl)
        self.assertIn("local thickness = CONFIG.slashThickness * feel.thicknessScale", sl)
        self.assertIn("arc.Size = Vector3.new(length", sl)
        self.assertIn("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08)", sl)
        self.assertLess(sl.index("local feel = Juice.stageFeel(stage)"), sl.index("local basis = CFrame.lookAt"))
if __name__ == "__main__":
    unittest.main()
