"""Pass 46 round 17: PhysicalMining.refuse refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function refuse(player: Player, why: string): boolean"):code.index("local oreFolderCache = nil")]
        guard = 'if typeof(player) ~= "Instance" then'
        read = 'player:SetAttribute("HG_LastRefusal", why)'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return false", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
