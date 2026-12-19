"""Pass 47 round 07: PickaxeJuice.swingFeel refuses a non-table or empty STAGE_SWING before counting it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only(JUICE.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.swingFeel(stage): any"):code.index("function PickaxeJuice.hitHot")]
        guard = 'if type(PickaxeJuice.STAGE_SWING) ~= "table" or #PickaxeJuice.STAGE_SWING < 1 then'
        read = "n = math.clamp(math.floor(n), 1, #PickaxeJuice.STAGE_SWING)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
