"""Pass 20 round 1: ToolUse.start replaces a non-Folder HG_ToolRemotes remotes container."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round01Test(unittest.TestCase):
    def test_tool_use_start_replaces_non_folder_remotes(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolUse.start()"):code.index("remote.OnServerEvent:Connect(onUse)")]
        guard = 'if folder and not folder:IsA("Folder") then'
        destroy = "folder:Destroy()"
        clear = "folder = nil"
        make = 'folder = Instance.new("Folder")'
        for line in (guard, destroy, clear, make):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(make))
        block = fn[fn.index(guard):fn.index(make)]
        self.assertIn(destroy, block)
        self.assertIn(clear, block)


if __name__ == "__main__":
    unittest.main()
