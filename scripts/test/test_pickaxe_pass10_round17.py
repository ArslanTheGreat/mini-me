"""Pass 10 round 17: MiningService.takeCores caps the loop to the cores present and handles infinite n."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round17Test(unittest.TestCase):
    def test_take_cores_caps_loop(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.takeCores(player, n)"):code.index("local state = {}")]
        self.assertIn("local want = math.max(1, math.floor(raw))", fn)
        self.assertIn("local take = math.min(want, #list)", fn)
        self.assertIn("for _ = 1, take do", fn)
        self.assertNotIn("for _ = 1, want do", fn)
        self.assertLess(fn.index("local take = math.min(want, #list)"), fn.index("for _ = 1, take do"))
        self.assertIn("if want == 1 then", fn)


if __name__ == "__main__":
    unittest.main()
