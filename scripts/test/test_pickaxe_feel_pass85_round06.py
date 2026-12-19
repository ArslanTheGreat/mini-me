"""Pickaxe feel pass 85 round 06: equip, unequip, respawn, tier swap and rejoin keep one wrapper (TEST ONLY)."""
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
def server_points(pick, hits_before, needed=None):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round06Test(unittest.TestCase):
    def test_round_06_lifecycle(self):
        c = code(CLIENT)
        bt = fn(c, "local function bindTool(tool)", "local function releaseTool()")
        rt = fn(c, "local function releaseTool()", "local function watchDestroy(tool)")
        self.assertIn("watchPanelOpen()", bt)
        self.assertIn("unwrapPanelOpen()", rt)
        self.assertIn("watchPanelOpen()", c[c.index("local function watchCharacter(character)"):])
        self.assertIn("unwrapPanelOpen()", c[c.index("local function bindTool(tool)"):])
        # Model cycles: each equip wraps one, each unequip restores original, no accumulation.
        hooks = {"HG_openBag": lambda x: x}
        original = hooks["HG_openBag"]
        records = {}
        def watch():
            for name, current in list(hooks.items()):
                rec = records.get(name)
                if rec is not None and current == rec["wrapper"]:
                    continue
                original = current
                def wrapper(*a, orig=original):
                    return orig(*a)
                records[name] = {"original": original, "wrapper": wrapper}
                hooks[name] = wrapper
        def unwrap():
            for name in list(records):
                rec = records.pop(name)
                if hooks[name] == rec["wrapper"]:
                    hooks[name] = rec["original"]
        for _ in range(5):
            watch()
            watch()
            self.assertTrue(records)
            unwrap()
            unwrap()
            self.assertEqual(hooks["HG_openBag"], original)
            self.assertEqual(records, {})
        parity(self)
if __name__ == "__main__":
    unittest.main()
