"""Pass 16 round 7: PickaxeSwing.attach and PickaxeCarry.attach refuse a dead or non-finite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round07Test(unittest.TestCase):
    def test_attach_refuses_invalid_health(self) -> None:
        root = ROOT / "projects/hidden-gems-beta/src"
        carry = code_only((root / "client" / "PickaxeCarry.luau").read_text(encoding="utf-8"))
        swing = code_only((root / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        cattach = carry[carry.index("function PickaxeCarry.attach"):carry.index("function PickaxeCarry.detach")]
        sattach = swing[swing.index("function PickaxeSwing.attach"):swing.index("function PickaxeSwing.detach")]
        guard = "if type(health) ~= \"number\" or not (health > 0) or health == math.huge then"
        for fn, after in ((cattach, 'local attr = tool:GetAttribute("GripC0")'), (sattach, "local runArms")):
            self.assertIn('local hum = character:FindFirstChildOfClass("Humanoid")', fn)
            self.assertIn(guard, fn)
            self.assertIn("return nil", fn[fn.index(guard):])
            self.assertLess(fn.index(guard), fn.index(after, fn.index(guard)))


if __name__ == "__main__":
    unittest.main()
