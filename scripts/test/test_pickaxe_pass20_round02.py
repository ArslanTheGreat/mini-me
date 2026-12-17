"""Pass 20 round 2: ToolUse.start replaces a non-RemoteEvent HG_ToolUse child."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round02Test(unittest.TestCase):
    def test_tool_use_start_replaces_non_remote_event(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolUse.start()"):code.index("remote.OnServerEvent:Connect(onUse)")]
        guard = 'if remote and not remote:IsA("RemoteEvent") then'
        destroy = "remote:Destroy()"
        clear = "remote = nil"
        make = 'remote = Instance.new("RemoteEvent")'
        for line in (guard, destroy, clear, make):
            self.assertIn(line, fn)
        self.assertLess(fn.index(guard), fn.index(make))
        block = fn[fn.index(guard):fn.index(make)]
        self.assertIn(destroy, block)
        self.assertIn(clear, block)


if __name__ == "__main__":
    unittest.main()
