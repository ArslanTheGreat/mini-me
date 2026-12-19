"""Pass 21 round 18: MiningService.onPrompt resets an infinite Hits count to 4."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round18Test(unittest.TestCase):
    def test_prompt_infinite_hits(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt(player, model, quiet)"):code.index("local function seamModels()")]
        old = "if type(needed) ~= 'number' or not (needed >= 1) then"
        guard = "if needed == math.huge then"
        floor = "needed = math.max(1, math.floor(needed))"
        for line in (old, guard, floor):
            self.assertIn(line, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(floor))
        self.assertIn("needed = 4", fn[fn.index(old):fn.index(guard)])
        self.assertIn("needed = 4", fn[fn.index(guard):fn.index(floor)])

if __name__ == "__main__":
    unittest.main()
