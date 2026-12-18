"""Pickaxe feel pass 66 round 01: first seam chip replaces hide (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass66Round01Test(unittest.TestCase):
    def test_round_01_first_seam_chip(self) -> None:
        j = code(JUICE)
        for s in ("firstSeamChipSeconds = 0.18,", "firstSeamChipSize = 0.19,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "if count < needHits then",
            "local firstSeconds = math.clamp(finiteNumber(CONFIG.firstSeamChipSeconds, 0.18), 0.08, 0.4)",
            "local firstSize = math.clamp(finiteNumber(CONFIG.firstSeamChipSize, 0.19), 0.08, 0.6)",
            "local chipColour = if typeof(CONFIG.weakSpotColour) == \"Color3\" then CONFIG.weakSpotColour else Color3.fromRGB(255, 250, 224)",
            "local chipDims = Vector3.new(firstSize, firstSize, firstSize)",
            "part.Size = chipDims",
            "part.CFrame = CFrame.new(at",
            "part.Color = chipColour",
            "TweenInfo.new(chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)",
            "task.delay(chipSeconds + chipPad, function()",
            "part.Transparency = 1",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("if count < needHits then"), fn.index("local firstSeconds = math.clamp(finiteNumber(CONFIG.firstSeamChipSeconds, 0.18), 0.08, 0.4)"))
        self.assertLess(fn.index("local firstSeconds = math.clamp(finiteNumber(CONFIG.firstSeamChipSeconds, 0.18), 0.08, 0.4)"), fn.index("if type(CONFIG.weakSpotSeconds)"))
        self.assertLess(fn.index("local chipDims = Vector3.new(firstSize, firstSize, firstSize)"), fn.index("part.CFrame = CFrame.new(at + Vector3.new(0, chipLift, 0))"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
