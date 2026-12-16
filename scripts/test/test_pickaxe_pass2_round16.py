"""Pass 2 round 16: watchTools retries when the Backpack appears late."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


class PickaxePass2Round16Test(unittest.TestCase):
    def test_backpack_hook_retries_late(self) -> None:
        code = CLIENT.read_text(encoding="utf-8")
        self.assertIn("local bpRetry = 0", code)
        watch = code[code.index("local function watchTools()"):code.index("watchTools()\nplayer.CharacterAdded")]
        self.assertIn("bpRetry += 1", watch)
        self.assertIn("local token = bpRetry", watch)
        self.assertIn("if token ~= bpRetry then", watch)
        self.assertIn("task.delay(0.5, function()", watch)
        tail = watch[watch.index("task.delay(0.5, function()"):]
        self.assertIn("watchTools()", tail)
        self.assertIn("bpConn = bp.ChildAdded:Connect(", watch)


if __name__ == "__main__":
    unittest.main()
