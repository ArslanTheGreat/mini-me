"""Pickaxe feel pass 65 round 03: break shade dark tier hint restored (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass65Round03Test(unittest.TestCase):
    def test_round_03_break_shade_dark_hint(self) -> None:
        j = code(JUICE)
        self.assertIn("breakShadeDarkHint = 0.05,", j)
        c = code(CLIENT)
        fn = c[c.index("local function breakShade"):c.index("local function onImpact")]
        for s in (
            "if isDarkTier() then",
            "local darkHint = math.clamp(finiteNumber(CONFIG.breakShadeDarkHint, 0.05), 0, 0.2)",
            "shadeColour = shadeColour:Lerp(profileNow().glow, darkHint)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(Color3.fromRGB(54, 46, 38), shadeCalm)"), fn.index("local darkHint = math.clamp(finiteNumber(CONFIG.breakShadeDarkHint, 0.05), 0, 0.2)"))
        self.assertLess(fn.index("shadeColour = shadeColour:Lerp(profileNow().glow, darkHint)"), fn.index("local oreWarm = math.clamp(finiteNumber(CONFIG.oreBreakShadeWarm, 0.10), 0, 0.3)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
