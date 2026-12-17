"""Pass 19 round 20: MiningService.onPrompt sanitizes the Regrow attribute before setting respawnAt."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round20Test(unittest.TestCase):
    def test_on_prompt_sanitizes_regrow(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt("):code.index("local function seamModels()")]
        lines = [
            "local regrow = tonumber(model:GetAttribute('Regrow')) or 45",
            "if regrow ~= regrow or regrow <= 0 or math.abs(regrow) == math.huge then",
            "regrow = 45",
            "s.respawnAt = os.clock() + regrow",
        ]
        for line in lines:
            self.assertIn(line, fn)
        idx = fn.index(lines[0])
        for line in lines[1:]:
            idx = fn.index(line, idx)
        self.assertNotIn("os.clock() + (model:GetAttribute('Regrow') or 45)", fn)


if __name__ == "__main__":
    unittest.main()
