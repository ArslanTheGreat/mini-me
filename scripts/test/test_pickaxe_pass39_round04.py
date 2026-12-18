"""Pass 39 round 4: MineLife.swingGap refuses a non-number BETA_Pick.

New in pass 39: NaN/infinite BETA_Pick was already rejected after tonumber; a raw table or boolean still errored inside tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        rest = code[code.index("local function swingGap"):]
        fn = rest[:rest.find("\nlocal function ", 10)]
        raw = 'local rawPick = player:GetAttribute("BETA_Pick")'
        guard = 'if type(rawPick) ~= "number" and type(rawPick) ~= "string" then'
        read = "pick = tonumber(rawPick) or 1"
        for line in (raw, guard, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertNotIn('tonumber(player:GetAttribute("BETA_Pick"))', fn)


if __name__ == "__main__":
    unittest.main()
