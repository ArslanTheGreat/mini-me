"""Pickaxe feel pass 67 round 09: slash lead reach (TEST ONLY)."""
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


class PickaxeFeelPass67Round09Test(unittest.TestCase):
    def test_round_09_slash_lead_reach(self) -> None:
        j = code(JUICE)
        self.assertIn("slashLeadReach = 0.06,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local leadReach = math.clamp(finiteNumber(CONFIG.slashLeadReach, 0.06), 0, 0.2)",
            "arc.CFrame = arc.CFrame + radial * (lead * leadReach)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = arc.CFrame * CFrame.Angles(0, math.rad(slashCrescentTurn * math.cos(math.pi * t)), 0)"), slash.index("local leadReach = math.clamp(finiteNumber(CONFIG.slashLeadReach, 0.06), 0, 0.2)"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame + radial * (lead * leadReach)"), slash.index("local tailLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
