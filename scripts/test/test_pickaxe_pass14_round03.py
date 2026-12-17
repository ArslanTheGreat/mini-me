"""Pass 14 round 3: PickaxeCarry.attach refuses a hidden Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round03Test(unittest.TestCase):
    def test_attach_refuses_hidden_handle(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.attach"):code.index("function PickaxeCarry.detach")]
        guard = "if handle.Transparency >= 1 or handle.LocalTransparencyModifier >= 1 then"
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index('local attr = tool:GetAttribute("GripC0")'))


if __name__ == "__main__":
    unittest.main()
