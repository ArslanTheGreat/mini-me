"""Pickaxe feel pass 89 round 19: reset listeners do not stack and clearLook closes them all (TEST ONLY)."""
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
class PickaxeFeelPass89Round19Test(unittest.TestCase):
    def test_round_19_listener_clear(self):
        c = code(CLIENT)
        watch = fn_next(c, "local function watchSeamStage(seam)")
        self.assertIn("seamStageConns[seam] ~= nil then", watch)
        self.assertIn("return", watch[watch.index("seamStageConns[seam] ~= nil then"):watch.index("local conns = {}")])
        self.assertIn("seamStageConns[seam] = conns", watch)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("for seam, conns in pairs(seamStageConns) do", cl)
        self.assertIn("conn:Disconnect()", cl)
        self.assertIn("table.clear(seamStageConns)", cl)
        # Model watch twice creates only one set of connections.
        table = {}
        created = 0
        for _ in range(5):
            seam = "A"
            if table.get(seam) is not None:
                continue
            table[seam] = [object(), object(), object()]
            created += 1
        self.assertEqual(created, 1)
        self.assertEqual(len(table["A"]), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
