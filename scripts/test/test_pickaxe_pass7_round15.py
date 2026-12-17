"""Pass 7 round 15: MineLifeClient.bindMineRemotes requires RemoteEvent remote children."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round15Test(unittest.TestCase):
    def test_mine_remotes_require_remote_event(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindMineRemotes(folder)"):code.index("bindMineRemotes(remotes)")]
        self.assertIn('if impact and impact:IsA("RemoteEvent") then', fn)
        self.assertIn('if pop and pop:IsA("RemoteEvent") then', fn)
        self.assertIn('if pickup and pickup:IsA("RemoteEvent") then', fn)
        self.assertIn("pop.OnClientEvent:Connect(popFlash)", fn)


if __name__ == "__main__":
    unittest.main()
