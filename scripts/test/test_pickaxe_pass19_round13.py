"""Pass 19 round 13: PickaxeJuiceClient.slash sanitizes its span, radius, length, thickness and depth."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round13Test(unittest.TestCase):
    def test_slash_sanitizes_shape_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function slash(at: Vector3, colour: Color3)"):code.index("local function sparks(at: Vector3, colour: Color3)")]
        lines = [
            "local function cfgNum(value, fallback)",
            "local slashSpanDeg = cfgNum(CONFIG.slashSpanDeg, 120)",
            "local slashRadius = math.max(0.1, cfgNum(CONFIG.slashRadius, 2.0))",
            "local slashLength = math.max(0.05, cfgNum(CONFIG.slashLength, 0.74))",
            "local slashThickness = math.max(0.01, cfgNum(CONFIG.slashThickness, 0.16))",
            "local slashDepth = math.max(0.01, cfgNum(CONFIG.slashDepth, 0.12))",
            "local span = math.rad(slashSpanDeg)",
            "local radius = slashRadius * feel.radiusScale",
            "local length = slashLength * feel.lengthScale",
            "local thickness = slashThickness * feel.thicknessScale",
            "arc.Size = Vector3.new(length * scaleFrom, thin * scaleFrom, slashDepth * scaleFrom)",
            "local baseSize = Vector3.new(length, thin, slashDepth)",
        ]
        for line in lines:
            self.assertIn(line, fn)
        self.assertLess(fn.index(lines[0]), fn.index(lines[6]))


if __name__ == "__main__":
    unittest.main()
