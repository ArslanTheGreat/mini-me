"""Pickaxe feel pass 72 round 07: slash bright white core (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
class PickaxeFeelPass72Round07Test(unittest.TestCase):
    def test_round_07_slash_white_core(self) -> None:
        j = code(JUICE)
        self.assertIn("slashWhiteCore = 0.55,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashWhiteCore = math.clamp(finiteNumber(CONFIG.slashWhiteCore, 0.55), 0, 0.9)",
            "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 255, 255), coreBand * slashWhiteCore)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), coreBand * coreWhite)"), sl.index("local slashWhiteCore = math.clamp(finiteNumber(CONFIG.slashWhiteCore, 0.55), 0, 0.9)"))
        self.assertLess(sl.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 255, 255), coreBand * slashWhiteCore)"), sl.index("local bowWhite"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
