"""Pickaxe feel pass 67 round 02: first seam chip wide flake (TEST ONLY)."""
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


class PickaxeFeelPass67Round02Test(unittest.TestCase):
    def test_round_02_chip_wide(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipWide = 1.25,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipWide = math.clamp(finiteNumber(CONFIG.firstSeamChipWide, 1.25), 1, 1.8)",
            "local chipFlake = Vector3.new(chipDims.X * chipWide, chipDims.Y, chipDims.Z * chipFlat)",
            "part.Size = chipFlake",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipWide = math.clamp(finiteNumber(CONFIG.firstSeamChipWide, 1.25), 1, 1.8)"), fn.index("local chipFlake = Vector3.new(chipDims.X * chipWide, chipDims.Y, chipDims.Z * chipFlat)"))
        self.assertLess(fn.index("local chipFlake = Vector3.new(chipDims.X * chipWide, chipDims.Y, chipDims.Z * chipFlat)"), fn.index("part.CFrame = CFrame.new(at + Vector3.new(0, chipLift, 0))"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
