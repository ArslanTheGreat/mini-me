"""Pass 43 round 3: MineLifeClient.swingGap refuses a non-finite HIT_INTERVAL fallback.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function swingGap(): number'):code.index('local function swing()')]
        lines = [
        'local base = PickaxeTiers.HIT_INTERVAL',
        'if type(base) ~= "number" or base ~= base or base <= 0 or math.abs(base) == math.huge then',
        'return 0.66',
        'return PickaxeTiers.HIT_INTERVAL or 0.66',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
