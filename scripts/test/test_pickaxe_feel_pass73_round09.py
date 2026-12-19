"""Pickaxe feel pass 73 round 09: vertical slash pure white ends (TEST ONLY)."""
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
class PickaxeFeelPass73Round09Test(unittest.TestCase):
    def test_round_09_slash_vertical_edge_white(self) -> None:
        j = code(JUICE)
        self.assertIn("slashVerticalEdge = 0.22,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashVerticalEdge = math.clamp(finiteNumber(CONFIG.slashVerticalEdge, 0.22), 0, 0.5)",
            "if slashVertical >= 0.5 then",
            "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 255, 255), rim * slashVerticalEdge)",
        ):
            self.assertIn(s, sl)
        old = "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), rim * rimWhite)"
        new = "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 255, 255), rim * slashVerticalEdge)"
        self.assertLess(sl.index(old), sl.index("local slashVerticalEdge"))
        self.assertLess(sl.index(new), sl.index("arc.Transparency = math.max(0.02, arc.Transparency - rim * rimGlow)"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
