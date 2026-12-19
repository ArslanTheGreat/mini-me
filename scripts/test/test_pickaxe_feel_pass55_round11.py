"""Pickaxe feel pass 55 round 11: dust puffs lift higher (TEST ONLY)."""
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


class PickaxeFeelPass55Round11Test(unittest.TestCase):
    def test_round_11_dust_lift(self) -> None:
        self.assertIn("dustLift = 0.08,", code(JUICE))
        dust = code(CLIENT)
        dust = dust[dust.index("local function impactDust(at: Vector3, colour: Color3)"):dust.index("local function impactRing(at: Vector3, colour: Color3, oreHit: boolean)")]
        for s in (
            "local dir = Vector3.new(math.cos(spin), 0.6 + (i % 3) * 0.15, math.sin(spin))",
            "local dustLift = tonumber(CONFIG.dustLift) or 0.08",
            "dir = Vector3.new(dir.X, dir.Y + dustLift, dir.Z)",
        ):
            self.assertIn(s, dust)
        self.assertLess(dust.index("local dir = Vector3.new(math.cos(spin), 0.6 + (i % 3) * 0.15, math.sin(spin))"), dust.index("local dustLift = tonumber(CONFIG.dustLift) or 0.08"))
        self.assertLess(dust.index("dir = Vector3.new(dir.X, dir.Y + dustLift, dir.Z)"), dust.index("puff.Size = Vector3.new(size, size, size)"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
