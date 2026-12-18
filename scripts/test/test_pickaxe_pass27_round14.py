"""Pass 27 round 14: PickaxeSwing.holdTime ignores a non-finite HG_SwingHold number."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round14Test(unittest.TestCase):
    def test_hold_time_requires_finite_number(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function holdTime(character): number?"):code.index("local camShakeToken = {}")]
        guard = 'if type(hold) == "number" and hold == hold and hold >= 0 and math.abs(hold) ~= math.huge then'
        ret = "return math.min(hold, PickaxeClip.LENGTH)"
        for line in (guard, ret):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(ret))
        self.assertNotIn('if type(hold) == "number" and hold >= 0 then', fn)


if __name__ == "__main__":
    unittest.main()
