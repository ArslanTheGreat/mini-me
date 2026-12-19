"""Pickaxe feel pass 72 round 09: slash vertical span (TEST ONLY)."""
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
class PickaxeFeelPass72Round09Test(unittest.TestCase):
    def test_round_09_slash_vertical_span(self) -> None:
        j = code(JUICE)
        self.assertIn("slashVerticalSpan = 0.92,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashVerticalSpan = math.clamp(finiteNumber(CONFIG.slashVerticalSpan, 0.92), 0.6, 1.0)",
            "if slashVertical >= 0.5 then",
            "span = span * slashVerticalSpan",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("span = math.max(span, math.rad(slashSpanDeg) * spanFloor)"), sl.index("local slashVerticalSpan = math.clamp(finiteNumber(CONFIG.slashVerticalSpan, 0.92), 0.6, 1.0)"))
        self.assertLess(sl.index("span = span * slashVerticalSpan"), sl.index("local tiltDeg"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
