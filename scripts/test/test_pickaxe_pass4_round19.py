"""Pass 4 round 19: PickaxeClient.watch detaches a removed pickaxe before refresh."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round19Test(unittest.TestCase):
    def test_watch_child_removed_detaches(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        watch = code[code.index("local function watch(char)"):code.index("if player.Character then\n\twatch(player.Character)")]
        removed = watch[watch.index("char.ChildRemoved:Connect(function(child)"):]
        self.assertIn('if child:GetAttribute("ToolId") == "pickaxe" then', removed)
        self.assertIn("PickaxeSwing.detach(child, char)", removed)
        self.assertLess(removed.index('if child:GetAttribute("ToolId") == "pickaxe" then'), removed.index("task.defer(refresh)"))


if __name__ == "__main__":
    unittest.main()
