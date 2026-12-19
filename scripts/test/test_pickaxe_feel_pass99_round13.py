"""Pickaxe feel pass 99 round 13: delayed layer sound checks tool parent before playing (TEST ONLY)."""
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
class PickaxeFeelPass99Round13Test(unittest.TestCase):
    def test_round_13_layer_guard(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        h = nblock(j, "local function hitSound")
        i = h.index("task.delay(layerDelay")
        layer = h[i:h.index("if Juice.on(\"soundTail\")", i)]
        self.assertIn('if state.tool == nil or typeof(state.tool) ~= "Instance" or state.tool.Parent ~= layerCharacter then', layer)
        self.assertLess(layer.index("state.tool.Parent ~= layerCharacter"), layer.index("local layerSounds = ensureHitSounds"))
        self.assertLess(layer.index("soundEpoch ~= hitSoundEpoch"), layer.index("state.tool.Parent ~= layerCharacter"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
