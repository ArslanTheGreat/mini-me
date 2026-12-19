"""Pickaxe feel pass 67 round 04: first seam chip tilted flake (TEST ONLY)."""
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


class PickaxeFeelPass67Round04Test(unittest.TestCase):
    def test_round_04_chip_tilt(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipTilt = 20,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipTilt = math.clamp(finiteNumber(CONFIG.firstSeamChipTilt, 20), 0, 45)",
            "part.CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipTilt))",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("part.CFrame = CFrame.new(at + Vector3.new(0, chipLift, 0))"), fn.index("part.CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipTilt))"))
        self.assertLess(fn.index("part.CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipTilt))"), fn.index("part.Color = chipColour"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
