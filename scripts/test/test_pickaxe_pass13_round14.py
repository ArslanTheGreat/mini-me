"""Pass 13 round 14: PickaxeClip rejects an infinite stage and next-stage value."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round14Test(unittest.TestCase):
    def test_infinite_stage_and_next_stage_fall_back_to_one(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function normalizeStage(stage): number"):code.index("function PickaxeClip.contactFramesText()")]
        self.assertIn("if n == math.huge or n == -math.huge then", fn)
        self.assertIn("n = 1", fn)
        self.assertLess(fn.index("local n = tonumber(stage)"), fn.index("if n == math.huge or n == -math.huge then"))
        tap = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)")]
        self.assertIn("if raw == math.huge or raw == -math.huge then", tap)
        self.assertIn("raw = 1", tap)
        self.assertLess(tap.index("local raw = tonumber(state.nextStage)"), tap.index("if raw == math.huge or raw == -math.huge then"))


if __name__ == "__main__":
    unittest.main()
