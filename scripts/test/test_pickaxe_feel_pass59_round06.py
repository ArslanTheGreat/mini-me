"""Pickaxe feel pass 59 round 06: the outer slash rim warms toward the hot colour as it lingers (TEST ONLY)."""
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


class PickaxeFeelPass59Round06Test(unittest.TestCase):
    def test_round_06_slash_rim_heat(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_59 = 59", j)
        self.assertIn("slashRimHeat = 0.08,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local rim = math.abs(t - 0.5) * 2",
            "local rimHeat = math.clamp(finiteNumber(CONFIG.slashRimHeat, 0.08), 0, 0.3)",
            "arc.Color = arc.Color:Lerp(hotColour, rim * rimHeat)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local coreHeat = math.clamp(finiteNumber(CONFIG.slashCoreHeat, 0.10), 0, 0.35)"), slash.index("local rimHeat = math.clamp(finiteNumber(CONFIG.slashRimHeat, 0.08), 0, 0.3)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
