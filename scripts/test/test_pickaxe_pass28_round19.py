"""Pass 28 round 19: MiningService.remember refuses a non-Instance model."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round19Test(unittest.TestCase):
    def test_round_19_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.remember(model)"):code.index("function MiningService._hit(player, model, quiet)")]
        guard = 'if typeof(model) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local s = nodeState(model)"))
        block = fn[fn.index(guard):fn.index("local s = nodeState(model)")]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
