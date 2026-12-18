"""Pickaxe feel pass 63 round 08: ore impact dust reads warm (TEST ONLY)."""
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


class PickaxeFeelPass63Round08Test(unittest.TestCase):
    def test_round_08_ore_impact_dust_warm(self) -> None:
        j = code(JUICE)
        self.assertIn("oreImpactDustWarm = 0.08,", j)
        c = code(CLIENT)
        dust = c[c.index("local function impactDust"):c.index("local function impactCrack")]
        for s in (
            "if state.impactOreHit == true then",
            "local oreWarm = math.clamp(finiteNumber(CONFIG.oreImpactDustWarm, 0.08), 0, 0.3)",
            "safeColour = safeColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)",
        ):
            self.assertIn(s, dust)
        self.assertLess(dust.index("local safeColour = if typeof(colour) == \"Color3\" then dustColour:Lerp(colour, 0.2) else dustColour"), dust.index("local oreWarm = math.clamp(finiteNumber(CONFIG.oreImpactDustWarm, 0.08), 0, 0.3)"))
        self.assertLess(dust.index("safeColour = safeColour:Lerp(Color3.fromRGB(255, 214, 120), oreWarm)"), dust.index("for i = 1, count do"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
