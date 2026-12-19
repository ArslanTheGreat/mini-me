"""Pickaxe feel pass 101 round 09: old delayed juice sound callbacks stay dead with sound epoch and tool parent guards (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass101Round09Test(unittest.TestCase):
    def test_round_09_juice_guards(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        h = nblock(j, "local function hitSound")
        self.assertEqual(h.count("soundEpoch ~= hitSoundEpoch"), 3)
        self.assertEqual(h.count("(state.tierEpoch or 0) ~= soundTierEpoch or tierKeyInHand() ~= soundTierKey"), 3)
        self.assertIn("local hitSoundEpoch = soundEpoch", h)
        self.assertIn("local soundTierEpoch = state.tierEpoch or 0", h)
        st = block(j, "local SOUND_PITCH_MAX", "watchSoundGui = function(target)")
        self.assertIn("soundEpoch += 1", st)
        self.assertIn("sound:Stop()", st)
        self.assertIn("sound:Destroy()", st)
        parity(self)
if __name__ == "__main__":
    unittest.main()
