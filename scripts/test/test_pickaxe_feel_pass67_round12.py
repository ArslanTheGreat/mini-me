"""Pickaxe feel pass 67 round 12: slash bow stage boost and ready print (TEST ONLY)."""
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


class PickaxeFeelPass67Round12Test(unittest.TestCase):
    def test_round_12_slash_bow_stage(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBowStage = 0.15,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashBowStage = math.clamp(finiteNumber(CONFIG.slashBowStage, 0.15), 0, 0.5)",
            "bowWhite = math.clamp(bowWhite * (1 + (if stage >= 2 then slashBowStage else 0)), 0, 0.2)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local bowWhite = math.clamp(finiteNumber(CONFIG.slashBowWhite, 0.03), 0, 0.2)"), slash.index("local slashBowStage = math.clamp(finiteNumber(CONFIG.slashBowStage, 0.15), 0, 0.5)"))
        self.assertLess(slash.index("bowWhite = math.clamp(bowWhite * (1 + (if stage >= 2 then slashBowStage else 0)), 0, 0.2)"), slash.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), bendBand * bowWhite)"))
        self.assertIn('print("[Juice] feel pass 67 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
