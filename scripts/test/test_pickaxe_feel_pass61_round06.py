"""Pickaxe feel pass 61 round 06: the slash core mixes a touch toward white (TEST ONLY)."""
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


class PickaxeFeelPass61Round06Test(unittest.TestCase):
    def test_round_06_slash_core_white(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_61 = 61", j)
        self.assertIn("slashCoreWhite = 0.05,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.Color = arc.Color:Lerp(hotColour, coreBand * coreHeat)",
            "local coreWhite = math.clamp(finiteNumber(CONFIG.slashCoreWhite, 0.05), 0, 0.2)",
            "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), coreBand * coreWhite)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(hotColour, coreBand * coreHeat)"), slash.index("local coreWhite = math.clamp(finiteNumber(CONFIG.slashCoreWhite, 0.05), 0, 0.2)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
