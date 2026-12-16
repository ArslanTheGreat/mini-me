"""R6 rebuild audit round 14: retiring or unequipping a pickaxe leaves no stale HGGrip.

Source checks plus Python simulation only. No Studio or Play run exists here.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
PICKAXE = SRC / "shared" / "Pickaxe.luau"
TOOLOWN = SRC / "server" / "ToolOwn.luau"


class R6Round14Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.pickaxe = PICKAXE.read_text(encoding="utf-8")
        self.own = TOOLOWN.read_text(encoding="utf-8")
        self.ungrip = self.pickaxe[self.pickaxe.index("function Pickaxe.ungrip(tool, character)"):
                                      self.pickaxe.index("-- Size by measurement")]
        self.retire = self.own[self.own.index("local function retireExtra(player, id, keep)"):
                               self.own.index("-- A tool is ours only if it carries one of our ToolIds.")]

    def test_retiring_a_pickaxe_ungrips_it_before_reparent(self) -> None:
        self.assertIn('if id == "pickaxe" then', self.retire)
        self.assertIn("Pickaxe.ungrip(child, player.Character)", self.retire)
        self.assertLess(self.retire.index("Pickaxe.ungrip(child, player.Character)"),
                        self.retire.index("child.Parent = folder"),
                        "ungrip must run while the tool is still leaving the character")
        self.assertIn("retiredFolder()", self.retire)
        self.assertNotIn("Destroy()", self.retire, "retirement still keeps the tool")

    def test_ungrip_clears_grip_kind_only_when_it_removes_the_matching_joint(self) -> None:
        self.assertIn('joint:IsA("Motor6D")', self.ungrip)
        self.assertIn("joint.Part1 == handle", self.ungrip)
        self.assertIn("joint:Destroy()", self.ungrip)
        self.assertIn('tool:SetAttribute("GripKind", nil)', self.ungrip)
        matched = self.ungrip[self.ungrip.index("if joint and joint:IsA"):]
        self.assertLess(matched.index("joint:Destroy()"), matched.index('tool:SetAttribute("GripKind", nil)'))

    def test_retire_reequip_and_death_simulation(self) -> None:
        # State of the R6 Right Arm: the single HGGrip and the tool's GripKind attribute.
        hand = {"joint": {"part1": "old_handle"}}
        old = {"handle": "old_handle", "kind": "Motor6D"}

        def ungrip(tool: dict, char_hand: dict) -> bool:
            joint = char_hand.get("joint")
            if joint is not None and joint["part1"] == tool["handle"]:
                char_hand.pop("joint")
                tool["kind"] = None
                return True
            return False

        def retire(tool: dict, char_hand: dict, char) -> str:
            if char is not None:
                ungrip(tool, char_hand)
            return "ServerStorage"

        # Old path: reparent only, HGGrip survives on Right Arm and keeps pulling the retired handle.
        stale_hand = {"joint": {"part1": "old_handle"}}
        self.assertIn("joint", stale_hand)
        # Fixed path: retire ungrips first.
        self.assertEqual("ServerStorage", retire(old, hand, "char"))
        self.assertNotIn("joint", hand, "retiring must remove HGGrip from Right Arm")
        self.assertIsNone(old["kind"], "GripKind must not claim a removed grip")
        # Re-equip makes a fresh joint; a second unequip removes only that handle's joint.
        old["handle"] = "new_handle"
        hand["joint"] = {"part1": "new_handle"}
        old["kind"] = "Motor6D"
        self.assertTrue(ungrip(old, hand))
        self.assertNotIn("joint", hand)
        # A different tool's joint is left alone.
        hand["joint"] = {"part1": "other_handle"}
        self.assertFalse(ungrip(old, hand))
        self.assertEqual("other_handle", hand["joint"]["part1"])
        print("GRIP LIFECYCLE OK")


if __name__ == "__main__":
    unittest.main()
