"""Pass 10 round 3: PickaxeJuice.profile falls back safely on NaN or infinite pick values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round03Test(unittest.TestCase):
    def test_profile_rejects_non_finite_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.profile(pick): any"):code.index("function PickaxeJuice.windowFrames()")]
        self.assertIn("local n = tonumber(pick)\n", fn)
        self.assertIn("if not n or not (n >= 1) or n == math.huge then", fn)
        self.assertIn("n = 1", fn)
        self.assertLess(fn.index("if not n or not (n >= 1) or n == math.huge then"), fn.index("n = math.clamp(math.floor(n), 1, #PickaxeJuice.ORDER)"))
        self.assertIn("local first = PickaxeJuice.ORDER[1]", fn)


if __name__ == "__main__":
    unittest.main()
