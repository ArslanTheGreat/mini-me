"""Pass 43 round 14: PickaxeTiers.byKey refuses a non-table tier list.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeTiers.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function PickaxeTiers.byKey(key): any'):code.index('PickaxeTiers.structures = {')]
        lines = [
        'function PickaxeTiers.byKey(key): any',
        'if type(PickaxeTiers.tiers) ~= "table" then',
        'return nil',
        'for _, tier in ipairs(PickaxeTiers.tiers) do',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
