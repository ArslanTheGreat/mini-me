"""Pass 51 round 15: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round15Test(unittest.TestCase):
    def test_round_15(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        start = code.index("function Tools.triangles(id, tier)")
        end = code.index("function Tools.cooldown(id, tier)")
        fn = code[start:end]
        parts_line = "local parts = shape.tiers[tierKey] or shape.tiers.timber"
        guard = 'if type(parts) ~= "table" then'
        total = "local total = TRIS_PER_PART"
        read = "for _, spec in ipairs(parts) do"
        for s in (parts_line, guard, total, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(parts_line), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(total))
        self.assertLess(fn.index(total), fn.index(read))
        self.assertIn("return 0", fn[fn.index(guard):fn.index(total)])


if __name__ == "__main__":
    unittest.main()
