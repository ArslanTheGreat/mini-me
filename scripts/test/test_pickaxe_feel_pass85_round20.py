"""Pickaxe feel pass 85 round 20: pass 85 ready print and panel wrapper pcall contract (TEST ONLY)."""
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
class PickaxeFeelPass85Round20Test(unittest.TestCase):
    def test_round_20_ready(self):
        raw = CLIENT.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Juice] feel pass 85 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Juice] feel pass 84 ready:"), raw.index("[Juice] feel pass 85 ready:"))
        for word in ("one wrapper", "original first", "returns", "errors", "idle", "ore hit"):
            self.assertIn(word, lines[0])
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("table.pack(pcall(original, ...))", wp)
        self.assertIn("error(result[2], 0)", wp)
        self.assertIn("return table.unpack(result, 2, result.n)", wp)
        uw = fn(c, "local function unwrapPanelOpen", "local function clearLook()")
        self.assertIn("if _G[name] == record.wrapper then", uw)
        self.assertIn("_G[name] = record.original", uw)
        self.assertIn("panelHookRecords[name] = nil", uw)
        parity(self)
if __name__ == "__main__":
    unittest.main()
