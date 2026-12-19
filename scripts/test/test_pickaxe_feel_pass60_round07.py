"""Pickaxe feel pass 60 round 07: the whole slash lifts a touch higher (TEST ONLY)."""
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


class PickaxeFeelPass60Round07Test(unittest.TestCase):
    def test_round_07_slash_rise(self) -> None:
        j = code(JUICE)
        self.assertIn("PickaxeJuice.FEEL_PASS_60 = 60", j)
        self.assertIn("slashRise = 0.03,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "center = center + Vector3.new(0, slashHitLift, 0)",
            "local slashRise = math.clamp(finiteNumber(CONFIG.slashRise, 0.03), 0, 0.12)",
            "center = center + Vector3.new(0, slashRise, 0)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("center = center + Vector3.new(0, slashHitLift, 0)"), slash.index("local slashRise = math.clamp(finiteNumber(CONFIG.slashRise, 0.03), 0, 0.12)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
