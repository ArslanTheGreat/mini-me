"""Pickaxe feel pass 57 round 11: rock chips drop toward the floor as they fly out (TEST ONLY)."""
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


class PickaxeFeelPass57Round11Test(unittest.TestCase):
    def test_round_11_chip_fall(self) -> None:
        j = code(JUICE)
        self.assertIn("chipFall = 0.24,", j)
        c = code(CLIENT)
        chips = c[c.index("local function chips"):c.index("local function impactCrack")]
        for s in (
            "local chipFall = math.clamp(finiteNumber(CONFIG.chipFall, 0.24), 0, 0.8)",
            "away = Vector3.new(away.X, away.Y - chipFall, away.Z)",
        ):
            self.assertIn(s, chips)
        self.assertLess(chips.index("local away = Vector3.new(math.random(-10, 10) / 10, math.random(2, 10) / 10, math.random(-10, 10) / 10)"), chips.index("local chipFall"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
