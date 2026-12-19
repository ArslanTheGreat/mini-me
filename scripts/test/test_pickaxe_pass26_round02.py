"""Pass 26 round 2: Pickaxe.fit refuses a non-Instance tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.fit(tool)"):code.index("function Pickaxe.tierFor(pick)")]
        for line in ['if typeof(tool) ~= "Instance" then', 'return nil']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(tool) ~= "Instance" then')
        self.assertLess(guard, fn.index('local handle = tool and tool:FindFirstChild("Handle")'))
        block = fn[guard:fn.index('local handle = tool and tool:FindFirstChild("Handle")')]
        self.assertIn('return nil', block)


if __name__ == "__main__":
    unittest.main()
