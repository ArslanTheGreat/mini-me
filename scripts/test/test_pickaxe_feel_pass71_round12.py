"""Pickaxe feel pass 71 round 12: stage 3 thick cap and print (TEST ONLY)."""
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


class PickaxeFeelPass71Round12Test(unittest.TestCase):
    def test_round_12_break_thick_stage(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakThickStage = 0.12,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakThickStage = math.clamp(finiteNumber(CONFIG.slashBreakThickStage, 0.12), 0, 0.3)",
            "if stage >= 3 then",
            "breakThick = math.min(breakThick, breakThickStage)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("breakThick = math.min(breakThick, math.clamp(finiteNumber(CONFIG.slashBreakThickMax, 0.14), 0, 0.3))"), slash.index("local breakThickStage = math.clamp(finiteNumber(CONFIG.slashBreakThickStage, 0.12), 0, 0.3)"))
        self.assertLess(slash.index("breakThick = math.min(breakThick, breakThickStage)"), slash.index("thin = thin * (1 + breakThick)"))
        self.assertIn('print("[Juice] feel pass 71 ready:', c)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
