"""Pickaxe feel pass 69 round 05: caps break rim (TEST ONLY)."""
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


class PickaxeFeelPass69Round05Test(unittest.TestCase):
    def test_round_05_slash_break_rim_max(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakRimMax = 0.18,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakRimMax = math.clamp(finiteNumber(CONFIG.slashBreakRimMax, 0.18), 0, 0.4)",
            "rimGlow = math.min(rimGlow, breakRimMax)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("rimGlow = math.clamp(rimGlow + breakRim, 0, 0.4)"), slash.index("local breakRimMax = math.clamp(finiteNumber(CONFIG.slashBreakRimMax, 0.18), 0, 0.4)"))
        self.assertLess(slash.index("rimGlow = math.min(rimGlow, breakRimMax)"), slash.index("arc.Transparency = math.max(0.02, arc.Transparency - rim * rimGlow)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
