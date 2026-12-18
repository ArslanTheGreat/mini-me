"""Pickaxe feel pass 62 round 12: slash lead tip reads brighter on dark rock (TEST ONLY)."""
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


class PickaxeFeelPass62Round12Test(unittest.TestCase):
    def test_round_12_slash_lead_white(self) -> None:
        j = code(JUICE)
        self.assertIn("slashLeadWhite = 0.05,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local leadWhite = math.clamp(finiteNumber(CONFIG.slashLeadWhite, 0.05), 0, 0.2)",
            "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), lead * leadWhite)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(hotColour, lead * leadHeat)"), slash.index("local leadWhite = math.clamp(finiteNumber(CONFIG.slashLeadWhite, 0.05), 0, 0.2)"))
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), lead * leadWhite)"), slash.index("local tailHeat = math.clamp(finiteNumber(CONFIG.slashTailHeat, 0.07), 0, 0.2)"))
        self.assertIn('print("[Juice] feel pass 62 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
