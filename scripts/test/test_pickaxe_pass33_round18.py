"""Pass 33 round 18: PickaxeClient.watch refreshes when a legacy welded pickaxe model arrives late.

New in pass 33: sweep removes Pickaxe welded and BETA_Pick, but ChildAdded only refreshed for Tools, so a late legacy model stayed in the hand."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round18Test(unittest.TestCase):
    def test_round_18_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function watch(char)"):code.index("if player.Character then")]
        added = fn[fn.index("char.ChildAdded:Connect"):]
        self.assertIn('child.Name == "Pickaxe welded"', added)
        self.assertIn('child.Name == "BETA_Pick"', added)
        self.assertIn('child:IsA("Tool")', added)
        self.assertLess(added.index('child.Name == "BETA_Pick"'), added.index("task.defer(refresh)"))


if __name__ == "__main__":
    unittest.main()
