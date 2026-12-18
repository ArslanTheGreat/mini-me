"""Pickaxe feel pass 66 round 07: first seam chip gap cap and cleanup (TEST ONLY)."""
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


class PickaxeFeelPass66Round07Test(unittest.TestCase):
    def test_round_07_chip_gap_cap(self) -> None:
        j = code(JUICE)
        for s in ("firstSeamChipPad = 0.05,", "firstSeamChipMaxLife = 0.55,"):
            self.assertIn(s, j)
        c = code(CLIENT)
        fn = c[c.index("local function weakSpot"):c.index("local function breakDust")]
        for s in (
            "local chipPad = math.clamp(finiteNumber(CONFIG.firstSeamChipPad, 0.05), 0, 0.2)",
            "local chipMaxLife = math.clamp(finiteNumber(CONFIG.firstSeamChipMaxLife, 0.55), 0.2, 0.9)",
            "local chipSeconds = math.min(firstSeconds, math.max(0.04, chipMaxLife - chipPad))",
            "slot.tween = TweenService:Create(part, TweenInfo.new(chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {",
            "task.delay(chipSeconds + chipPad, function()",
        ):
            self.assertIn(s, fn)
        self.assertLess(fn.index("local chipMaxLife = math.clamp(finiteNumber(CONFIG.firstSeamChipMaxLife, 0.55), 0.2, 0.9)"), fn.index("local chipSeconds = math.min(firstSeconds, math.max(0.04, chipMaxLife - chipPad))"))
        self.assertLess(fn.index("local chipSeconds = math.min(firstSeconds, math.max(0.04, chipMaxLife - chipPad))"), fn.index("slot.tween = TweenService:Create(part, TweenInfo.new(chipSeconds"))
        self.assertLessEqual(0.55, 0.703 - 0.03)
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
