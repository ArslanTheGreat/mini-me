"""Pass 11 round 19: MiningService.onPrompt rejects infinite Hits and MineStr."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round19Test(unittest.TestCase):
    def test_prompt_rejects_infinite_hits_and_shared_count(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local needed = model:GetAttribute('Hits') or 4"):code.index("local function seamModels()")]
        self.assertIn("if needed == math.huge then", fn)
        self.assertIn("if shared == math.huge then", fn)
        self.assertLess(fn.index("needed = math.max(1, math.floor(needed))"), fn.index("if needed == math.huge then"))
        self.assertLess(fn.index("if needed == math.huge then"), fn.index("local shared = tonumber(model:GetAttribute('MineStr'))"))
        self.assertLess(fn.index("shared = math.floor(shared)"), fn.index("if shared == math.huge then"))
        self.assertLess(fn.index("if shared == math.huge then"), fn.index("if quiet then"))


if __name__ == "__main__":
    unittest.main()
