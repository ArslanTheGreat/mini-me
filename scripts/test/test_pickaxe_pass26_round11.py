"""Pass 26 round 11: Tools.reach returns the pickaxe reach the hit uses."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round11Test(unittest.TestCase):
    def test_pickaxe_reach_matches_the_hit(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Tools.reach(id)"):code.index("local function part(")]
        self.assertIn('if id == "pickaxe" then', fn)
        self.assertIn("return 13", fn)
        self.assertNotIn("return 10", fn)
        self.assertLess(fn.index('if id == "pickaxe" then'), fn.index("return 13"))


if __name__ == "__main__":
    unittest.main()
