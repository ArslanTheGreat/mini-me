"""Pass 43 round 6: ToolInput.useTool refuses a non-Instance HG_ToolRemotes folder.

New in pass 43: a fresh guard in the pickaxe, mining or tool lane.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass43Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function useTool(source: string)'):code.index('local function onAction')]
        lines = [
        'local folder = ReplicatedStorage:FindFirstChild("HG_ToolRemotes")',
        'if folder ~= nil and typeof(folder) ~= "Instance" then',
        'folder = nil',
        'use = folder and folder:FindFirstChild("HG_ToolUse")',
        ]
        for line in lines:
            self.assertIn(line, fn)
        for earlier, later in zip(lines, lines[1:]):
            self.assertLess(fn.index(earlier), fn.index(later), earlier)


if __name__ == "__main__":
    unittest.main()
