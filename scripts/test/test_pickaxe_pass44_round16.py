"""Pass 44 round 16: MiningService.nodeState refuses a non-table lastHit map.

New in pass 44: a truthy non-table s.lastHit survived the nil check and was indexed.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function nodeState(model)"):code.index("local function rememberLook")]
        guard = 'if type(s.lastHit) ~= "table" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if type(s) ~= \"table\" then"), fn.index(guard))


if __name__ == "__main__":
    unittest.main()
