"""Pass 31 round 13: PickaxeClip.sampleR6Keys angle refuses non-number key angle values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        start = code.index("local function sampleR6Keys(keys, time: number)")
        end = code.index("function PickaxeClip.sampleR6", start)
        fn = code[start:end]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("value = 0", fn)
        read = "local n = tonumber(value)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
