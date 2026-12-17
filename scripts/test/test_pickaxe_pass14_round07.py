"""Pass 14 round 7: PickaxeSwing cancels a swing when the pickaxe is unequipped or disabled."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round07Test(unittest.TestCase):
    def test_presim_cancels_without_usable_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        guard = "if not toolOf(character) then"
        self.assertIn(guard, loop)
        self.assertIn("PickaxeSwing.release(character)", loop[loop.index(guard):])
        self.assertIn("active[character] = nil", loop[loop.index(guard):])
        self.assertLess(loop.index(guard), loop.index("local step = tonumber(dt)"))


if __name__ == "__main__":
    unittest.main()
