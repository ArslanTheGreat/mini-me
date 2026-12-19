"""Pass 43 round 15: PickaxeTiers.forPick refuses a non-table tier list.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeTiers.forPick(pick): any'):code.index('function PickaxeTiers.byKey(key): any')]
        lines = [
        'if type(PickaxeTiers.tiers) ~= "table" then',
        'return nil',
        'local best = PickaxeTiers.tiers[1]',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
