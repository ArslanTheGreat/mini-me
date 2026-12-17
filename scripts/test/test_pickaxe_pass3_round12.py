"""Pass 3 round 12: pooled CorePop flashes are parked on death and respawn."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round12Test(unittest.TestCase):
    def test_core_flashes_cleared_on_respawn(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("local function clearCoreFlashes()"):code.index("local function popFlash(at, rank)")]
        self.assertIn("local made = corePool", clear)
        self.assertIn("if not made then", clear)
        self.assertIn("for _, slot in ipairs(made.slots) do", clear)
        self.assertIn("slot.tween:Cancel()", clear)
        self.assertIn("slot.tween = nil", clear)
        self.assertIn("slot.token += 1", clear)
        self.assertIn("slot.part.Transparency = 1", clear)
        self.assertIn("slot.part.CFrame = CORE_PARK", clear)
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):]
        self.assertIn("clearCoreFlashes()", added)
        removed = code[code.index("player.CharacterRemoving:Connect(function()"):]
        self.assertIn("clearCoreFlashes()", removed)


if __name__ == "__main__":
    unittest.main()
