"""Pickaxe feel pass 56 round 10: the crack grows on and reads warmer on ore (TEST ONLY)."""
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


class PickaxeFeelPass56Round10Test(unittest.TestCase):
    def test_round_10_crack_grow_and_ore_read(self) -> None:
        j = code(JUICE)
        for s in (
            "impactCrackDelay = 0.02,",
            "impactCrackGrowFrom = 0.35,",
            "oreImpactCrackScale = 1.15,",
            "oreImpactCrackWarm = 0.30,",
        ):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function impactCrack"):c.index("local function impactRing")]
        for s in (
            "local growFrom = tonumber(CONFIG.impactCrackGrowFrom) or 0.35",
            "growFrom = math.clamp(growFrom, 0.1, 1)",
            "local delay = tonumber(CONFIG.impactCrackDelay) or 0.02",
            "Size = Vector3.new(length * growFrom, width, 0.02)",
            "Size = Vector3.new(length, width * 0.5, 0.02)",
            "local oreScale = tonumber(CONFIG.oreImpactCrackScale) or 1.15",
            "local oreWarm = tonumber(CONFIG.oreImpactCrackWarm) or 0.30",
            "crackColour = crackColour:Lerp(Color3.fromRGB(255, 214, 120), math.clamp(oreWarm, 0, 1))",
            "task.delay(delay, show)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local delay = tonumber(CONFIG.impactCrackDelay) or 0.02"), fn.index("Size = Vector3.new(length * growFrom, width, 0.02)"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
