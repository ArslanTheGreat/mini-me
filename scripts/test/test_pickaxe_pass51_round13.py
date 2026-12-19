"""Pass 51 round 13: refresh pickaxe guard against malformed data."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass51Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Seams.luau").read_text(encoding="utf-8"))
        start = code.index("function Seams.nearest(at: Vector3, maxDistance: number?)")
        end = code.index("function Seams.pointOf(model: Model): Vector3?")
        fn = code[start:end]
        guard = 'if type(entry) ~= "table" then'
        skip = "continue"
        read = "if not entry.spent then"
        for s in (guard, skip, read):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn(skip, fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
