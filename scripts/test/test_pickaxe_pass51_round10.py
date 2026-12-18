"""Pass 51 round 10: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        start = code.index("function Mining.gradeName(grade: number): string")
        end = code.index("function Mining.coreRoll(roll: number): boolean")
        fn = code[start:end]
        index_line = "local index = math.clamp(math.floor(n), 1, #names)"
        guard = 'if type(names[index]) ~= "string" then'
        reset = 'names[index] = "I"'
        read = "return names[math.clamp(math.floor(n), 1, #names)]"
        for s in (index_line, guard, reset, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(index_line), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(reset, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
