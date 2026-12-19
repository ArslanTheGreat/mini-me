"""Pickaxe feel pass 68 round 01: chip pitch so twist reads struck (TEST ONLY)."""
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


class PickaxeFeelPass68Round01Test(unittest.TestCase):
    def test_round_01_chip_pitch(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipPitch = 12,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipPitch = math.clamp(finiteNumber(CONFIG.firstSeamChipPitch, 12), 0, 30)",
            "part.CFrame = part.CFrame * CFrame.Angles(math.rad(chipPitch), 0, 0)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("part.CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipTilt))"), fn.index("local chipPitch = math.clamp(finiteNumber(CONFIG.firstSeamChipPitch, 12), 0, 30)"))
        self.assertLess(fn.index("part.CFrame = part.CFrame * CFrame.Angles(math.rad(chipPitch), 0, 0)"), fn.index("part.Color = chipColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
