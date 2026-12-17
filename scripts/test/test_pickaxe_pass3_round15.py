"""Pass 3 round 15: PickaxeClient binds when ToolId replicates late."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round15Test(unittest.TestCase):
    def test_late_tool_id_attr_rebinds(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        self.assertIn('local watchingId = setmetatable({}, { __mode = "k" })', code)
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        self.assertIn('child:GetAttribute("ToolId") ~= "pickaxe" and not watchingId[child]', refresh)
        self.assertIn("watchingId[child] = true", refresh)
        self.assertIn('child:GetAttributeChangedSignal("ToolId"):Connect(function()', refresh)
        self.assertIn("task.defer(refresh)", refresh)
        self.assertLess(refresh.index('GetAttributeChangedSignal("ToolId")'), refresh.index("if tool then"))


if __name__ == "__main__":
    unittest.main()
