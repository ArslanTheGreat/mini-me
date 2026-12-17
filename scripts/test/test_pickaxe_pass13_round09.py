"""Pass 13 round 9: PickaxeCarry drops the carry state for a hidden handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round09Test(unittest.TestCase):
    def test_hidden_handle_drops_carry(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.targetFor"):code.index("local state = nil")]
        self.assertIn("if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then", fn)
        self.assertIn("return 0", fn[fn.index("if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then"):])
        self.assertLess(fn.index("if handle.Parent ~= tool then"), fn.index("if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then"))


if __name__ == "__main__":
    unittest.main()
