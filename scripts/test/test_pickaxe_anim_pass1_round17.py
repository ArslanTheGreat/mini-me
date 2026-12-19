"""Pickaxe feel pass 1 round 17: slash seconds, colour and point are sanitized (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round17SlashSanitize(unittest.TestCase):
    def test_slash_inputs_are_clamped_and_fall_back(self) -> None:
        c = code(CLIENT)
        end = c.index("local function impactFrameFlash") if "local function impactFrameFlash" in c else c.index("local function shake")
        sl = c[c.index("local function slash"):end]
        self.assertIn('if typeof(at) ~= "Vector3" then', sl)
        self.assertIn("if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z", sl)
        self.assertIn("local seconds = tonumber(CONFIG.slashSeconds) or 1.0", sl)
        self.assertIn("if seconds ~= seconds or seconds <= 0 or math.abs(seconds) == math.huge then", sl)
        self.assertIn("seconds = 1.0", sl)
        self.assertIn("local safeColour = if typeof(colour) == \"Color3\" then colour else profileNow().glow", sl)
        self.assertIn("arc.Color = safeColour", sl)
        self.assertIn("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)", sl)
        self.assertIn("task.delay(seconds + maxDelay + cleanupPad, function()", sl)
        self.assertLess(sl.index("local seconds ="), sl.index("local span = math.rad(slashSpanDeg)"))


if __name__ == "__main__":
    unittest.main()
