"""Pickaxe feel pass 57 round 08: the leading slash tip burns hotter than the rest of the arc (TEST ONLY)."""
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


class PickaxeFeelPass57Round08Test(unittest.TestCase):
    def test_round_08_slash_lead_heat(self) -> None:
        j = code(JUICE)
        self.assertIn("slashLeadHeat = 0.14,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function impactStar")]
        for s in (
            "local leadHeat = math.clamp(finiteNumber(CONFIG.slashLeadHeat, 0.14), 0, 0.4)",
            "arc.Color = arc.Color:Lerp(hotColour, lead * leadHeat)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Color = safeColour:Lerp(hotColour, math.clamp(hotMix * segmentMix, 0, 0.95))"), slash.index("local leadHeat"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
