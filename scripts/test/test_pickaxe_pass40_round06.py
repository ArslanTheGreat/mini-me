"""Pass 40 round 6: MineLifeClient.seamAhead refuses a non-Instance player.Character.

New in pass 40: pass 24 round 7 guarded a non-BasePart root; seamAhead still called FindFirstChild on a non-Instance player.Character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function seamAhead(aim: Vector3)'):code.index('local function publishPattern')]
        self.assertIn('local ch = player.Character', fn)
        self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', fn)
        self.assertIn('ch = nil', fn)
        self.assertIn('local root = ch and ch:FindFirstChild("HumanoidRootPart")', fn)
        self.assertLess(fn.index('local ch = player.Character'), fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'))
        self.assertLess(fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'), fn.index('ch = nil'))
        self.assertLess(fn.index('ch = nil'), fn.index('local root = ch and ch:FindFirstChild("HumanoidRootPart")'))


if __name__ == "__main__":
    unittest.main()
