"""Pass 14 round 1: PickaxeCarry.resolve reads the Handle before checking its parent."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round01Test(unittest.TestCase):
    def test_resolve_declares_handle_before_parent_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        res = code[code.index("local function resolve(st)"):code.index("function PickaxeCarry.step")]
        decl = 'local handle = tool:FindFirstChild("Handle")'
        self.assertEqual(1, res.count(decl))
        self.assertIn("if not handle then", res)
        self.assertLess(res.index(decl), res.index("if handle.Parent ~= tool then"))
        self.assertLess(res.index("if handle.Parent ~= tool then"), res.index('local arm = character:FindFirstChild("Right Arm")'))


if __name__ == "__main__":
    unittest.main()
