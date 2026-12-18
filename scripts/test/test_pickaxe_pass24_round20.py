"""Pass 24 round 20: MineLife.sendAssist refuses a non-finite position."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round20Test(unittest.TestCase):
    def test_send_assist_guards_position(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sendAssist(player: Player, at: Vector3, tier: string)"):code.index("task.spawn(function()", code.index("local function sendAssist(player: Player, at: Vector3, tier: string)"))]
        head = "if assists[player] and assists[player].Parent then"
        guard = "if typeof(at) ~= \"Vector3\" or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z"
        guard2 = "or math.abs(at.X) == math.huge or math.abs(at.Y) == math.huge or math.abs(at.Z) == math.huge then"
        for line in (head, guard, guard2):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(guard2))
        self.assertLess(fn.index(guard2), fn.index(head))
        self.assertIn("return", fn[fn.index(guard):fn.index(head)])
        self.assertLess(fn.index(guard), fn.index('model:PivotTo(CFrame.lookAt(at + side, at))'))


if __name__ == "__main__":
    unittest.main()
