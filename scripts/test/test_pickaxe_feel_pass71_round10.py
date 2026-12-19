"""Pickaxe feel pass 71 round 10: cap stage slash side (TEST ONLY)."""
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


class PickaxeFeelPass71Round10Test(unittest.TestCase):
    def test_round_10_swing_side_cap(self) -> None:
        j = code(JUICE)
        self.assertIn("swingSlashSideCap = 0.38,", j)
        c = code(CLIENT)
        fn = c[c.index("local function pickaxeHeadPoint"):]
        for s in (
            "local swingSideCap = math.clamp(finiteNumber(CONFIG.swingSlashSideCap, 0.38), 0.1, 0.6)",
            "swingSide = math.min(swingSide, swingSideCap)",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("swingSide = swingSide + (if stage >= 2 then swingSideStage else 0)"), fn.index("local swingSideCap = math.clamp(finiteNumber(CONFIG.swingSlashSideCap, 0.38), 0.1, 0.6)"))
        self.assertLess(fn.index("swingSide = math.min(swingSide, swingSideCap)"), fn.index("point = point + cf.RightVector * (side * swingSide)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
