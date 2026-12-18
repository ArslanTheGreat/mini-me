"""Pickaxe feel pass 65 round 11: impact crack tier hint (TEST ONLY)."""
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


class PickaxeFeelPass65Round11Test(unittest.TestCase):
    def test_round_11_impact_crack_tier_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("impactCrackTierTint = 0.03,", j)
        c = code(CLIENT)
        crack = c[c.index("local function impactCrack"):c.index("local function impactRing")]
        for s in (
            "local crackTierTint = math.clamp(finiteNumber(CONFIG.impactCrackTierTint, 0.03), 0, 0.2)",
            "crackColour = crackColour:Lerp(profileNow().glow, crackTierTint)",
        ):
            self.assertIn(s, crack)
        self.assertLess(crack.index("crackColour = crackColour:Lerp(Color3.fromRGB(255, 214, 120), math.clamp(oreWarm, 0, 1))"), crack.index("local crackTierTint = math.clamp(finiteNumber(CONFIG.impactCrackTierTint, 0.03), 0, 0.2)"))
        self.assertLess(crack.index("crackColour = crackColour:Lerp(profileNow().glow, crackTierTint)"), crack.index("slot.token += 1"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
