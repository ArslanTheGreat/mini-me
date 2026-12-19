"""Pass 51 round 16: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        start = code.index("function Tools.build(id, tier)")
        end = code.index("function Tools.describe(id, tier)")
        fn = code[start:end]
        guard = 'if type(shape.tiers) ~= "table" then'
        read = 'local tierKey = if type(tier) == "string" then tier else "timber"'
        for s in (guard, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        block = fn[fn.index(guard):fn.index(read)]
        self.assertIn("no tiers for tool", block)
        self.assertIn("return nil", block)


if __name__ == "__main__":
    unittest.main()
