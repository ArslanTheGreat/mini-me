"""Pass 30 round 20: PickaxeClient Equipped log requires a BasePart Handle."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindTool(tool)"):code.index("tool.Unequipped:Connect")]
        guard = 'local shownHandle = if handle and handle:IsA("BasePart") then handle else nil'
        self.assertIn(guard, fn)
        self.assertIn("studs(shownHandle.Size)", fn)
        self.assertLess(fn.index(guard), fn.index("studs(shownHandle.Size)"))


if __name__ == "__main__":
    unittest.main()
