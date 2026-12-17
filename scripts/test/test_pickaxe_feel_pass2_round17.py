"""Pickaxe feel pass 2 round 17: sparks use wave offsets and varied sizes (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round17SparkWave(unittest.TestCase):
    def test_wave_offset_and_size_jitter(self):
        j = code(JUICE)
        self.assertIn("sparkWave = 0.10,", j)
        self.assertIn("sparkSizeJitter = 0.35,", j)
        c = code(CLIENT)
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        self.assertIn("local waveAmp = math.clamp(finiteNumber(CONFIG.sparkWave, 0.10), 0, 0.35)", sp)
        self.assertIn("local sizeJitter = math.clamp(finiteNumber(CONFIG.sparkSizeJitter, 0.35), 0, 0.8)", sp)
        self.assertIn("local wave = ((i % 3) - 1) * waveAmp", sp)
        self.assertIn("local scale = 1 + sizeJitter * ((((i * 37) % 11) / 10) - 0.5)", sp)
        self.assertIn("spark.Size = Vector3.new(0.07 * scale, 0.07 * scale, 0.42 * scale)", sp)
        self.assertIn("CFrame.lookAt(at + dir * (0.15 + math.abs(wave)), at + dir * (0.65 + math.abs(wave)))", sp)
        scales = [1 + 0.35 * ((((i * 37) % 11) / 10) - 0.5) for i in range(1, 13)]
        self.assertGreaterEqual(max(scales), 1.15)
        self.assertLessEqual(min(scales), 0.85)
if __name__ == "__main__":
    unittest.main()
