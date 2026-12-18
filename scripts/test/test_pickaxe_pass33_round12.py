"""Pass 33 round 12: PhysicalMining.looseCore refuses a non-Instance player before reading Character.

New in pass 33: pass 24 rounds 12 and 13 guarded the root; a non-Instance player still errored at player.Character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.looseCore"):code.index("local at = (root :: BasePart).CFrame * CFrame.new(0, -2.4, -5)")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertIn('return false, "no player"', fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("local ch = player.Character"))


if __name__ == "__main__":
    unittest.main()
