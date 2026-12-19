"""Pass 21 round 19: MiningService.onPrompt resets an infinite MineStr count to 0."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round19Test(unittest.TestCase):
    def test_prompt_infinite_mine_str(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt(player, model, quiet)"):code.index("local function seamModels()")]
        old = "if not shared or not (shared >= 0) then"
        guard = "if shared == math.huge then"
        floor = "shared = math.floor(shared)"
        for line in (old, guard, floor):
            self.assertIn(line, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(floor))
        self.assertIn("shared = 0", fn[fn.index(old):fn.index(guard)])
        self.assertIn("shared = 0", fn[fn.index(guard):fn.index(floor)])

if __name__ == "__main__":
    unittest.main()
