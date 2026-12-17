"""Pickaxe feel pass 1 round 16: spark count, seconds, colour and point are sanitized (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round16SparksSanitize(unittest.TestCase):
    def test_spark_inputs_are_clamped_and_fall_back(self) -> None:
        c = code(CLIENT)
        end = c.index("local function impactFrameFlash") if "local function impactFrameFlash" in c else c.index("local function shake")
        sp = c[c.index("local function sparks"):end]
        self.assertIn('if typeof(at) ~= "Vector3" then', sp)
        self.assertIn("if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z", sp)
        self.assertIn("local count = tonumber(CONFIG.sparkCount) or 12", sp)
        self.assertIn("if count ~= count or math.abs(count) == math.huge then", sp)
        self.assertIn("count = math.clamp(math.floor(count), 1, #made.sparks)", sp)
        self.assertIn("local seconds = tonumber(CONFIG.sparkSeconds) or 0.38", sp)
        self.assertIn("if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then", sp)
        self.assertIn("seconds = 0.38", sp)
        self.assertIn("local safeColour = if typeof(colour) == \"Color3\" then colour else profileNow().glow", sp)
        self.assertIn("spark.Color = safeColour", sp)
        self.assertIn("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)", sp)
        self.assertIn("task.delay(seconds + 0.05, function()", sp)
        self.assertIn("for i = 1, count do", sp)


if __name__ == "__main__":
    unittest.main()
