"""Pass 5 round 18: PickaxeJuiceClient.shake only clears CameraOffset for the current shake token."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round18Test(unittest.TestCase):
    def test_shake_old_token_keeps_new_offset(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(")]
        self.assertIn("if state.shakeToken == token and humanoid.Parent then", fn)
        self.assertIn("humanoid.CameraOffset = Vector3.zero", fn)
        self.assertLess(fn.index("if state.shakeToken == token and humanoid.Parent then"), fn.index("humanoid.CameraOffset = Vector3.zero"))


if __name__ == "__main__":
    unittest.main()
