"""Pass 15 round 11: PickaxeSwing.release refuses non-finite live WalkSpeed or JumpPower."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round11Test(unittest.TestCase):
    def test_release_sanitizes_live_stance_fields(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.release(character)"):code.index("function PickaxeSwing.attach(tool, character)")]
        self.assertIn("local startWalk, startJump = state.walkSpeed, state.jumpPower", fn)
        self.assertIn("state.walkSpeed = hum.WalkSpeed", fn)
        self.assertIn("state.jumpPower = hum.JumpPower", fn)
        wg = "if type(state.walkSpeed) ~= \"number\" or state.walkSpeed ~= state.walkSpeed or math.abs(state.walkSpeed) == math.huge then"
        jg = "if type(state.jumpPower) ~= \"number\" or state.jumpPower ~= state.jumpPower or math.abs(state.jumpPower) == math.huge then"
        self.assertIn(wg, fn)
        self.assertIn(jg, fn)
        self.assertIn("state.walkSpeed = if type(startWalk) == \"number\" and startWalk == startWalk and math.abs(startWalk) ~= math.huge then startWalk else nil", fn)
        self.assertIn("state.jumpPower = if type(startJump) == \"number\" and startJump == startJump and math.abs(startJump) ~= math.huge then startJump else nil", fn)
        self.assertLess(fn.index("local startWalk, startJump = state.walkSpeed, state.jumpPower"), fn.index("state.walkSpeed = hum.WalkSpeed"))
        self.assertLess(fn.index("state.jumpPower = hum.JumpPower"), fn.index(wg))
        self.assertLess(fn.index(wg), fn.index("local startedSitting = state.sit == true"))
        self.assertLess(fn.index(jg), fn.index("if state.walkSpeed then"))
        self.assertLess(fn.index(jg), fn.index("if state.walkSpeed then"))
        self.assertLess(fn.index("if state.walkSpeed then"), fn.index("hum.WalkSpeed = state.walkSpeed"))


if __name__ == "__main__":
    unittest.main()
