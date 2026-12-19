"""Pass 46 round 19: MineLife.flash refuses a non-Instance model."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function flash(model: Model)"):code.index("local function fadeOut(model: Model)")]
        guard = 'if typeof(model) ~= "Instance" then'
        read = "for _, d in ipairs(model:GetDescendants()) do"
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
