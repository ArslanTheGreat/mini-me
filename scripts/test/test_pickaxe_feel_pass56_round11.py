"""Pickaxe feel pass 56 round 11: sparks arc and fall instead of flying flat (TEST ONLY)."""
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


class PickaxeFeelPass56Round11Test(unittest.TestCase):
    def test_round_11_spark_fall(self) -> None:
        j = code(JUICE)
        self.assertIn("sparkFall = 0.22,", j)
        c = code(CLIENT)
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "local sparkFall = math.clamp(finiteNumber(CONFIG.sparkFall, 0.22), 0, 0.6)",
            "endPos = endPos + Vector3.new(0, -sparkFall, 0)",
        ):
            self.assertIn(s, sp)
        self.assertLess(sp.index("local reach = Juice.hitStreakReach(streak, finiteNumber(CONFIG.sparkReach, 2.4))"), sp.index("local sparkFall = math.clamp(finiteNumber(CONFIG.sparkFall, 0.22), 0, 0.6)"))
        self.assertLess(sp.index("local sparkFall = math.clamp(finiteNumber(CONFIG.sparkFall, 0.22), 0, 0.6)"), sp.index("local endCF = CFrame.lookAt(endPos, endPos + dir)"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
