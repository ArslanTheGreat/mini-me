"""Pickaxe feel pass 58 round 06: the slash core warms toward the hot colour as it lingers (TEST ONLY)."""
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


class PickaxeFeelPass58Round06Test(unittest.TestCase):
    def test_round_06_slash_core_heat(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_58 = 58", j)
        self.assertIn("slashCoreHeat = 0.10,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local coreHeat = math.clamp(finiteNumber(CONFIG.slashCoreHeat, 0.10), 0, 0.35)",
            "arc.Color = arc.Color:Lerp(hotColour, coreBand * coreHeat)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local leadHeat = math.clamp(finiteNumber(CONFIG.slashLeadHeat, 0.14), 0, 0.4)"), slash.index("local coreHeat = math.clamp(finiteNumber(CONFIG.slashCoreHeat, 0.10), 0, 0.35)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
