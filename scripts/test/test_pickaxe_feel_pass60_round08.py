"""Pickaxe feel pass 60 round 08: the trailing slash tail carries a little heat (TEST ONLY)."""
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


class PickaxeFeelPass60Round08Test(unittest.TestCase):
    def test_round_08_slash_tail_heat(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_60 = 60", j)
        self.assertIn("slashTailHeat = 0.07,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "arc.Color = arc.Color:Lerp(hotColour, lead * leadHeat)",
            "local tailHeat = math.clamp(finiteNumber(CONFIG.slashTailHeat, 0.07), 0, 0.2)",
            "arc.Color = arc.Color:Lerp(hotColour, (1 - t) * tailHeat)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(hotColour, lead * leadHeat)"), slash.index("local tailHeat = math.clamp(finiteNumber(CONFIG.slashTailHeat, 0.07), 0, 0.2)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
