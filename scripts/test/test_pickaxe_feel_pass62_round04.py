"""Pickaxe feel pass 62 round 04: ore break dust reads warm (TEST ONLY)."""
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


class PickaxeFeelPass62Round04Test(unittest.TestCase):
    def test_round_04_ore_break_dust_warm(self) -> None:
        j = code(JUICE)
        self.assertIn("oreBreakDustWarm = 0.12,", j)
        c = code(CLIENT)
        self.assertIn("impactOreHit = false,", c[c.index("local state = {"):c.index("shakeToken = 0,")])
        clear = c[c.index("local function clearLook"):c.index("local function onImpact")]
        self.assertIn("state.impactOreHit = false", clear)
        impact = c[c.index("local function onImpact"):c.index("local function bindTool")]
        self.assertIn("state.impactOreHit = oreHit", impact)
        break_block = impact[impact.index("if breaking == true then", impact.index('runFx("impact ring"')):impact.index("state.impactBreaking = false")]
        self.assertIn('runFx("break dust", breakDust, at, colour)', break_block)
        self.assertLess(impact.index("state.impactOreHit = oreHit"), impact.index("if breaking == true then", impact.index('runFx("impact ring"')))
        self.assertIn("state.impactOreHit = false", impact[impact.index("state.impactBreaking = false"):])
        fn = c[c.index("local function breakDust"):c.index("local function breakShade")]
        for s in (
            "if state.impactOreHit == true then",
            "local oreWarm = math.clamp(finiteNumber(CONFIG.oreBreakDustWarm, 0.12), 0, 0.4)",
            "dustColour = dustColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("dustColour = dustColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)"), fn.index("for i = 1, count do"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
