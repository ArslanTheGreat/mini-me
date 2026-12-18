"""Pickaxe feel pass 56 round 09: impact draws a pooled fresh-crack glint (TEST ONLY)."""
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


class PickaxeFeelPass56Round09Test(unittest.TestCase):
    def test_round_09_impact_crack_pool(self) -> None:
        j = code(JUICE)
        for s in (
            "impactCrack = true,",
            "impactCrackSeconds = 0.18,",
            "impactCrackLength = 0.7,",
            "impactCrackWidth = 0.06,",
            "impactCrackColour = Color3.fromRGB(255, 244, 220),",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        for s in (
            'bar.Name = "HG_HitCrack"',
            "local function impactCrack(at: Vector3, colour: Color3, oreHit: boolean)",
            'runFx("impact crack", impactCrack, at, colour, oreHit)',
            "cracks = {}",
            'if type(hitPool.cracks) ~= "table" then',
            "for _, slot in ipairs(p.cracks or {}) do",
            "for _ = 1, 2 do",
        ):
            self.assertIn(s, c)
        impact = c[c.index("local function onImpact(at, _tier, hitColour, breaking)"):c.index("local function bindTool(tool)")]
        self.assertLess(impact.index('runFx("dust", impactDust, at, colour)'), impact.index('runFx("impact crack", impactCrack, at, colour, oreHit)'))
        self.assertLess(impact.index('runFx("impact crack", impactCrack, at, colour, oreHit)'), impact.index('runFx("impact ring", impactRing, at, colour, oreHit)'))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
