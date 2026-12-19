"""Pickaxe feel pass 72 round 05: slash vertical top to bottom (TEST ONLY)."""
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
class PickaxeFeelPass72Round05Test(unittest.TestCase):
    def test_round_05_slash_vertical(self) -> None:
        j = code(JUICE)
        self.assertIn("slashVertical = 1,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashVertical = math.clamp(finiteNumber(CONFIG.slashVertical, 1), 0, 1)",
            "if slashVertical >= 0.5 then",
            "radial = Vector3.new(math.cos(verticalTheta), math.sin(verticalTheta), 0)",
            "arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08) * CFrame.Angles(0, 0, verticalTheta + math.pi / 2)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("local radial = Vector3.new(math.sin(theta), math.cos(theta), 0)"), sl.index("local slashVertical = math.clamp(finiteNumber(CONFIG.slashVertical, 1), 0, 1)"))
        self.assertLess(sl.index("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08) * CFrame.Angles(0, 0, -theta)"), sl.index("if slashVertical >= 0.5 then"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
