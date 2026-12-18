"""Pass 47 round 17: Pickaxe.tierFor refuses a missing tier record before reading its key."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICKAXE = ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass47Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only(PICKAXE.read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.tierFor(pick)"):code.index("function Pickaxe.cooldown(tier)")]
        guard = 'if type(PickaxeTiers.forPick(n)) ~= "table" then'
        read = "return PickaxeTiers.forPick(n).key"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
