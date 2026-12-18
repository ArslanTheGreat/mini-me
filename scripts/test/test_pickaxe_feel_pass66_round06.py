"""Pickaxe feel pass 66 round 06: first seam chip near opaque start (TEST ONLY)."""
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


class PickaxeFeelPass66Round06Test(unittest.TestCase):
    def test_round_06_chip_alpha(self) -> None:
        j = code(JUICE)
        self.assertIn("firstSeamChipAlpha = 0.06,", j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipAlpha = math.clamp(finiteNumber(CONFIG.firstSeamChipAlpha, 0.06), 0, 0.5)",
            "part.Transparency = chipAlpha",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipAlpha = math.clamp(finiteNumber(CONFIG.firstSeamChipAlpha, 0.06), 0, 0.5)"), fn.index("part.Transparency = chipAlpha"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
