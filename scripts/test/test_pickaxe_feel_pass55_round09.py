"""Pickaxe feel pass 55 round 09: hit impact draws a pooled shockwave ring (TEST ONLY)."""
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


class PickaxeFeelPass55Round09Test(unittest.TestCase):
    def test_round_09_impact_ring_pool(self) -> None:
        j = code(JUICE)
        for s in (
            "impactRing = true,",
            "impactRingSeconds = 0.20,",
            "impactRingSize = 1.5,",
            "impactRingDelay = 0.03,",
            "impactRingColour = Color3.fromRGB(255, 238, 196),",
            "oreImpactRingScale = 1.15,",
            "oreImpactRingWarm = 0.25,",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        for s in (
            'ring.Name = "HG_HitRing"',
            "ring.Shape = Enum.PartType.Cylinder",
            "local function impactRing(at: Vector3, colour: Color3, oreHit: boolean)",
            'runFx("impact ring", impactRing, at, colour, oreHit)',
            "rings = {}",
            'if type(hitPool.rings) ~= "table" then',
            "for _, slot in ipairs(p.rings or {}) do",
        ):
            self.assertIn(s, c)
        impact = c[c.index("local function onImpact(at, _tier, hitColour, breaking)"):c.index("local function bindTool(tool)")]
        self.assertIn('local oreHit = _tier == "ore"', impact)
        self.assertLess(impact.index('runFx("dust", impactDust, at, colour)'), impact.index('runFx("impact ring", impactRing, at, colour, oreHit)'))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
