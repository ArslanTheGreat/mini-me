"""Pickaxe feel pass 69 round 04: caps break white (TEST ONLY)."""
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


class PickaxeFeelPass69Round04Test(unittest.TestCase):
    def test_round_04_slash_break_white_max(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakWhiteMax = 0.035,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakWhiteMax = math.clamp(finiteNumber(CONFIG.slashBreakWhiteMax, 0.035), 0, 0.15)",
            "breakWhite = math.min(breakWhite, breakWhiteMax)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local breakWhite = math.clamp(finiteNumber(CONFIG.slashBreakWhite, 0.03), 0, 0.15)"), slash.index("local breakWhiteMax = math.clamp(finiteNumber(CONFIG.slashBreakWhiteMax, 0.035), 0, 0.15)"))
        self.assertLess(slash.index("breakWhite = math.min(breakWhite, breakWhiteMax)"), slash.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), bendBand * breakWhite)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
