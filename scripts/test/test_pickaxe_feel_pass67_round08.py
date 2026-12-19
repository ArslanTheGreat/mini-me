"""Pickaxe feel pass 67 round 08: slash bowed centre soft guard (TEST ONLY)."""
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


class PickaxeFeelPass67Round08Test(unittest.TestCase):
    def test_round_08_slash_bow_soft(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBowSoft = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local bowSoft = math.clamp(finiteNumber(CONFIG.slashBowSoft, 0.03), 0, 0.15)",
            "arc.Color = arc.Color:Lerp(safeColour, bendBand * bowSoft)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(hotColour, bendBand * bowHeat)"), slash.index("local bowSoft = math.clamp(finiteNumber(CONFIG.slashBowSoft, 0.03), 0, 0.15)"))
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(safeColour, bendBand * bowSoft)"), slash.index("local crestGlint"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
