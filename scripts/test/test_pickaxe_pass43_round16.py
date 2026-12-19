"""Pass 43 round 16: PickaxeLadder.meshFor refuses a non-table OWNED_MESHES.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeLadder.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeLadder.meshFor(key: string): number?'):code.index('function PickaxeLadder.metaFor(borrow: string)')]
        lines = [
        'local row = PickaxeLadder.byKey(key)',
        'if type(PickaxeLadder.OWNED_MESHES) ~= "table" then',
        'return nil',
        'return row and PickaxeLadder.OWNED_MESHES[row.borrow] or nil',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
