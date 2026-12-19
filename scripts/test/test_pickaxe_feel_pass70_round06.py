"""Pickaxe feel pass 70 round 06: cap break stagger (TEST ONLY)."""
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


class PickaxeFeelPass70Round06Test(unittest.TestCase):
    def test_round_06_slash_break_stagger_max(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakStaggerMax = 0.005,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "breakStagger = math.min(breakStagger, math.clamp(finiteNumber(CONFIG.slashBreakStaggerMax, 0.005), 0, 0.02))",
            "stagger = stagger + breakStagger",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("local breakStagger = math.clamp(finiteNumber(CONFIG.slashBreakStagger, 0.004), 0, 0.02)"), slash.index("breakStagger = math.min(breakStagger, math.clamp(finiteNumber(CONFIG.slashBreakStaggerMax, 0.005), 0, 0.02))"))
        self.assertLess(slash.index("breakStagger = math.min(breakStagger, math.clamp(finiteNumber(CONFIG.slashBreakStaggerMax, 0.005), 0, 0.02))"), slash.index("stagger = stagger + breakStagger"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
