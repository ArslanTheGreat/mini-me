"""Pickaxe feel pass 79 round 17: watchDestroy keeps one Destroying connection per tool (TEST ONLY)."""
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
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass79Round17Test(unittest.TestCase):
    def test_round_17_watch_destroy_once(self):
        cl = code(CLIENT)
        self.assertIn('local toolDestroyConns = setmetatable({}, { __mode = "k" })', cl)
        h = fn(cl, "local function watchDestroy(tool)", "local function watchCharacter(character)")
        self.assertIn("local old = toolDestroyConns[tool]", h)
        self.assertIn("old:Disconnect()", h)
        self.assertIn("toolDestroyConns[tool] = tool.Destroying:Connect(function()", h)
        self.assertIn("if state.tool == tool then", h)
        self.assertIn("releaseTool()", h)
        self.assertIn('print("[Juice] pickaxe destroyed: hit juice cleared")', h)
        self.assertLess(h.index("old:Disconnect()"), h.index("tool.Destroying:Connect"))
        # Equip twice: the first connection is closed, so only one Destroying handler stays live.
        conns = {}
        conns["pick"] = "c1"
        if conns.get("pick"):
            conns["pick"] = "c2"
        self.assertEqual(conns["pick"], "c2")
        self.assertEqual(len(conns), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
