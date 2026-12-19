"""Pass 28 round 3: Tools.triangles refuses a non-string id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Tools.triangles(id, tier)"):code.index("function Tools.cooldown(id, tier)")]
        guard = 'if type(id) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local shape = SHAPE[id]"))
        block = fn[fn.index(guard):fn.index("local shape = SHAPE[id]")]
        self.assertIn("return 0", block)


if __name__ == "__main__":
    unittest.main()
