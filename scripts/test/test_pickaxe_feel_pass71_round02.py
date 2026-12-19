"""Pickaxe feel pass 71 round 02: cap total break stagger (TEST ONLY)."""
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


class PickaxeFeelPass71Round02Test(unittest.TestCase):
    def test_round_02_break_stagger_ceil(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakStaggerCeil = 0.016,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakStaggerCeil = math.clamp(finiteNumber(CONFIG.slashBreakStaggerCeil, 0.016), 0, 0.05)",
            "stagger = math.min(stagger, breakStaggerCeil)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("stagger = stagger + breakStagger"), slash.index("local breakStaggerCeil = math.clamp(finiteNumber(CONFIG.slashBreakStaggerCeil, 0.016), 0, 0.05)"))
        self.assertLess(slash.index("stagger = math.min(stagger, breakStaggerCeil)"), slash.index("local order = if sweep < 0 then count - i else i - 1"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
