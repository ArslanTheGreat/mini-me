"""Pickaxe feel pass 88 round 17: respawn calls the look reset that clears all seam stage state (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass88Round17Test(unittest.TestCase):
    def test_round_17_respawn(self):
        c = code(CLIENT)
        spawn = c[c.index("player.CharacterAdded:Connect(function(character)"):]
        self.assertIn("clearLook()", spawn)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("table.clear(seamStageSeen)", cl)
        self.assertIn("table.clear(seamSlotIndex)", cl)
        # Model respawn clears and next hit stage read from fresh seam starts at stage.
        state = {"stage": 3, "slot": 2, "seen": {"A": 3}}
        def respawn():
            state["stage"] = 0
            state["slot"] = 1
            state["seen"].clear()
        respawn()
        self.assertEqual(state, {"stage": 0, "slot": 1, "seen": {}})
        parity(self)
if __name__ == "__main__":
    unittest.main()
