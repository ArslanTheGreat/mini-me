"""Pass 22 round 19: ToolUse.start marks started after the remotes are built."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())

class PickaxePass22Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        sl = code[code.index('function ToolUse.start()'):code.index('Players.PlayerRemoving:Connect')]
        pos = 0
        at = sl.find('local folder = ReplicatedStorage:FindFirstChild(REMOTE_FOLDER)', pos)
        self.assertNotEqual(-1, at, 'local folder = ReplicatedStorage:FindFirstChild(REMOTE_FOLDER)')
        pos = at + 1
        at = sl.find('started = true', pos)
        self.assertNotEqual(-1, at, 'started = true')
        pos = at + 1
        at = sl.find('remote.OnServerEvent:Connect(onUse)', pos)
        self.assertNotEqual(-1, at, 'remote.OnServerEvent:Connect(onUse)')
        pos = at + 1

if __name__ == "__main__":
    unittest.main()
