"""Pickaxe feel pass 1 round 15: impact frame rate cap and base tint restore (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round15ImpactFrameRate(unittest.TestCase):
    def test_impact_frame_caps_per_second_and_restores_base_values(self) -> None:
        c = code(CLIENT)
        top = c[c.index("local gui = Instance.new(\"ScreenGui\")"):c.index("local function fxFolder")]
        self.assertIn("local impactBase = {", top)
        self.assertIn("Brightness = impactTint.Brightness,", top)
        self.assertIn("Contrast = impactTint.Contrast,", top)
        self.assertIn("Saturation = impactTint.Saturation,", top)
        self.assertIn("local impactTimes = {}", top)
        end = c.index("local function shake")
        fn = c[c.index("local function impactFrameFlash"):end]
        self.assertIn("local clockNow = os.clock()", fn)
        self.assertIn("if clockNow - stamp < 1 then", fn)
        self.assertIn("local maxPerSecond = tonumber(CONFIG.impactFrameMaxPerSecond) or 3", fn)
        self.assertIn("if #impactTimes >= maxPerSecond then", fn)
        self.assertIn("table.insert(impactTimes, clockNow)", fn)
        self.assertIn("impactTint.Brightness = impactBase.Brightness", fn)
        self.assertIn("impactTint.Contrast = impactBase.Contrast", fn)
        self.assertIn("impactTint.Saturation = impactBase.Saturation", fn)
        self.assertIn("impactTint.Enabled = false", fn)
        self.assertLess(fn.index("table.insert(impactTimes, clockNow)"), fn.index("state.impactToken += 1"))
        self.assertLess(fn.index("TweenInfo.new("), fn.index("impactTint.Brightness = impactBase.Brightness"))


if __name__ == "__main__":
    unittest.main()
