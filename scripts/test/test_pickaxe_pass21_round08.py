"""Pass 21 round 8: Pickaxe.fit refuses a non-finite Handle Size longest."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round08Test(unittest.TestCase):
    def test_fit_refuses_non_finite_size(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.fit(tool)"):code.index("function Pickaxe.tierFor(pick)")]
        read = "local longest = math.max(before.X, before.Y, before.Z)"
        guard = "if longest ~= longest or math.abs(longest) == math.huge then"
        zero = "if longest <= 0 then"
        for line in (read, guard, zero):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(zero))
        self.assertIn("return nil", fn[fn.index(guard):fn.index(zero)])

if __name__ == "__main__":
    unittest.main()
