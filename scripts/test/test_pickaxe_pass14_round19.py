"""Pass 14 round 19: MineLifeClient swingGap rejects an infinite or NaN tier gap."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round19Test(unittest.TestCase):
    def test_swing_gap_rejects_non_finite_tier_gap(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingGap(): number"):code.index("local function swing()")]
        self.assertIn("local gap = record and record.gap", fn)
        guard = "if type(gap) == \"number\" and (gap == math.huge or gap == -math.huge or gap ~= gap) then"
        self.assertIn(guard, fn)
        self.assertIn("gap = nil", fn[fn.index(guard):])
        self.assertLess(fn.index("local gap = record and record.gap"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if type(gap) == \"number\" and gap > 0 then"))


if __name__ == "__main__":
    unittest.main()
