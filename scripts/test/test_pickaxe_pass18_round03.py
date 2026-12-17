"""Pass 18 round 3: PickaxeSwing.attach refuses a Handle with a non-finite Transparency."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round03Test(unittest.TestCase):
    def test_swing_attach_rejects_non_finite_transparency(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.attach(tool, character)"):code.index("function PickaxeSwing.detach(_tool, character)")]
        old = "if (handle.Transparency or 0) >= 1 or (handle.LocalTransparencyModifier or 0) >= 1 then"
        guard = "if type(handle.Transparency) ~= \"number\" or handle.Transparency ~= handle.Transparency or type(handle.LocalTransparencyModifier) ~= \"number\" or handle.LocalTransparencyModifier ~= handle.LocalTransparencyModifier then"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertIn("return nil", fn[fn.index(guard):])
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('local hum = character:FindFirstChildOfClass("Humanoid")'))
        self.assertLess(fn.index(guard), fn.index("local runArms"))


if __name__ == "__main__":
    unittest.main()
