"""Pickaxe feel pass 85 round 05: repeated watchPanelOpen never stacks a second wrapper (TEST ONLY)."""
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
class PickaxeFeelPass85Round05Test(unittest.TestCase):
    def test_round_05_no_stack(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("local record = panelHookRecords[name]", wp)
        self.assertIn("if record ~= nil and current == record.wrapper then", wp)
        self.assertIn("continue", wp)
        self.assertIn("panelHookRecords[name] = { original = original, wrapper = wrapper }", wp)
        self.assertIn("_G[name] = wrapper", wp)
        # Model: three watches install one wrapper; one open clears once.
        hooks = {"HG_openTools": lambda: "tools"}
        records = {}
        clears = []
        def watch():
            wrapped = 0
            for name, current in list(hooks.items()):
                rec = records.get(name)
                if rec is not None and current == rec["wrapper"]:
                    continue
                if callable(current):
                    original = current
                    def wrapper(orig=original):
                        before = len(clears)
                        result = orig()
                        if len(clears) == before:
                            clears.append(1)
                        return result
                    records[name] = {"original": original, "wrapper": wrapper}
                    hooks[name] = wrapper
                    wrapped += 1
            return wrapped
        self.assertEqual(watch(), 1)
        self.assertEqual(watch(), 0)
        self.assertEqual(watch(), 0)
        self.assertEqual(hooks["HG_openTools"](), "tools")
        self.assertEqual(len(clears), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
