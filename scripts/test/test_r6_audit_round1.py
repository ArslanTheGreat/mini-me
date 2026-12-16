"""R6 rebuild audit round 1: body spawn race, MoveFeel R6 shoulders, instant stance reset.

Source-level guards only. No Studio or Play read exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
BODY = SRC / "server" / "BlockyBody.luau"
MOSES = SRC / "client" / "MoveFeel.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def block(source: str, start: str, end: str) -> str:
    at = source.index(start)
    return source[at:source.index(end, at)]


class R6Round1Audit(unittest.TestCase):
    def test_body_swap_drops_a_stale_character_after_the_description_lookup(self) -> None:
        raw = text(BODY)
        code = strip_comments(raw)
        swap = block(code, "function BlockyBody.swap(character)", "\nfunction BlockyBody.dress")
        desc_use = swap.index("local desc = descriptionFor(player, humanoid)")
        guard = swap.index("if player.Parent ~= Players or not character.Parent or player.Character ~= character")
        apply = swap.index("humanoid:ApplyDescription(desc)")
        self.assertGreater(guard, desc_use, "the stale-character guard must come after the yielding lookup")
        self.assertLess(guard, apply, "the stale character must be refused before ApplyDescription")
        self.assertIn("destroyDescription(desc)\n\t\treturn nil", swap[guard:apply])

        swap_body = block(code, "local function swapBody(character, player, desc)", "\nfunction BlockyBody.swap(character)")
        guards = swap_body.split("player.Parent ~= Players or not character.Parent or player.Character ~= character")
        self.assertGreaterEqual(len(guards), 3, "swapBody needs a guard before and after building the R6 model")
        first_model = swap_body.index("local model = r6ModelFrom(desc)")
        self.assertLess(swap_body.index("player.Character ~= character"), first_model,
                        "swapBody must refuse a stale character before building a model")
        after_model = swap_body.index("model:Destroy()\n\t\treturn nil")
        parent_line = swap_body.index("model.Parent = character.Parent or workspace")
        self.assertLess(after_model, parent_line, "a stale model must be destroyed before it is parented")
        self.assertNotIn("Enum.HumanoidRigType.R15", code)

    def test_movefeel_finds_the_r6_shoulders_without_a_removed_movepose_bind(self) -> None:
        code = strip_comments(text(MOSES))
        self.assertNotIn("MovePose.bind", code, "MoveFeel still calls the removed MovePose.bind seam")
        self.assertNotIn("MovePose.baseC0", code, "MoveFeel still reads the removed MovePose.baseC0 table")
        self.assertIn("local function r6Shoulders(character)", code)
        self.assertIn('item.Name == "Left Shoulder"', code)
        self.assertIn('item.Name == "Right Shoulder"', code)
        self.assertNotIn('item.Name == "LeftShoulder"', code)
        self.assertNotIn('item.Name == "RightShoulder"', code)
        self.assertIn("local left, right = r6Shoulders(character)", code)
        self.assertIn("armState.baseLeft = if left then left.C0 else nil", code)
        self.assertIn("armState.baseRight = if right then right.C0 else nil", code)

    def test_respawn_clears_a_stale_stance_before_the_spawn_settle_wait(self) -> None:
        raw = text(MOVES)
        code = strip_comments(raw)
        start_at = code.index("player.CharacterAdded:Connect(function(character)", code.index("local function resetSpawn()"))
        added = code[start_at:code.index("player.CharacterRemoving:Connect", start_at)]
        wait = added.index("task.wait(0.6)")
        reset = added.index('requestStance("stand")')
        stance = added.index('player:SetAttribute("HG_Stance", "stand")')
        climb = added.index('player:SetAttribute("HG_Climb", false)')
        char_stance = added.index('character:SetAttribute("HG_Stance", "stand")')
        self.assertLess(reset, wait)
        self.assertLess(stance, wait)
        self.assertLess(climb, wait)
        self.assertLess(char_stance, wait)
        self.assertLess(wait, added.index("resetSpawn()"))


if __name__ == "__main__":
    unittest.main()
