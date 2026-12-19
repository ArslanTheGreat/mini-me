"""Pickaxe feel pass 78 round 13: player leaving clears tool and hit look (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass78Round13Test(unittest.TestCase):
    def test_round_13_player_removing(self):
        cl = code(CLIENT)
        blk = cl[cl.index("Players.PlayerRemoving:Connect(function(leaving)"):]
        blk = blk[:blk.index("\nend)") + 4]
        self.assertIn("if leaving == player then", blk)
        self.assertIn("releaseTool()", blk)
        self.assertIn("state.character = nil", blk)
        self.assertIn("clearLook()", blk)
        self.assertIn("close(state.remoteConnections)", blk)
        self.assertLess(blk.index("releaseTool()"), blk.index("close(state.remoteConnections)"))
        self.assertLess(blk.index("clearLook()"), blk.index("close(state.remoteConnections)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
