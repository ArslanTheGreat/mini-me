"""Pickaxe feel pass 67 round 03: first seam chip flat flake depth (TEST ONLY)."""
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


class PickaxeFeelPass67Round03Test(unittest.TestCase):
    def test_round_03_chip_flat(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipFlat = 0.55,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipFlat = math.clamp(finiteNumber(CONFIG.firstSeamChipFlat, 0.55), 0.3, 1)",
            "local chipFlake = Vector3.new(chipDims.X * chipWide, chipDims.Y, chipDims.Z * chipFlat)",
            "part.Size = chipFlake",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipFlat = math.clamp(finiteNumber(CONFIG.firstSeamChipFlat, 0.55), 0.3, 1)"), fn.index("local chipFlake = Vector3.new(chipDims.X * chipWide, chipDims.Y, chipDims.Z * chipFlat)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
