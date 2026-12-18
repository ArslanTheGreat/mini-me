"""Pickaxe feel pass 65 round 12: impact dust tier hint (TEST ONLY)."""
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


class PickaxeFeelPass65Round12Test(unittest.TestCase):
    def test_round_12_impact_dust_tier_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("impactDustTierTint = 0.03,", j)
        c = code(CLIENT)
        dust = c[c.index("local function impactDust"):c.index("local function impactCrack")]
        for s in (
            "local dustTierTint = math.clamp(finiteNumber(CONFIG.impactDustTierTint, 0.03), 0, 0.2)",
            "safeColour = safeColour:Lerp(profileNow().glow, dustTierTint)",
        ):
            self.assertIn(s, dust)
        self.assertLess(dust.index("safeColour = safeColour:Lerp(dustColour, dustCalm)"), dust.index("local dustTierTint = math.clamp(finiteNumber(CONFIG.impactDustTierTint, 0.03), 0, 0.2)"))
        self.assertLess(dust.index("safeColour = safeColour:Lerp(profileNow().glow, dustTierTint)"), dust.index("for i = 1, count do"))
        self.assertIn('print("[Juice] feel pass 65 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
