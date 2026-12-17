"""Pickaxe feel pass 2 round 18: slash pops from a slightly larger scale and shrinks while fading (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round18SlashPop(unittest.TestCase):
    def test_slash_spawns_scaled_and_tweens_size_back(self):
        j = code(JUICE)
        self.assertIn("slashScaleFrom = 1.12,", j)
        c = code(CLIENT)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        self.assertIn("local scaleFrom = math.clamp(finiteNumber(CONFIG.slashScaleFrom, 1.12), 1, 1.4)", sl)
        self.assertIn("arc.Size = Vector3.new(length * scaleFrom, thin * scaleFrom, CONFIG.slashDepth * scaleFrom)", sl)
        self.assertIn("local baseSize = Vector3.new(length, thin, CONFIG.slashDepth)", sl)
        self.assertIn("Size = baseSize,", sl)
        self.assertIn("arc.Size = Vector3.new(CONFIG.slashLength, CONFIG.slashThickness, CONFIG.slashDepth)", sl)
        self.assertGreaterEqual(c.count("arc.Size = Vector3.new(CONFIG.slashLength, CONFIG.slashThickness, CONFIG.slashDepth)"), 2)
        look = c[c.index("local function clearLook()"):c.index("local function pickNow()")]
        self.assertIn("arc.Size = Vector3.new(CONFIG.slashLength, CONFIG.slashThickness, CONFIG.slashDepth)", look)
if __name__ == "__main__":
    unittest.main()
