"""Pickaxe feel pass 109 round 09: target 3: Carry reset closes died, removed and unequip watchers, clears swing fields and drops state (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = BETA / "shared/PickaxeTiers.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
CONFIG = BETA / "shared/Config.luau"
PHYSICAL = BETA / "server/PhysicalMining.luau"
HIT = BETA / "shared/PickaxeHit.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS109.md"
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
    jf = s.find("\nfunction ", i + len(start))
    if j < 0 or (jf >= 0 and jf < j):
        j = jf
    return s[i:] if j < 0 else s[i:j]
TOKENS = ["FEEL_PASS_", "printFeel", "feel pass 106 ready:", "feel pass 107 ready:", "feel pass 108 ready:", "feel pass 109 ready:", "[Juice] feel pass", "[Carry] feel pass", "Juice] ready:", "Carry] ready:"]
FAULT_TAGS = ["[Fault]", "[Warn]", "[Error]", "[ERROR]", "[WARN]"]
DIAGS = ["[Juice] hit 1,2,3 at 0.00,0.00,0.00 | blade 1.00 studs from it", "[Juice] Pickaxe in hand: hit juice on", "[Juice] Pickaxe tier: uranium", "[Juice] pickaxe put away: hit juice cleared", "[Juice] feel pass 93: seat cancelled the swing look; next click starts at swing one"]
class PickaxeFeelPass109Round09Test(unittest.TestCase):
    def test_round_09_carry_reset(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_109", ct)
        self.assertIn("FEEL_PASS_109", jt)
        r = block(c, "function PickaxeCarry.reset()", "local function attachInCharacter(character)")
        self.assertIn("dropDiedConn(st)", r)
        for conn in ("st.removedConn:Disconnect()", "st.unequipConn:Disconnect()"):
            self.assertIn(conn, r)
        for nilf in ("st.removedConn = nil", "st.unequipConn = nil", "state = nil"):
            self.assertIn(nilf, r)
        for field in ("st.wasSwinging = false", "st.swapAbort = false", "st.weight = 0", "st.swingLean = 0", "st.swingLift = 0", "st.drop = 0"):
            self.assertIn(field, r)
        self.assertIn("player.PlayerRemoving:Connect(function(leaving)", c)
        leave = block(ct, "player.PlayerRemoving:Connect(function(leaving)", "-- Pickaxe feel pass 99: a join or rejoin load")
        self.assertIn("if leaving == player then", leave)
        self.assertIn("PickaxeCarry.reset()", leave)
        self.assertIn("player.CharacterRemoving:Connect(function()", c)
        doc = txt(DOC)
        self.assertIn("Carry also connects `player.PlayerRemoving` to `PickaxeCarry.reset()`", doc)
        parity(self)
if __name__ == "__main__":
    unittest.main()
