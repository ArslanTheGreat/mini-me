"""Pass 47 round 04: PickaxeJuice.profile refuses a non-table or empty ORDER before counting it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only(JUICE.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.profile(pick): any"):code.index("function PickaxeJuice.windowFrames()")]
        guard = 'if type(PickaxeJuice.ORDER) ~= "table" or #PickaxeJuice.ORDER < 1 then'
        read = "n = math.clamp(math.floor(n), 1, #PickaxeJuice.ORDER)"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return PickaxeJuice.PROFILES.wood", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
