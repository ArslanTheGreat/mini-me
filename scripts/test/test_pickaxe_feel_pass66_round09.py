"""Pickaxe feel pass 66 round 09: slash crescent bow (TEST ONLY)."""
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


class PickaxeFeelPass66Round09Test(unittest.TestCase):
    def test_round_09_slash_crescent_bow(self) -> None:
        j = code(JUICE)
        self.assertIn("slashCrescentBow = 0.05,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashCrescentBow = math.clamp(finiteNumber(CONFIG.slashCrescentBow, 0.05), 0, 0.2)",
            "arc.CFrame = arc.CFrame - look * (math.sin(math.pi * t) * slashCrescentBow)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = basis * CFrame.new(radial.X * radius, radial.Y * radius, -0.08) * CFrame.Angles(0, 0, -theta)"), slash.index("local slashCrescentBow = math.clamp(finiteNumber(CONFIG.slashCrescentBow, 0.05), 0, 0.2)"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame - look * (math.sin(math.pi * t) * slashCrescentBow)"), slash.index("local tailLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
