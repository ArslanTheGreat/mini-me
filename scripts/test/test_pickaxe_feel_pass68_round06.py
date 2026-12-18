"""Pickaxe feel pass 68 round 06: chip dark hint cap (TEST ONLY)."""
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


class PickaxeFeelPass68Round06Test(unittest.TestCase):
    def test_round_06_chip_dark_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipDarkCap = 0.06,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "darkHint = math.min(darkHint, math.clamp(finiteNumber(CONFIG.firstSeamChipDarkCap, 0.06), 0, 0.2))",
            "chipColour = chipColour:Lerp(profileNow().glow, darkHint)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local darkHint = math.clamp(finiteNumber(CONFIG.firstSeamChipDarkHint, 0.05), 0, 0.2)"), fn.index("darkHint = math.min(darkHint, math.clamp(finiteNumber(CONFIG.firstSeamChipDarkCap, 0.06), 0, 0.2))"))
        self.assertLess(fn.index("darkHint = math.min(darkHint, math.clamp(finiteNumber(CONFIG.firstSeamChipDarkCap, 0.06), 0, 0.2))"), fn.index("chipColour = chipColour:Lerp(profileNow().glow, darkHint)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
