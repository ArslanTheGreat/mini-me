"""Pass 40 round 7: MineLifeClient.startStrike refuses a non-Instance player.Character.

New in pass 40: pass 39 round 2 guarded MineLife.hurt's player and pass 40 round 5 toolOnCharacter's character; startStrike still walked a non-Instance player.Character for a Humanoid.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function startStrike(stage: number)'):code.index('local function swingGap')]
        self.assertIn('local ch = player.Character', fn)
        self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', fn)
        self.assertIn('ch = nil', fn)
        self.assertIn('local hum = ch and ch:FindFirstChildOfClass("Humanoid")', fn)
        self.assertLess(fn.index('local ch = player.Character'), fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'))
        self.assertLess(fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'), fn.index('ch = nil'))
        self.assertLess(fn.index('ch = nil'), fn.index('local hum = ch and ch:FindFirstChildOfClass("Humanoid")'))


if __name__ == "__main__":
    unittest.main()
