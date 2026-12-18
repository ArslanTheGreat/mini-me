"""Pickaxe feel pass 66 round 10: slash crescent belly (TEST ONLY)."""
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


class PickaxeFeelPass66Round10Test(unittest.TestCase):
    def test_round_10_slash_crescent_belly(self) -> None:
        j = code(JUICE)
        self.assertIn("slashCrescentBelly = 0.06,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local slashCrescentBelly = math.clamp(finiteNumber(CONFIG.slashCrescentBelly, 0.06), 0, 0.25)",
            "arc.Size = Vector3.new(arc.Size.X, arc.Size.Y, arc.Size.Z * (1 + math.sin(math.pi * t) * slashCrescentBelly))",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("arc.CFrame = arc.CFrame - look * (math.sin(math.pi * t) * slashCrescentBow)"), slash.index("local slashCrescentBelly = math.clamp(finiteNumber(CONFIG.slashCrescentBelly, 0.06), 0, 0.25)"))
        self.assertLess(slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y, arc.Size.Z * (1 + math.sin(math.pi * t) * slashCrescentBelly))"), slash.index("local tailLift"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
