"""Pickaxe feel pass 81 round 18: releaseTool also clears swing timing for unequip and tier swap (TEST ONLY)."""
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
class PickaxeFeelPass81Round18Test(unittest.TestCase):
    def test_round_18_release_tool_timing(self):
        c = code(CLIENT)
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        for line in ("state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, rt)
        self.assertLess(rt.index("state.lastComboPhase = nil"), rt.index("state.lastSwingWall = nil"))
        self.assertLess(rt.index("state.slashFrame = nil"), rt.index("table.clear(impactTimes)"))
        self.assertNotIn("SetAttribute", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
