"""Pass 25 round 3: PickaxeLadder.metaFor refuses a non-string borrow."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeLadder.metaFor(borrow: string)'):code.index('function PickaxeLadder.speedFor(pick: number): number')]
        lines = [
        'if type(borrow) ~= "string" then',
        'return nil',
        'return PickaxeLadder.OWNED_META[borrow]',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
