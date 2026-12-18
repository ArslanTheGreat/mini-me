"""Pickaxe feel pass 55 round 10: shockwave ring staggers after flash and scales for ore (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass55Round10Test(unittest.TestCase):
    def test_round_10_impact_ring_delay(self) -> None:
        self.assertIn("impactRingDelay = 0.03,", code(JUICE))
        ring = code(CLIENT)
        ring = ring[ring.index("local function impactRing(at: Vector3, colour: Color3, oreHit: boolean)"):ring.index("local function onImpact(at, _tier, hitColour, breaking)")]
        for s in (
            "local delay = tonumber(CONFIG.impactRingDelay) or 0.03",
            "if oreHit then",
            "local oreScale = tonumber(CONFIG.oreImpactRingScale) or 1.15",
            "size = size * oreScale",
            "task.delay(delay, show)",
            "TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)",
        ):
            self.assertIn(s, ring)
        self.assertLess(ring.index("local delay = tonumber(CONFIG.impactRingDelay) or 0.03"), ring.index("task.delay(delay, show)"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
