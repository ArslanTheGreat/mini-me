"""Pass 40 round 9: MineLifeClient.watchTools refuses a non-Instance player.Character.

New in pass 40: pass 15 round 16 guarded watchTools after a respawn wait; watchTools itself still called GetChildren and ChildAdded on a non-Instance player.Character.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function watchTools()'):code.index('\nwatchTools()')]
        self.assertIn('local ch = player.Character', fn)
        self.assertIn('if ch ~= nil and typeof(ch) ~= "Instance" then', fn)
        self.assertIn('ch = nil', fn)
        self.assertIn('if not ch then', fn)
        self.assertLess(fn.index('local ch = player.Character'), fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'))
        self.assertLess(fn.index('if ch ~= nil and typeof(ch) ~= "Instance" then'), fn.index('ch = nil'))
        self.assertLess(fn.index('ch = nil'), fn.index('if not ch then'))


if __name__ == "__main__":
    unittest.main()
