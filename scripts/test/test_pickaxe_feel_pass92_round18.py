"""Pickaxe feel pass 92 round 18: unequip tier swap respawn teleport rejoin clear sounds (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass92Round18Test(unittest.TestCase):
    def test_round_18_cleanup_calls(self):
        c = code(CLIENT)
        cl = fn_next(c, "local function clearLook()")
        self.assertIn("stopHitSounds()", cl)
        self.assertIn("soundEpoch += 1", c)
        rel = fn(c, "local function releaseTool()", "local toolDestroyConns")
        self.assertIn("clearLook()", rel)
        bind = fn(c, "local function bindTool", "local function releaseTool")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bind)
        self.assertIn("clearLook()", bind)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn('humanoid.Died:Connect', ch)
        self.assertIn('"HG_PickSwingReset"', ch)
        self.assertGreaterEqual(ch.count("clearLook()"), 3)
        add = fn(c, "player.CharacterAdded:Connect", "Players.PlayerRemoving:Connect")
        self.assertIn("releaseTool()", add)
        self.assertIn("clearLook()", add)
        leave = c[c.index("Players.PlayerRemoving:Connect"):]
        self.assertLess(leave.index("releaseTool()"), leave.index("state.character = nil"))
        self.assertLess(leave.index("state.character = nil"), leave.index("clearLook()"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
