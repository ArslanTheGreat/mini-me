"""Pass 52 round 18: PickaxeLadder.meshFor refuses a non-number mesh id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeLadder.meshFor(key: string): number?'):code.index('function PickaxeLadder.metaFor(borrow: string)')]
        table = 'if type(PickaxeLadder.OWNED_MESHES) ~= "table" then'
        guard = 'if row and type(PickaxeLadder.OWNED_MESHES[row.borrow]) ~= "number" then'
        nil = "return nil"
        ret = "return row and PickaxeLadder.OWNED_MESHES[row.borrow] or nil"
        for s in (table, guard, nil, ret):
            self.assertIn(s, fn)
        self.assertLess(fn.index(table), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
