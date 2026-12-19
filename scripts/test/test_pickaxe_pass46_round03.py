"""Pass 46 round 3: MineLifeClient.bindMineRemotes refuses a non-Instance folder."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass45Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindMineRemotes(folder)"):code.index("local function onSwingAction(_name: string, state: Enum.UserInputState, input)")]
        guard = 'if folder ~= nil and typeof(folder) ~= "Instance" then'
        read = 'if folder and not folder:IsA("Folder") then'
        self.assertIn(guard, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))
        self.assertIn("return", fn[fn.index(guard):fn.index(read)])


if __name__ == "__main__":
    unittest.main()
