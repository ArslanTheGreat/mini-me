"""Pass 40 round 4: MineLifeClient.pickTier refuses a non-Instance player.Character.

New in pass 40: pass 38 round 18 guarded MineLife.pickaxeInHand's character; MineLifeClient.pickTier still called GetChildren on a non-Instance player.Character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickTier(): number'):code.index('local function swingArm(onImpact)')]
        self.assertIn('local ch = player.Character', fn)
        self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', fn)
        self.assertIn('ch = nil', fn)
        self.assertIn('if ch then', fn)
        self.assertLess(fn.index('local ch = player.Character'), fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'))
        self.assertLess(fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'), fn.index('ch = nil'))
        self.assertLess(fn.index('ch = nil'), fn.index('if ch then'))


if __name__ == "__main__":
    unittest.main()
