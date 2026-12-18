"""Pass 28 round 9: PickaxeClient.pickaxeIn refuses a non-Instance character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function pickaxeIn(char)"):code.index("local bound =")]
        guard = 'if typeof(char) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("for _, child in ipairs(char:GetChildren()) do"))
        block = fn[fn.index(guard):fn.index("for _, child in ipairs(char:GetChildren()) do")]
        self.assertIn("return nil", block)


if __name__ == "__main__":
    unittest.main()
