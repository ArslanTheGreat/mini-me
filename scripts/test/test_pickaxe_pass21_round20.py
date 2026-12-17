"""Pass 21 round 20: MiningService.onPrompt resets an infinite Pick requirement to 1."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round20Test(unittest.TestCase):
    def test_prompt_infinite_pick(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt(player, model, quiet)"):code.index("local function seamModels()")]
        old = "if not (need >= 1) then"
        guard = "if need == math.huge then"
        floor = "need = math.max(1, math.floor(need))"
        for line in (old, guard, floor):
            self.assertIn(line, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(floor))
        self.assertIn("need = 1", fn[fn.index(old):fn.index(guard)])
        self.assertIn("need = 1", fn[fn.index(guard):fn.index(floor)])

if __name__ == "__main__":
    unittest.main()
