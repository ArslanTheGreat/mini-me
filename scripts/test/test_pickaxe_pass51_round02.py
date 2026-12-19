"""Pass 51 round 02: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        start = code.index("PickaxeTiers.tiers = {}")
        end = code.index("PickaxeTiers.TARGET_STUDS")
        fn = code[start:end]
        guard = 'if type(row) ~= "table" then'
        skip = "continue"
        read = "local borrow = row.borrow"
        for s in (guard, skip, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(skip, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
