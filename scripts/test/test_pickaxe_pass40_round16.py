"""Pass 40 round 16: PickaxeJuiceClient.pickNow refuses a non-Instance player.

New in pass 40: pass 34 round 14 guarded pickNow's character; its BETA_Pick fallback still called GetAttribute on a non-Instance player.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickNow(): number'):code.index('local function profileNow()')]
        self.assertIn('if typeof(player) ~= "Instance" then', fn)
        self.assertIn('return nil', fn)
        self.assertIn('return player:GetAttribute("BETA_Pick")', fn)
        self.assertLess(fn.index('if typeof(player) ~= "Instance" then'), fn.index('return nil'))
        self.assertLess(fn.index('return nil'), fn.index('return player:GetAttribute("BETA_Pick")'))


if __name__ == "__main__":
    unittest.main()
