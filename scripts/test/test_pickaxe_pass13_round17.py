"""Pass 13 round 17: PickaxeClient clears equippedChar when the pickaxe leaves the character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round17Test(unittest.TestCase):
    def test_removed_pickaxe_clears_equipped_char(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        watch = code[code.index("local function watch(char)"):code.index("if player.Character then\n\twatch(player.Character)")]
        removed = watch[watch.index("char.ChildRemoved:Connect(function(child)"):]
        self.assertIn("equippedChar[child] = nil", removed)
        self.assertLess(removed.index("equippedChar[child] = nil"), removed.index("PickaxeCarry.detach(child, char)"))


if __name__ == "__main__":
    unittest.main()
