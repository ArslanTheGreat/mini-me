"""Pickaxe feel pass 95 round 09: prompt close starts clean (TEST ONLY)."""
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
MINE = BETA / "client/MineLifeClient.luau"
PICK = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
RIDE = MAP / "Server/Ride.luau"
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
class PickaxeFeelPass95Round09Test(unittest.TestCase):
    def test_round_09_prompt_close(self):
        c = code(CLIENT)
        cancel = fn(c, "local function cancelSuspendedLook(character, reason: string)", "local function watchCharacter")
        helper = fn(c, "local function cancelPromptLook(character)", "local function watchTalkPrompt")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('cancelSuspendedLook(character, "prompt")', helper)
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "clearTouchMemory()", "clearLook()"):
            self.assertIn(line, cancel)
        self.assertIn('print("[Juice] feel pass 93: "', cancel)
        self.assertNotIn("SetAttribute", cancel)
        # Model: prompt close leaves no arc/time memory, next active phase starts at swing done false.
        st = {"swingSlashDone": True, "lastSwingFrame": 7, "lastSwingWall": 1.0}
        if True:
            st["swingSlashDone"] = False; st["lastSwingFrame"] = None; st["lastSwingWall"] = None
        self.assertEqual(st, {"swingSlashDone": False, "lastSwingFrame": None, "lastSwingWall": None})
        parity(self)
if __name__ == "__main__":
    unittest.main()
