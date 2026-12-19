"""Pass 47 round 05: PickaxeJuice.profile refuses a non-table PROFILES before indexing it."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only(JUICE.read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.profile(pick): any"):code.index("function PickaxeJuice.windowFrames()")]
        guard = 'if type(PickaxeJuice.PROFILES) ~= "table" then'
        read = "return PickaxeJuice.PROFILES[PickaxeJuice.ORDER[n]]"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
