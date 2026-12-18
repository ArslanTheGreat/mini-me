"""Pickaxe feel pass 59 round 11: sparks lift a little before they drop so they arc instead of sliding down (TEST ONLY)."""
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


class PickaxeFeelPass59Round11Test(unittest.TestCase):
    def test_round_11_spark_lift(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("sparkLift = 0.08,", j)
        c = code(CLIENT)
        sparks = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        for s in (
            "endPos = endPos + Vector3.new(0, -sparkFall, 0)",
            "local sparkLift = math.clamp(finiteNumber(CONFIG.sparkLift, 0.08), 0, 0.3)",
            "endPos = endPos + Vector3.new(0, sparkLift, 0)",
        ):
            self.assertIn(s, sparks)
        self.assertLess(sparks.index("endPos = endPos + Vector3.new(0, -sparkFall, 0)"), sparks.index("local sparkLift = math.clamp(finiteNumber(CONFIG.sparkLift, 0.08), 0, 0.3)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
