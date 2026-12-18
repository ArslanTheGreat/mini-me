"""Pass 34 round 17: PickaxeJuiceClient.bindJuiceRemotes refuses a non-Instance folder"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round17Test(unittest.TestCase):
    def test_round_17_bind_remotes_instance(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindJuiceRemotes(folder)"):code.index('ReplicatedStorage.ChildAdded:Connect(function(child)')]
        guard = 'if typeof(folder) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if folder and not folder:IsA("Folder") then'))
        block = fn[fn.index(guard):fn.index('if folder and not folder:IsA("Folder") then')]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
