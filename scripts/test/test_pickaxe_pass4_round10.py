"""Pass 4 round 10: PickaxeJuiceClient rebinds Impact and CorePop when the remotes folder is rebuilt."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round10Test(unittest.TestCase):
    def test_juice_remotes_rebind(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        self.assertIn('remotes:WaitForChild("Impact", 20)', code)
        self.assertIn("impact.OnClientEvent:Connect(onImpact)", code)
        self.assertIn('remotes:WaitForChild("CorePop", 20)', code)
        self.assertIn("pop.OnClientEvent:Connect(onCorePop)", code)
        self.assertIn("local function bindJuiceRemotes(folder)", code)
        self.assertIn("local boundJuiceRemotes = remotes", code)
        self.assertIn("close(state.remoteConnections)", code)
        self.assertIn('ReplicatedStorage.ChildAdded:Connect(function(child)', code)
        self.assertIn('if child.Name == "MineLifeRemotes" then', code)
        self.assertIn('ReplicatedStorage.ChildRemoved:Connect(function(child)', code)
        self.assertIn("if child == boundJuiceRemotes then", code)
        fn = code[code.index("local function bindJuiceRemotes(folder)"):code.index('ReplicatedStorage.ChildAdded:Connect(function(child)')]
        self.assertIn("if not folder or folder == boundJuiceRemotes then", fn)
        self.assertIn("close(state.remoteConnections)", fn)
        self.assertIn('folder:WaitForChild("Impact", 20)', fn)
        self.assertIn('folder:WaitForChild("CorePop", 20)', fn)


if __name__ == "__main__":
    unittest.main()
