"""Pickaxe feel pass 102 round 12: juice release clears swing timing, touch, mouse and tier lock on put away (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass102Round12Test(unittest.TestCase):
    def test_round_12_release_clean(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        r = block(j, "local function releaseTool()", "local toolDestroyConns")
        for line in ("state.nextSlash = 0", "state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastComboPhase = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "clearMouseMemory()", "state.tierEpoch = (state.tierEpoch or 0) + 1", "state.impactTier = nil", "state.tierKey = nil", "state.tool = nil"):
            self.assertIn(line, r)
        self.assertLess(r.index("clearLook()"), r.index("state.tierEpoch = (state.tierEpoch or 0) + 1"))
        self.assertIn("unwrapPanelOpen()", r)
        cl = block(j, "local function clearLook()", "for seam, conns in pairs(seamStageConns)")
        for line in ("state.swingSlashDone = false", "state.lastSwingFrame = nil", "state.lastComboPhase = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "state.touchDragging = false", "clearMouseMemory()"):
            self.assertIn(line, cl)
        parity(self)
if __name__ == "__main__":
    unittest.main()
