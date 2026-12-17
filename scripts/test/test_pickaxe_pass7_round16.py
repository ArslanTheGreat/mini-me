"""Pass 7 round 16: PickaxeJuiceClient remote binding requires RemoteEvent remote children."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round16Test(unittest.TestCase):
    def test_juice_remotes_require_remote_event(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        init = code[code.index('local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)'):code.index("local boundJuiceRemotes = remotes")]
        self.assertIn('if impact and impact:IsA("RemoteEvent") then', init)
        self.assertIn('if pop and pop:IsA("RemoteEvent") then', init)
        fn = code[code.index("local function bindJuiceRemotes(folder)"):code.index("ReplicatedStorage.ChildAdded:Connect(function(child)")]
        self.assertIn('if impact and impact:IsA("RemoteEvent") then', fn)
        self.assertIn('if pop and pop:IsA("RemoteEvent") then', fn)


if __name__ == "__main__":
    unittest.main()
