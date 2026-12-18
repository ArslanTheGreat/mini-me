"""Pass 44 round 7: PickaxeLadder.clipFor refuses a bad CLIP_SECONDS value.

New in pass 44: clipFor returned PickaxeLadder.CLIP_SECONDS raw, so a non-number,
NaN, zero or infinite clip length reached callers.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeLadder.clipFor(_pick: number): number"):code.index("function PickaxeLadder.prices()")]
        read = "local clip = PickaxeLadder.CLIP_SECONDS"
        guard = 'if type(clip) ~= "number" or clip ~= clip or clip <= 0 or math.abs(clip) == math.huge then'
        fallback = "return 20 / 30"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(fallback, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(fallback))


if __name__ == "__main__":
    unittest.main()
