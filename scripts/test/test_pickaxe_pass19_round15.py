"""Pass 19 round 15: PickaxeJuiceClient.impactFrameFlash sanitizes the tint config values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round15Test(unittest.TestCase):
    def test_impact_tint_reads_finite_config_values(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function impactFrameFlash()"):code.index("local function shake(heavy: boolean)")]
        lines = [
            "impactTint.Brightness = math.clamp(finiteNumber(CONFIG.impactFrameBrightness, 0.08), 0, 0.6)",
            "impactTint.Contrast = math.clamp(finiteNumber(CONFIG.impactFrameContrast, 0.25), 0, 0.8)",
            "impactTint.Saturation = math.clamp(finiteNumber(CONFIG.impactFrameSaturation, -0.25), -0.6, 0.1)",
        ]
        for line in lines:
            self.assertIn(line, fn)
        self.assertNotIn("impactTint.Brightness = CONFIG.impactFrameBrightness", fn)
        self.assertNotIn("impactTint.Contrast = CONFIG.impactFrameContrast", fn)
        self.assertNotIn("impactTint.Saturation = CONFIG.impactFrameSaturation", fn)
        self.assertLess(fn.index(lines[0]), fn.index("impactTint.Enabled = true"))


if __name__ == "__main__":
    unittest.main()
