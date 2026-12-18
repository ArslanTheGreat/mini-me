"""Pass 52 round 04: PickaxeJuice.feelSummary refuses a non-number FEEL_PASS."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.feelSummary"):code.index("function PickaxeJuice.profile")]
        local = "local feelPass = PickaxeJuice.FEEL_PASS"
        guard = 'if type(feelPass) ~= "number" or feelPass ~= feelPass or math.abs(feelPass) == math.huge then'
        reset = "PickaxeJuice.FEEL_PASS = feelPass"
        use = "PickaxeJuice.FEEL_PASS,"
        for s in (local, guard, reset, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(local), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
