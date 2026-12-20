"""Pickaxe feel pass 85 round 19: pass 85 scope, parity, protected files and no listener leaks (TEST ONLY)."""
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
class PickaxeFeelPass85Round19Test(unittest.TestCase):
    def test_round_19_scope(self):
        parity(self)
        cj = code(CLIENT)
        self.assertNotIn("SetAttribute", cj)
        self.assertNotIn("R15", cj)
        self.assertNotIn(".Transform", cj)
        self.assertIn("local PANEL_OPEN_HOOKS =", cj)
        self.assertIn("local panelHookRecords = {}", cj)
        self.assertIn("local function unwrapPanelOpen(): number", cj)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "01b6d2cc65608536")
        self.assertIn("watchPanelOpen()", fn(cj, "local function bindTool(tool)", "local function releaseTool()"))
        self.assertIn("unwrapPanelOpen()", fn(cj, "local function releaseTool()", "local function watchDestroy(tool)"))
        self.assertNotIn("HG_closePanels", cj[cj.index("local function watchPanelOpen()"):cj.index("local function clearLook()")])
if __name__ == "__main__":
    unittest.main()
