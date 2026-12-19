"""Pass 25 round 18: MiningService.seamModels skips a non-table seam entry."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass25Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function seamModels()'):code.index('local started = false')]
        lines = [
        'local model = if type(entry) == "table" then entry.model else nil',
        'if model and not seen[model] then',
        ]
        for line in lines:
            self.assertIn(line, fn)
        order = [fn.index(line) for line in lines]
        self.assertEqual(order, sorted(order))

        self.assertNotIn('entry and entry.model', fn)


if __name__ == "__main__":
    unittest.main()
