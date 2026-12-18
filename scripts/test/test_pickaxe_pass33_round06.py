"""Pass 33 round 6: ToolInput.useTool resolves the HG_ToolUse remote before spending the local cooldown.

New in pass 33: ready wrote lastUse even when the remote was missing or the wrong class, silently blocking the next real tap for a full cooldown."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function useTool(source: string)"):code.index("local function onAction")]
        ready = "if not ready(id, tool) then"
        self.assertIn(ready, fn)
        self.assertIn('if not (use and use:IsA("RemoteEvent")) then', fn)
        self.assertIn("use:FireServer(id)", fn)
        self.assertLess(fn.index('ReplicatedStorage:FindFirstChild("HG_ToolUse")'), fn.index(ready))
        self.assertLess(fn.index('use:IsA("RemoteEvent")'), fn.index(ready))
        self.assertLess(fn.index(ready), fn.index("use:FireServer(id)"))


if __name__ == "__main__":
    unittest.main()
