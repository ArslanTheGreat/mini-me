"""Pass 33 round 4: PickaxeJuiceClient.watchCharacter deferred ChildAdded rechecks the live character and parent.

New in pass 33: pass 4 round 14 guarded the delayed CharacterAdded; the deferred Tool bind still ran for a replaced character or removed tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function watchCharacter(character)"):code.index("local remotes = ReplicatedStorage:WaitForChild")]
        defer = fn[fn.index("task.defer(function()"):fn.index('if child:GetAttribute("ToolId") ~= "pickaxe" then')]
        guard = "if player.Character ~= character or child.Parent ~= character then"
        self.assertIn(guard, defer)
        self.assertLess(defer.index(guard), defer.index("return"))


if __name__ == "__main__":
    unittest.main()
