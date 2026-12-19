"""Pass 29 round 7: PickaxeClip.normalizeStage refuses a non-number, non-string stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function normalizeStage(stage): number"):code.index("function PickaxeClip.strike(stage: number)")]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(stage)"))
        self.assertIn("stage = 1", fn[fn.index(guard):fn.index("local n = tonumber(stage)")])


if __name__ == "__main__":
    unittest.main()
