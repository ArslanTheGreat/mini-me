"""Pass 3 round 20: ToolUse.start is idempotent so listeners are bound once."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round20Test(unittest.TestCase):
    def test_tooluse_start_is_idempotent(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolUse.luau").read_text(encoding="utf-8"))
        self.assertIn("local started = false", code)
        start = code[code.index("function ToolUse.start()"):]
        self.assertIn("if started then", start)
        self.assertIn('return "ToolUse already started"', start)
        self.assertIn("started = true", start)
        self.assertLess(start.index("if started then"), start.index("remote.OnServerEvent:Connect(onUse)"))
        self.assertLess(start.index("started = true"), start.index("remote.OnServerEvent:Connect(onUse)"))


if __name__ == "__main__":
    unittest.main()
