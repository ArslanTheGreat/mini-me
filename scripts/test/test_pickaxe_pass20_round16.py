"""Pass 20 round 16: MiningService.onPrompt sanitizes Config.hitInterval before the cooldown compare."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round16Test(unittest.TestCase):
    def test_on_prompt_sanitizes_hit_interval(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt(player, model, quiet)"):code.index("local function seamModels()")]
        old = "if now - last < (Config.hitInterval or 0.4) then"
        read = "local hitInterval = tonumber(Config.hitInterval) or 0.4"
        guard = "if hitInterval ~= hitInterval or hitInterval <= 0 or math.abs(hitInterval) == math.huge then"
        reset = "hitInterval = 0.4"
        compare = "if now - last < hitInterval then"
        self.assertNotIn(old, fn)
        for line in (read, guard, reset, compare):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(compare))


if __name__ == "__main__":
    unittest.main()
