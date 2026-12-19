"""Pickaxe feel pass 67 round 07: slash crescent tangent turn (TEST ONLY)."""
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


class PickaxeFeelPass67Round07Test(unittest.TestCase):
    def test_round_07_slash_crescent_turn(self) -> None:
        j = code(JUICE)
        self.assertIn("slashCrescentTurn = 8,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashCrescentTurn = math.clamp(finiteNumber(CONFIG.slashCrescentTurn, 8), 0, 20)",
            "arc.CFrame = arc.CFrame * CFrame.Angles(0, math.rad(slashCrescentTurn * math.cos(math.pi * t)), 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y, arc.Size.Z * (1 + math.sin(math.pi * t) * slashCrescentBelly))"), slash.index("local slashCrescentTurn = math.clamp(finiteNumber(CONFIG.slashCrescentTurn, 8), 0, 20)"))
        self.assertLess(slash.index("arc.CFrame = arc.CFrame * CFrame.Angles(0, math.rad(slashCrescentTurn * math.cos(math.pi * t)), 0)"), slash.index("local tailLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
