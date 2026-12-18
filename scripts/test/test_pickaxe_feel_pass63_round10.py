"""Pickaxe feel pass 63 round 10: slash tail reads on dark rock (TEST ONLY)."""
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


class PickaxeFeelPass63Round10Test(unittest.TestCase):
    def test_round_10_slash_tail_white(self) -> None:
        j = code(JUICE)
        self.assertIn("slashTailWhite = 0.04,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local tailWhite = math.clamp(finiteNumber(CONFIG.slashTailWhite, 0.04), 0, 0.2)",
            "arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), (1 - t) * tailWhite)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(hotColour, (1 - t) * tailHeat)"), slash.index("local tailWhite = math.clamp(finiteNumber(CONFIG.slashTailWhite, 0.04), 0, 0.2)"))
        self.assertLess(slash.index("arc.Color = arc.Color:Lerp(Color3.fromRGB(255, 248, 232), (1 - t) * tailWhite)"), slash.index("arc.Transparency = 0.08"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
