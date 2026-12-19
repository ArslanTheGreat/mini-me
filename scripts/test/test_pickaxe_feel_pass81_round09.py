"""Pickaxe feel pass 81 round 09: Juice state keeps swing timing memory for frames, impact and slash (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass81Round09Test(unittest.TestCase):
    def test_round_09_state_timing_fields(self):
        c = code(CLIENT)
        st = fn(c, "local state = {", "local function close(list)")
        self.assertIn("lastSwingWall = nil,", st)
        self.assertIn("impactFrame = nil,", st)
        self.assertIn("slashFrame = nil,", st)
        self.assertLess(st.index("lastComboPhase = nil,"), st.index("lastSwingWall = nil,"))
        self.assertLess(st.index("lastSwingWall = nil,"), st.index("impactFrame = nil,"))
        self.assertLess(st.index("impactFrame = nil,"), st.index("slashFrame = nil,"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
