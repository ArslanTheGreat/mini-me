"""Pass 21 round 17: PhysicalMining.toolOf treats a non-finite BETA_Pick as pick 1."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round17Test(unittest.TestCase):
    def test_tool_of_non_finite_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function toolOf(player: Player)"):code.index("local function voiceHost(seam: Instance?)")]
        kind = 'if type(pick) ~= "number" then'
        guard = "if pick ~= pick or math.abs(pick) == math.huge then"
        index = "local index = math.clamp(math.floor(pick), 1, #TOOL)"
        for line in (kind, guard, index):
            self.assertIn(line, fn)
        self.assertLess(fn.index(kind), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(index))
        self.assertIn("pick = 1", fn[fn.index(kind):fn.index(guard)])
        self.assertIn("pick = 1", fn[fn.index(guard):fn.index(index)])

if __name__ == "__main__":
    unittest.main()
