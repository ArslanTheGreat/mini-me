"""Pickaxe feel pass 72 round 08: slash white rim (TEST ONLY)."""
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
class PickaxeFeelPass72Round08Test(unittest.TestCase):
    def test_round_08_slash_white_rim(self) -> None:
        j = code(JUICE)
        self.assertIn("slashWhiteRim = 0.12,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashWhiteRim = math.clamp(finiteNumber(CONFIG.slashWhiteRim, 0.12), 0, 0.4)",
            "rimWhite = math.clamp(rimWhite + slashWhiteRim, 0, 0.6)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("local rimWhite = math.clamp(finiteNumber(CONFIG.slashRimWhite, 0.04), 0, 0.2)"), sl.index("local slashWhiteRim = math.clamp(finiteNumber(CONFIG.slashWhiteRim, 0.12), 0, 0.4)"))
        self.assertLess(sl.index("rimWhite = math.clamp(rimWhite + slashWhiteRim, 0, 0.6)"), sl.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), rim * rimWhite)"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
