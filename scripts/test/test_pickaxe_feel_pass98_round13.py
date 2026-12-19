"""Pickaxe feel pass 98 round 13: break sound knock and layer and tail all use locked tier pitch (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS98.md"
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
class PickaxeFeelPass98Round13Test(unittest.TestCase):
    def test_round_13_break_sound(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_98", ct)
        self.assertIn("FEEL_PASS_98", jt)
        h = nblock(j, "local function hitSound")
        self.assertIn("layerPitch = layerPitch * soundTierPitch", h)
        self.assertIn("tailPitch = tailPitch * soundTierPitch", h)
        self.assertIn("breakPitch = breakPitch * soundTierPitch", h)
        self.assertIn("layer.PlaybackSpeed = soundPitch(Juice.pitch() * layerPitch)", h)
        self.assertIn("tail.PlaybackSpeed = soundPitch(Juice.pitch() * tailPitch)", h)
        self.assertIn("knock.PlaybackSpeed = soundPitch(Juice.pitch() * breakPitch)", h)
        self.assertEqual(h.count("(state.tierEpoch or 0) ~= soundTierEpoch"), 3)
        tp = nblock(j, "local function tierPitchFor")
        self.assertIn("row.trailWidth", tp)
        self.assertIn("0.96", tp)
        self.assertIn("1.08", tp)
        parity(self)
if __name__ == "__main__":
    unittest.main()
