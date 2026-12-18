"""Pass 33 round 16: PickaxeCarry step teardown paths and reset disconnect the Humanoid.Died connection.

New in pass 33: detach disconnected st.diedConn, but reset and the three step teardown paths dropped state with the old Died connection still live."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        self.assertIn("local function dropDiedConn(st)", code)
        help_fn = code[code.index("local function dropDiedConn(st)"):code.index("function PickaxeCarry.step(dt)")]
        self.assertIn("st.diedConn:Disconnect()", help_fn)
        self.assertIn("st.diedConn = nil", help_fn)
        step = code[code.index("function PickaxeCarry.step(dt)"):code.index("local bound = false")]
        blocks = [step[step.index("if not character or not tool then"):step.index("if not character.Parent or tool.Parent ~= character then")], step[step.index("if not character.Parent or tool.Parent ~= character then"):step.index("local joint = resolve(st)")], step[step.index("if not joint then"):step.index("local step = if type(dt)")]]
        for block in blocks:
            self.assertIn("dropDiedConn(st)", block)
            self.assertLess(block.index("dropDiedConn(st)"), block.index("state = nil"))
        reset = code[code.index("function PickaxeCarry.reset()"):code.index("player.CharacterRemoving:Connect")]
        self.assertIn("dropDiedConn(st)", reset)
        self.assertLess(reset.index("dropDiedConn(st)"), reset.index("state = nil"))


if __name__ == "__main__":
    unittest.main()
