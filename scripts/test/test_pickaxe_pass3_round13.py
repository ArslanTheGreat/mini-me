"""Pass 3 round 13: MineLife remotes rebind when the folder is rebuilt."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round13Test(unittest.TestCase):
    def test_remotes_rebind_on_folder_rebuild(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        self.assertIn("local mineRemoteConnections = {}", code)
        self.assertIn("local boundRemotesFolder = nil", code)
        self.assertIn("local function disconnectMineRemotes()", code)
        self.assertIn("local function bindMineRemotes(folder)", code)
        fn = code[code.index("local function bindMineRemotes(folder)"):code.index("bindMineRemotes(remotes)")]
        self.assertIn("if not folder or folder == boundRemotesFolder then", fn)
        self.assertIn("disconnectMineRemotes()", fn)
        self.assertIn("folder:WaitForChild(\"Impact\", 20)", fn)
        self.assertIn("folder:WaitForChild(\"CorePop\", 20)", fn)
        self.assertIn("folder:WaitForChild(\"Pickup\", 20)", fn)
        self.assertIn("pop.OnClientEvent:Connect(popFlash)", fn)
        self.assertIn("bindMineRemotes(remotes)", code)
        self.assertIn('ReplicatedStorage.ChildAdded:Connect(function(child)', code)
        self.assertIn('if child.Name == "MineLifeRemotes" then', code)
        self.assertIn('ReplicatedStorage.ChildRemoved:Connect(function(child)', code)
        self.assertIn("if child == boundRemotesFolder then", code)


if __name__ == "__main__":
    unittest.main()
