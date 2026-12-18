"""Pass 33 round 14: ToolOwn.sync delayed Pickaxe.fit skips a retired or replaced tool.

New in pass 33: pass 4 round 6 pinned the delayed fit; a tier change or duplicate retire within 0.2 s still fitted the retired tool."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        sync = code[code.index("function ToolOwn.sync(player): string"):code.index("function ToolOwn.equipped(player, id)")]
        block = sync[sync.index('if id == "pickaxe" then'):sync.index("pcall(Pickaxe.fit, fresh)")]
        self.assertIn("task.wait(0.2)", block)
        guard = "if fresh.Parent ~= bag and not (player.Character and fresh.Parent == player.Character) then"
        self.assertIn(guard, block)
        self.assertLess(block.index("task.wait(0.2)"), block.index(guard))
        self.assertLess(block.index(guard), sync.index("pcall(Pickaxe.fit, fresh)"))


if __name__ == "__main__":
    unittest.main()
