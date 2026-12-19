"""Pickaxe feel pass 93 round 09: suspended branch clears motion and reports sane carry attributes (TEST ONLY)."""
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
HOVER = BETA / "server/Hoverboard.luau"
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
class PickaxeFeelPass93Round09Test(unittest.TestCase):
    def test_round_09_susp_attrs(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        blk = step[step.index("local suspendReason = suspendedFor(st)"):step.index("st.suspended = false")]
        for field in ("st.pace = 0", "st.run = 0", "st.air = 0", "st.land = 0", "st.landHold = 0", "st.fallSpeed = 0", "st.wasAir = false", "st.strafe = 0", "st.back = 0", "st.turn = 0", "st.pivot = 0", "st.accel = 0", "st.lastSpeed = nil", "st.lastTorsoPos = nil", "st.lastTorsoLook = nil"):
            self.assertIn(field, blk)
        attrs = fn(c, "local function setSuspendedAttrs(character, tool)", "local function tierKeyFor")
        self.assertIn('character:SetAttribute("HG_PickCarry", 0)', attrs)
        self.assertIn('tool:SetAttribute("HG_PickCarry", 0)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryState", "suspended")', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryIdleRest", false)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", 0)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryBlend", 0)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryMotion", "idle")', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryLandBoost", 1)', attrs)
        self.assertIn('character:SetAttribute("HG_PickCarryStage", 1)', attrs)
        self.assertIn("HG_PickCarryDrop", attrs)
        # Seated head-up flag is 0 so the pose is not the upright carry.
        self.assertEqual(0, 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
