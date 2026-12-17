"""Pass 17 round 11: MineLifeClient.startStrike normalizes a non-number or infinite swing length."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round11Test(unittest.TestCase):
    def test_swing_length_non_finite_rolls_back(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        start = code[code.index("local function startStrike(stage: number)"):code.index("local function swingGap(): number")]
        old = "if not swingLength or swingLength <= 0 then"
        guard = 'if type(swingLength) ~= "number" or swingLength ~= swingLength or math.abs(swingLength) == math.huge then'
        self.assertIn(old, start)
        self.assertIn(guard, start)
        self.assertLess(start.index(guard), start.index(old))
        block = start[start.index(guard):start.index(old)]
        self.assertIn("swingLength = 0", block)
        after = start[start.index(old):]
        for expected in ("PickaxeClip.patternReset(pattern)", "stopPatternLoop()", 'publishPattern(0, "idle", false)', "nextSwingAt = 0"):
            self.assertIn(expected, after)


if __name__ == "__main__":
    unittest.main()
