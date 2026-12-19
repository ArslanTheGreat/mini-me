"""Pass 44 round 17: MiningService.onPrompt refuses a non-table Config.picks.

New in pass 44: pass 336 used Config.picks[need] with no type guard; a non-table
Config.picks errored in the tier refusal message.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass44Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt(player, model, quiet)"):code.index("local function seamModels()")]
        read = "local picks = Config.picks"
        guard = "if type(picks) ~= 'table' then"
        use = "local picked = picks[need]"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn(use, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(use))


if __name__ == "__main__":
    unittest.main()
