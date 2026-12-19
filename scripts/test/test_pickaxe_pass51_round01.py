"""Pass 51 round 01: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        start = code.index("PickaxeTiers.tiers = {}")
        end = code.index("PickaxeTiers.TARGET_STUDS")
        fn = code[start:end]
        guard = 'if type(Ladder.rows) ~= "table" then'
        reset = "Ladder.rows = {}"
        loop = "for i, row in ipairs(Ladder.rows) do"
        for s in (guard, reset, loop):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(loop))
        self.assertIn(reset, fn[fn.index(guard):fn.index(loop)])


if __name__ == "__main__":
    unittest.main()
