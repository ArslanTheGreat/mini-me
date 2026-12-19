"""Pickaxe feel pass 67 round 06: first seam chip spin on fade (TEST ONLY)."""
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


class PickaxeFeelPass67Round06Test(unittest.TestCase):
    def test_round_06_chip_spin(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipSpin = 45,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipSpin = math.clamp(finiteNumber(CONFIG.firstSeamChipSpin, 45), 0, 90)",
            "CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipSpin)),",
            "Size = Vector3.new(firstSize * chipGrow, firstSize * chipGrow, firstSize * chipGrow),",
            "Transparency = 1,",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipSpin = math.clamp(finiteNumber(CONFIG.firstSeamChipSpin, 45), 0, 90)"), fn.index("slot.tween = TweenService:Create(part, TweenInfo.new(chipSeconds"))
        self.assertLess(fn.index("part.Transparency = chipAlpha"), fn.index("CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipSpin)),"))
        self.assertLess(fn.index("CFrame = part.CFrame * CFrame.Angles(0, 0, math.rad(chipSpin)),"), fn.index("Transparency = 1,"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
