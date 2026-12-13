"""One blocky body for every player: the shipped guard (pass 171).

Three proofs, one per rule the owner set:
  1. a spawned body gets the smile decal and the hip height from `Config.BLOCKY_BODY`;
  2. the right hand keeps the grip the pickaxe welds through;
  3. the one switch changes nothing at all.
No dummy rig: the rules are read from the module's own source, in the order the server runs it.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
BODY = SRC / "server" / "BlockyBody.luau"
CONFIG = SRC / "shared" / "Config.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


class BlockyBodyTest(unittest.TestCase):
    def setUp(self) -> None:
        self.body = text(BODY)
        self.config = text(CONFIG)

    def function(self, name: str) -> str:
        """The source of one top-level function, up to the next one."""
        start = self.body.index("function BlockyBody.%s(" % name)
        rest = self.body.find("\nfunction BlockyBody.", start + 10)
        return self.body[start:rest if rest != -1 else len(self.body)]

    def test_a_spawned_body_gets_the_smile_and_the_hip_height(self) -> None:
        dress = self.function("dress")
        self.assertIn('face = Instance.new("Decal")', dress, "the face is never made")
        self.assertIn('face.Name = "face"', dress, "the head decal is not named face")
        self.assertIn("face.Texture = BlockyBody.FACE", dress, "the smile texture is not the one the module reads")
        self.assertIn("humanoid.HipHeight = BlockyBody.HIP_HEIGHT", dress,
                      "the hip height is not pinned on every spawn")
        self.assertIn("BlockyBody.HIP_HEIGHT = BODY.hipHeight or 2.0", self.body)
        # one number, one place, and only one switch for it
        block = re.search(r"Config\.BLOCKY_BODY = \{(.*?)\n\}", self.config, re.S)
        self.assertIsNotNone(block, "Config has no BLOCKY_BODY table")
        self.assertIn("hipHeight = 2.0", block.group(1))
        self.assertIn('face = "rbxasset://textures/face.png"', block.group(1))
        self.assertIn("enabled = true", block.group(1))
        self.assertEqual(1, self.config.count("Config.BLOCKY_BODY ="), "the switch is written twice")
        # a description apply would put the default face back
        self.assertNotIn("ApplyDescription", self.body)
        self.assertIn("StarterPlayer.LoadCharacterAppearance = false", self.body,
                      "the platform can still draw the player's own avatar")

    def test_the_right_hand_keeps_the_grip_the_pickaxe_welds_through(self) -> None:
        dress = self.function("dress")
        self.assertIn('character:FindFirstChild("RightHand")', dress, "the module never looks for the hand")
        self.assertIn('hand:FindFirstChild("RightGripAttachment")', dress, "the grip is not checked")
        self.assertIn('grip.Name = "RightGripAttachment"', dress, "a missing grip is never replaced")
        self.assertIn("grip.Parent = hand", dress)
        # the body is dressed, not rebuilt: no joint, Motor6D or scale write in the code
        code = "\n".join(line for line in self.body.splitlines() if not line.strip().startswith("--"))
        for forbidden in ("Motor6D", ".Joint", ".Size =", ".Scale ="):
            self.assertNotIn(forbidden, code, "the guard changes the rig's %s" % forbidden)

    def test_the_switch_changes_nothing_at_all(self) -> None:
        start = self.function("start")
        guard = start.index("if BODY.enabled == false then")
        self.assertLess(guard, start.index("StarterPlayer.LoadCharacterAppearance = false"),
                        "the appearance is switched off before the switch is read")
        self.assertLess(guard, start.index(":Connect("), "a connection is made while the switch is off")
        self.assertIn("return false", start[guard:], "a disabled body still starts")
        # dress is only reached through start, so one switch covers every spawn
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("BlockyBody.dress(player.Character)", start)


if __name__ == "__main__":
    unittest.main()
