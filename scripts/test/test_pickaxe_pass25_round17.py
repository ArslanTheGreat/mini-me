"""Pass 25 round 17: MiningService.cores replaces a non-table HG_CORES container."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index('function MiningService.cores(player)'):code.index('function MiningService.isFull(player)')]
        lines = [
        'if type(_G.HG_CORES) ~= "table" then',
        '_G.HG_CORES = {}',
        'local list = _G.HG_CORES[player.UserId]',
        'if list ~= nil and type(list) ~= "table" then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
