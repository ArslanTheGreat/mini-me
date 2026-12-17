"""Pass 21 round 13: PickaxeJuiceClient critical text uses a safe criticalColour."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round13Test(unittest.TestCase):
    def test_critical_colour_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        helper = "local function criticalColour(): Color3"
        check = 'if typeof(CONFIG.criticalColour) == "Color3" then'
        fallback = "return Color3.fromRGB(255, 214, 120)"
        for line in (helper, check, fallback):
            self.assertIn(line, code)
        self.assertLess(code.index(helper), code.index("local function floatNumber("))
        self.assertIn("label.TextColor3 = if critical then criticalColour() else Color3.fromRGB(246, 240, 230)", code)
        self.assertIn("banner.TextColor3 = criticalColour()", code)
        self.assertNotIn("label.TextColor3 = if critical then CONFIG.criticalColour", code)
        self.assertNotIn("banner.TextColor3 = CONFIG.criticalColour", code)

if __name__ == "__main__":
    unittest.main()
