"""Pickaxe feel pass 67 round 10: slash tail draw (TEST ONLY)."""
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


class PickaxeFeelPass67Round10Test(unittest.TestCase):
    def test_round_10_slash_tail_draw(self) -> None:
        j = code(JUICE)
        self.assertIn("slashTailDraw = 0.04,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local tailDraw = math.clamp(finiteNumber(CONFIG.slashTailDraw, 0.04), 0, 0.15)",
            "arc.CFrame = arc.CFrame - radial * ((1 - t) * tailDraw)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + radial * (lead * leadReach)"), slash.index("local tailDraw = math.clamp(finiteNumber(CONFIG.slashTailDraw, 0.04), 0, 0.15)"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame - radial * ((1 - t) * tailDraw)"), slash.index("local tailLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
