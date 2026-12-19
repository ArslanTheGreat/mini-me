"""Pickaxe feel pass 71 round 01: span floor only from stage 2 (TEST ONLY)."""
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


class PickaxeFeelPass71Round01Test(unittest.TestCase):
    def test_round_01_span_floor_stage(self) -> None:
        j = code(JUICE)
        self.assertIn("slashSpanFloorStage = 2,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local spanFloorStage = math.clamp(math.floor(finiteNumber(CONFIG.slashSpanFloorStage, 2)), 1, 3)",
            "if stage < spanFloorStage then",
            "spanFloor = 0",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local spanFloor = math.clamp(finiteNumber(CONFIG.slashSpanFloor, 0.94), 0.7, 1.0)"), slash.index("local spanFloorStage = math.clamp(math.floor(finiteNumber(CONFIG.slashSpanFloorStage, 2)), 1, 3)"))
        self.assertLess(slash.index("spanFloor = 0"), slash.index("span = math.max(span, math.rad(slashSpanDeg) * spanFloor)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
