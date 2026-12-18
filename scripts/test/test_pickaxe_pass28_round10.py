"""Pass 28 round 10: PickaxeClient.sweep refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sweep(char)"):code.index("local function pickaxeIn(char)")]
        guard = 'if typeof(char) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local removed = 0"))
        block = fn[fn.index(guard):fn.index("local removed = 0")]
        self.assertIn("return 0", block)


if __name__ == "__main__":
    unittest.main()
