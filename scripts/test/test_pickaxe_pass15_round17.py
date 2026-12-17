"""Pass 15 round 17: MineLifeClient.swingGap sanitizes a bad HIT_INTERVAL fallback."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round17Test(unittest.TestCase):
    def test_swing_gap_sanitizes_hit_interval_fallback(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function swingGap(): number"):code.index("local function swing()")]
        self.assertIn("local fallback = tonumber(PickaxeTiers.HIT_INTERVAL)", fn)
        guard = "if not fallback or fallback ~= fallback or fallback <= 0 or fallback == math.huge then"
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index("return PickaxeTiers.HIT_INTERVAL or 0.66")]
        self.assertIn("return 0.66", block)
        self.assertIn("return PickaxeTiers.HIT_INTERVAL or 0.66", fn)
        self.assertLess(fn.index("if type(gap) == \"number\" and gap > 0 then"), fn.index("local fallback"))
        self.assertLess(fn.index(guard), fn.index("return PickaxeTiers.HIT_INTERVAL or 0.66"))


if __name__ == "__main__":
    unittest.main()
