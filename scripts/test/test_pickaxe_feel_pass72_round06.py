"""Pickaxe feel pass 72 round 06: slash white base (TEST ONLY)."""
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
class PickaxeFeelPass72Round06Test(unittest.TestCase):
    def test_round_06_slash_white(self) -> None:
        j = code(JUICE)
        self.assertIn("slashWhite = 0.82,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashWhite = math.clamp(finiteNumber(CONFIG.slashWhite, 0.82), 0, 1)",
            "safeColour = safeColour:Lerp(Color3.fromRGB(255, 255, 255), slashWhite)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("local safeColour = if typeof(colour) == \"Color3\""), sl.index("local slashWhite = math.clamp(finiteNumber(CONFIG.slashWhite, 0.82), 0, 1)"))
        self.assertLess(sl.index("safeColour = safeColour:Lerp(Color3.fromRGB(255, 255, 255), slashWhite)"), sl.index("local feel = Juice.stageFeel(stage)"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
