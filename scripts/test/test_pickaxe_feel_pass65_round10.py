"""Pickaxe feel pass 65 round 10: impact ring tier hint (TEST ONLY)."""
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


class PickaxeFeelPass65Round10Test(unittest.TestCase):
    def test_round_10_impact_ring_tier_tint(self) -> None:
        j = code(JUICE)
        self.assertIn("impactRingTierTint = 0.04,", j)
        c = code(CLIENT)
        ring = c[c.index("local function impactRing"):c.index("local function weakSpot")]
        for s in (
            "local ringTierTint = math.clamp(finiteNumber(CONFIG.impactRingTierTint, 0.04), 0, 0.2)",
            "ringColour = ringColour:Lerp(profileNow().glow, ringTierTint)",
        ):
            self.assertIn(s, ring)
        self.assertLess(ring.index("ringColour = ringColour:Lerp(Color3.fromRGB(255, 255, 255), ringWhite)"), ring.index("local ringTierTint = math.clamp(finiteNumber(CONFIG.impactRingTierTint, 0.04), 0, 0.2)"))
        self.assertLess(ring.index("ringColour = ringColour:Lerp(profileNow().glow, ringTierTint)"), ring.index("slot.token += 1"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
