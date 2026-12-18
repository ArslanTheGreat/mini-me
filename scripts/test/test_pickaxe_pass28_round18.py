"""Pass 28 round 18: MiningService.cores refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function MiningService.cores(player)"):code.index("function MiningService.isFull(player)")]
        guard = 'if typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if type(_G.HG_CORES) ~= "table" then'))
        block = fn[fn.index(guard):fn.index('if type(_G.HG_CORES) ~= "table" then')]
        self.assertIn("return {}", block)


if __name__ == "__main__":
    unittest.main()
