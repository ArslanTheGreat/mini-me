"""Pickaxe feel pass 73 round 08: vertical slash lift (TEST ONLY)."""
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
class PickaxeFeelPass73Round08Test(unittest.TestCase):
    def test_round_08_slash_vertical_lift(self) -> None:
        j = code(JUICE)
        self.assertIn("slashVerticalLift = 0.06,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashVerticalLift = math.clamp(finiteNumber(CONFIG.slashVerticalLift, 0.06), 0, 0.3)",
            "center = center + Vector3.new(0, slashVerticalLift, 0)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("center = center + right * slashVerticalRight"), sl.index("center = center + Vector3.new(0, slashVerticalLift, 0)"))
        self.assertLess(sl.index("center = center + Vector3.new(0, slashVerticalLift, 0)"), sl.index("local slashClearance"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
