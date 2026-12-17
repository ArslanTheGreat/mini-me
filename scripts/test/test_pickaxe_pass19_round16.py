"""Pass 19 round 16: PickaxeJuiceClient.floatNumber sanitizes its number timing, rise and sizes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round16Test(unittest.TestCase):
    def test_float_number_sanitizes_config(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function floatNumber(at: Vector3, points: number, critical: boolean)"):code.index("local function bannerWidth(): number")]
        lines = [
            "local numberSeconds = tonumber(CONFIG.numberSeconds) or 0.7",
            "if numberSeconds ~= numberSeconds or numberSeconds <= 0 or math.abs(numberSeconds) == math.huge then",
            "local numberRise = tonumber(CONFIG.numberRise) or 2.4",
            "if numberRise ~= numberRise or math.abs(numberRise) == math.huge then",
            "local numberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)",
            "local criticalSize = math.clamp(finiteNumber(CONFIG.criticalSize, 34), 8, 96)",
            "label.TextSize = if critical then criticalSize else numberSize",
            "CFrame = host.CFrame * CFrame.new(0, numberRise, 0),",
            "task.delay(numberSeconds + 0.1, function()",
        ]
        for line in lines:
            self.assertIn(line, fn)
        self.assertNotIn("TweenInfo.new(CONFIG.numberSeconds", fn)
        self.assertNotIn("CONFIG.numberRise", fn[fn.index("local numberRise"):] if False else fn.replace("local numberRise = tonumber(CONFIG.numberRise) or 2.4", ""))
        self.assertNotIn("CONFIG.numberSize", fn.replace("local numberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)", ""))
        self.assertNotIn("CONFIG.criticalSize", fn.replace("local criticalSize = math.clamp(finiteNumber(CONFIG.criticalSize, 34), 8, 96)", ""))


if __name__ == "__main__":
    unittest.main()
