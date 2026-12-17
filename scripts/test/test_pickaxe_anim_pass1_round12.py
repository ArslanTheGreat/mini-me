"""Pickaxe feel pass 1 round 12: impact frame whiteout and colour correction (TEST ONLY)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())


class Round12ImpactFrame(unittest.TestCase):
    def test_impact_frame_flashes_and_clears(self) -> None:
        c = code(CLIENT)
        self.assertIn('local Lighting = game:GetService("Lighting")', c)
        top = c[c.index("local gui = Instance.new(\"ScreenGui\")"):c.index("local function fxFolder")]
        self.assertIn('local impactFrame = Instance.new("Frame")', top)
        self.assertIn('impactFrame.Name = "HG_ImpactFrame"', top)
        self.assertIn("impactFrame.Size = UDim2.fromScale(1, 1)", top)
        self.assertIn("impactFrame.BackgroundColor3 = Color3.fromRGB(255, 246, 228)", top)
        self.assertIn("impactFrame.BackgroundTransparency = 1", top)
        self.assertIn("impactFrame.BorderSizePixel = 0", top)
        self.assertIn("impactFrame.Visible = false", top)
        self.assertIn("impactFrame.Active = false", top)
        self.assertIn("impactFrame.Parent = gui", top)
        self.assertIn('local impactTint = Instance.new("ColorCorrectionEffect")', top)
        self.assertIn('impactTint.Name = "HG_ImpactFrameTint"', top)
        self.assertIn("impactTint.Enabled = false", top)
        self.assertIn("impactTint.Parent = Lighting", top)

        st = c[c.index("local state = {"):c.index("local function close(list)")]
        self.assertIn("impactToken = 0,", st)

        end = c.index("local function shake")
        fn = c[c.index("local function impactFrameFlash"):end]
        self.assertIn('if not Juice.on("impactFrames") then', fn)
        self.assertIn("state.impactToken += 1", fn)
        self.assertIn("impactFrame.Visible = true", fn)
        self.assertIn("impactFrame.BackgroundTransparency = 0.12 - Juice.hitStreakGlow(state.hitHeat) * 0.08", fn)
        self.assertIn("impactTint.Brightness = math.clamp(finiteNumber(CONFIG.impactFrameBrightness, 0.08), 0, 0.6)", fn)
        self.assertIn("impactTint.Contrast = math.clamp(finiteNumber(CONFIG.impactFrameContrast, 0.25), 0, 0.8)", fn)
        self.assertIn("impactTint.Saturation = math.clamp(finiteNumber(CONFIG.impactFrameSaturation, -0.25), -0.6, 0.1)", fn)
        self.assertIn("impactTint.Enabled = true", fn)
        self.assertIn("impactFrameSeconds", fn)
        self.assertIn("TweenInfo.new(", fn)
        self.assertIn("Enum.EasingStyle.Quad", fn)
        self.assertIn("{ BackgroundTransparency = 1 }", fn)
        self.assertIn("task.delay(", fn)
        self.assertIn(", function()", fn)
        self.assertIn("if state.impactToken ~= token then", fn)
        self.assertIn("impactFrame.Visible = false", fn)
        self.assertIn("impactTint.Enabled = false", fn)

        on = c[c.index("local function onImpact"):c.index("local function bindTool")]
        sparks_call = re.search(r'\bsparks\(at, colour\)|runFx\("sparks", sparks, at, colour\)', on)
        impact_call = re.search(r'\bimpactFrameFlash\(\)|runFx\("impact frame", impactFrameFlash\)', on)
        self.assertIsNotNone(sparks_call)
        self.assertIsNotNone(impact_call)
        self.assertLess(sparks_call.start(), impact_call.start())
        self.assertNotIn("MeshId", raw(CLIENT))
        self.assertNotIn("MeshPart", raw(CLIENT))


if __name__ == "__main__":
    unittest.main()
