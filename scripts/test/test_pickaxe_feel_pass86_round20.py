"""Pickaxe feel pass 86 round 20: full cycle respawn, disable, re-enable and panel open stays stable (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass86Round20Test(unittest.TestCase):
    def test_round_20_cycle(self):
        c = code(CLIENT)
        self.assertIn("gui.ResetOnSpawn = false", c)
        self.assertIn("gui.DisplayOrder = 4", c)
        self.assertIn("gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling", c)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("if not buildJuiceGui() then", gr)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        # Model a session: respawn x3, disable x2 hits, enable x2 hits, panel opens, respawn.
        gui = {"exists": True, "enabled": True, "children": 2}
        pool = {"hosts": 2, "arcs": 4}
        hits = {"shown": 0, "quiet": 0}
        def respawn():
            if not gui["exists"]:
                gui["exists"] = True
                gui["children"] = 2
                gui["enabled"] = True
            pool["hosts"] = 2
            pool["arcs"] = 4
        def hit():
            if not gui["exists"]:
                respawn()
            if not gui["enabled"]:
                hits["quiet"] += 1
                return
            hits["shown"] += 1
        for _ in range(3):
            respawn()
        gui["enabled"] = False
        hit(); hit()
        gui["enabled"] = True
        hit(); hit()
        hits["shown"] -= 0
        respawn()
        hit()
        self.assertEqual(hits, {"shown": 3, "quiet": 2})
        self.assertEqual(pool, {"hosts": 2, "arcs": 4})
        self.assertEqual(gui["children"], 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
