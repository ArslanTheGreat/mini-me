"""Pass 9 round 16: MiningService.addCores rejects a nil or malformed core before the bag or save."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round16Test(unittest.TestCase):
    def test_add_cores_validates_core(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.addCores(player, core)"):code.index("function MiningService.takeCores(player, n)")]
        self.assertIn('if type(core) ~= "table" or type(core.label) ~= "string" then', fn)
        self.assertIn('return nil, "bad core"', fn)
        self.assertLess(fn.index('if type(core) ~= "table" or type(core.label) ~= "string" then'), fn.index("local list = MiningService.cores(player)"))
        self.assertLess(fn.index('return nil, "bad core"'), fn.index("table.insert(list, core)"))


if __name__ == "__main__":
    unittest.main()
