"""Pass 43 round 4: PickaxeJuiceClient.pickNow refuses a NaN or infinite BETA_Pick.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round04Test(unittest.TestCase):
    def test_round_04_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function pickNow(): number'):code.index('local function profileNow()')]
        lines = [
        'if type(rawPick) ~= "number" then',
        'if rawPick ~= rawPick or math.abs(rawPick) == math.huge then',
        'if rawPick == 1 then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
