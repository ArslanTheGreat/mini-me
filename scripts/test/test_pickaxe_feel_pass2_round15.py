"""Pickaxe feel pass 2 round 15: spark cone biases with the swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round15SparkBias(unittest.TestCase):
    def test_spark_direction_uses_stage_bias_and_up(self):
        c = code(CLIENT)
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        # Pickaxe pass 43 updated the sparks stage read to a guarded stageChar (source commit e9478e41).
        self.assertIn("stageChar:GetAttribute(\"HG_ImpactStage\") or stageChar:GetAttribute(\"HG_ComboStage\")", sp)
        self.assertIn("local feel = Juice.stageFeel(stage)", sp)
        self.assertIn("local bias = math.clamp(finiteNumber(feel and feel.sparkBias, 0), -1, 1)", sp)
        self.assertIn("local up = math.clamp(finiteNumber(feel and feel.sparkUp, 1), 0.5, 1.5)", sp)
        self.assertIn("dir = (dir + Vector3.new(bias * 0.55, (up - 1) * 0.8, 0)).Unit", sp)
        self.assertLess(sp.index("local bias ="), sp.index("for i = 1, count do"))
if __name__ == "__main__":
    unittest.main()
