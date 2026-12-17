"""Pass 16 round 6: PickaxeSwing validates server wall time and keeps contact delay non-negative."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round06Test(unittest.TestCase):
    def test_contact_wall_time_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        impact = code[code.index("local function fireImpact(character, state)"):code.index("function PickaxeSwing.release(character)")]
        start_guard = "if type(startedWall) ~= \"number\" or startedWall ~= startedWall or math.abs(startedWall) == math.huge then"
        wall_guard = "if type(contactWall) ~= \"number\" or contactWall ~= contactWall or math.abs(contactWall) == math.huge then"
        self.assertIn(start_guard, play)
        self.assertIn("startedWall = nil", play)
        self.assertIn(wall_guard, impact)
        self.assertIn("if startedWall and contactWall < startedWall then", impact)
        self.assertIn('character:SetAttribute("HG_ContactDelay", if startedWall then contactWall - startedWall else impactAt)', impact)


if __name__ == "__main__":
    unittest.main()
