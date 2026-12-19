"""Pass 51 round 20: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        start = code.index("function PickaxeLadder.metaFor(borrow: string)")
        end = code.index("function PickaxeLadder.speedFor(pick: number): number")
        fn = code[start:end]
        guard = 'if type(PickaxeLadder.OWNED_META[borrow]) ~= "table" then'
        read = "return PickaxeLadder.OWNED_META[borrow]"
        for s in (guard, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
