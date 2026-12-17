"""Pass 12 round 3: PickaxeCarry.targetFor requires a BasePart Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round03Test(unittest.TestCase):
    def test_target_for_requires_basepart_handle(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.targetFor"):code.index("local state = nil")]
        self.assertIn('local handle = tool:FindFirstChild("Handle")', fn)
        self.assertIn('if not handle or not handle:IsA("BasePart") then', fn)
        self.assertIn("return 0", fn)
        self.assertLess(fn.index('local handle = tool:FindFirstChild("Handle")'), fn.index("local hum = character:FindFirstChildOfClass"))


if __name__ == "__main__":
    unittest.main()
