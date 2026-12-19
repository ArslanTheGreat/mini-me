"""Pickaxe feel pass 99 round 12: hit sound refuses to start once tool has left the character (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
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
class PickaxeFeelPass99Round12Test(unittest.TestCase):
    def test_round_12_sound_guard(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        h = nblock(j, "local function hitSound")
        guard = 'if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= state.character then'
        self.assertIn(guard, h)
        self.assertLess(h.index(guard), h.index("local root = character"))
        self.assertLess(h.index(guard), h.index("ensureHitSounds(root)"))
        self.assertIn("Pickaxe feel pass 99: no hit sound starts after the pickaxe has left the character", jt)
        parity(self)
if __name__ == "__main__":
    unittest.main()
