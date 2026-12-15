"""Real R6 avatar guard (replaces the pass 171 blocky R15 body).

Three proofs, one per rule:
  1. the black `StarterCharacter` is removed and the platform's appearance loader is on;
  2. the guard never writes face, body, clothes, accessories or `HipHeight` (R6 uses 0);
  3. the one switch off changes nothing and `dress` leaves the stock R6 rig alone.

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


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


class BlockyBodyTest(unittest.TestCase):
    def setUp(self) -> None:
        self.body = text(BODY)
        self.code = strip_comments(self.body)
        self.config = text(CONFIG)

    def function(self, name: str) -> str:
        """The source of one top-level function, up to the next one."""
        start = self.body.index("function BlockyBody.%s(" % name)
        rest = self.body.find("\nfunction BlockyBody.", start + 10)
        return self.body[start:rest if rest != -1 else len(self.body)]

    def test_real_avatar_loads_in_r6_without_the_black_starter_rig(self) -> None:
        start = self.function("start")
        self.assertIn("StarterPlayer.LoadCharacterAppearance = true", start,
                      "the platform must load the player's own avatar look")
        self.assertNotIn("LoadCharacterAppearance = false", self.code)
        self.assertIn('StarterPlayer:FindFirstChild("StarterCharacter")', start,
                      "the all-black starter rig must be removed")
        self.assertIn("blocked:Destroy()", start)
        self.assertIn("player:LoadCharacter()", start, "a character already spawned from the template is refreshed")
        self.assertLess(start.index("blocked:Destroy()"), start.index("Players.PlayerAdded:Connect(hook)"),
                        "the starter rig must go before players spawn")

    def test_no_face_body_colour_clothes_or_hipheight_writes(self) -> None:
        for forbidden in ('Instance.new("Decal")', "face.Texture", "ApplyDescription", "AddAccessory",
                          "BodyColors", ".Shirt", ".Pants", "Humanoid.HipHeight =", "RightGripAttachment"):
            self.assertNotIn(forbidden, self.code, "real avatar guard must not write " + forbidden)
        self.assertIn("HipHeight", self.body,
                      "the comment must keep recording that R6 uses HipHeight 0, not the old R15 2.0")
        block = re.search(r"Config\.BLOCKY_BODY = \{(.*?)\n\}", self.config, re.S)
        self.assertIsNotNone(block, "Config has no BLOCKY_BODY table")
        self.assertIn("enabled = true", block.group(1))

    def test_dress_checks_r6_and_leaves_the_body_alone(self) -> None:
        dress = self.function("dress")
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", dress,
                      "dress must accept only the stock R6 avatar")
        self.assertIn("return false", dress)
        self.assertIn("return true", dress)
        for forbidden in ("Motor6D", ".Joint", ".Size =", ".Scale ="):
            self.assertNotIn(forbidden, self.code, "the guard changes the rig's %s" % forbidden)
        self.assertIsNone(re.search(r"\.Parent\s*=(?!=)", self.code), "the guard must not reparent the rig")
        start = self.function("start")
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("BlockyBody.dress(player.Character)", start)

    def test_the_switch_changes_nothing_at_all(self) -> None:
        start = self.function("start")
        guard = start.index("if BODY.enabled == false then")
        self.assertLess(guard, start.index("StarterPlayer.LoadCharacterAppearance = true"),
                        "the appearance is switched on before the switch is read")
        self.assertLess(guard, start.index(":Connect("), "a connection is made while the switch is off")
        self.assertIn("return false", start[guard:], "a disabled guard still starts")
        self.assertIn("BlockyBody.dress(character)", start)
        self.assertIn("BlockyBody.dress(player.Character)", start)


if __name__ == "__main__":
    unittest.main()
