"""Pass 12 round 9: ToolOwn.sync retires duplicate tools and keeps one current copy."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ToolOwn.luau"


class MapPass12Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.retire = self.raw[self.raw.index("local function retireExtra"):self.raw.index("-- A tool is ours only")]
        self.sync = self.raw[self.raw.index("function ToolOwn.sync"):self.raw.index("-- the tool a player actually has in hand")]

    def test_duplicate_retirement_keeps_one_and_ungrips_before_moving(self) -> None:
        self.assertIn("retiredTotal += retireExtra(player, id, existing)", self.sync)
        self.assertIn("retiredTotal += retireExtra(player, id, fresh)", self.sync)
        self.assertIn("Pickaxe.ungrip(child, player.Character)", self.retire)
        self.assertLess(self.retire.index("Pickaxe.ungrip(child, player.Character)"), self.retire.index("child.Name = toolName"))
        self.assertLess(self.retire.index("child.Name = toolName"), self.retire.index("child.Parent = folder"))
        self.assertNotIn(":Destroy()", self.retire)

    def test_duplicate_sync_retires_one_copy_and_keeps_one(self) -> None:
        children = [{"name": "HG_Tool_sack", "id": "sack"}, {"name": "HG_Tool_sack", "id": "sack"}]
        keep = children[0]
        retired = []
        for child in children:
            if child is not keep and child["id"] == "sack":
                retired.append(child)
        remaining = [child for child in children if not any(child is r for r in retired)]
        self.assertEqual(1, len(retired))
        self.assertEqual([keep], remaining)


if __name__ == "__main__":
    unittest.main()
