"""Pass 29 round 8: PickaxeClip.sampleR6Keys refuses a non-number, non-string time."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sampleR6Keys(keys, time: number)"):code.index("function PickaxeClip.sampleR6(time: number)")]
        guard = 'if type(time) ~= "number" and type(time) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local t = tonumber(time)"))
        self.assertIn("time = 0", fn[fn.index(guard):fn.index("local t = tonumber(time)")])


if __name__ == "__main__":
    unittest.main()
