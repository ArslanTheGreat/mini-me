"""One blocky body for every player: the server guard (pass 168).

Three proofs, one per rule the owner set:
  1. a character with a Humanoid and a RightHand gets the smile face and the hip height;
  2. a character with no Humanoid or no RightHand is refused by name, and nothing on it changes;
  3. `Config.BLOCKY_BODY = false` changes nothing at all.
No dummy rig: the rules are read from the module's own source, in the order the server runs them.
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

    def test_a_body_with_a_humanoid_and_a_hand_gets_the_face_and_the_hip_height(self) -> None:
        self.assertIn("humanoid.HipHeight = Config.body.hipHeight", self.body,
                      "the hip height is not pinned from Config")
        self.assertIn('local rightHand = character:FindFirstChild("RightHand")', self.body,
                      "the module never looks for the hand a tool grips")
        self.assertIn('face.Name = "face"', self.body, "the head decal is not named face")
        self.assertIn("face.Texture = Config.body.faceTexture", self.body,
                      "the smile texture is not the one in Config")
        self.assertIn("face.Parent = head", self.body, "the face decal is not put on the head")
        # the grip the pickaxe welds through is present after the call
        self.assertIn('hand:FindFirstChild("RightGripAttachment")', self.body,
                      "the module does not keep RightGripAttachment")
        self.assertIn('grip.Name = "RightGripAttachment"', self.body,
                      "a missing RightGripAttachment is never replaced")
        # signed in one place, and never a description apply (it puts the default face back)
        self.assertIn("StarterPlayer.LoadCharacterAppearance = false", self.body,
                      "the platform can still draw the player's own avatar")
        self.assertNotIn("ApplyDescription", self.body,
                         "a description apply puts the default face back")
        # one number, one place
        self.assertRegex(self.config, r"Config\.BLOCKY_BODY = true")
        hip = re.search(r"hipHeight = ([\d.]+)", self.config)
        self.assertIsNotNone(hip, "Config has no hip height")
        self.assertEqual(2.0, float(hip.group(1)), "the hip height is not the 2.0 read off the R15 rig")
        self.assertIn("faceTexture = 'rbxasset://textures/face.png'", self.config)

    def test_a_body_with_no_humanoid_or_no_hand_is_refused_by_name_and_untouched(self) -> None:
        self.assertIn('return refuse(character, "no Humanoid")', self.body,
                      "a body with no Humanoid is not refused by name")
        self.assertIn('return refuse(character, "no RightHand")', self.body,
                      "a body with no RightHand is not refused by name")
        self.assertIn('warn(string.format("[BlockyBody] refused %s: %s", name, why))', self.body,
                      "the refusal is not loud")
        # the named refusal is a warn and a return, and writes nothing
        refusal = self.body[self.body.index("local function refuse"):self.body.index("local function setFace")]
        self.assertNotIn("Instance.new", refusal, "a refusal creates something")
        self.assertNotIn(".Parent =", refusal, "a refusal parents something")
        self.assertNotIn("HipHeight", refusal, "a refusal writes the hip height")
        # every check sits before the first write, so a refused body is left exactly as it was
        apply = self.function("apply")
        first_write = min(apply.index("humanoid.HipHeight ="), apply.index("setFace(head)"),
                          apply.index("keepGrip(rightHand)"))
        for reason in ('"no character"', '"no Humanoid"', '"no RightHand"', '"no Head"'):
            self.assertLess(apply.index(reason), first_write,
                            "%s is checked after the body was already changed" % reason)

    def test_the_off_switch_changes_nothing_at_all(self) -> None:
        self.assertRegex(self.config, r"Config\.BLOCKY_BODY = true",
                         "the switch the owner turns is not in Config")
        for name in ("start", "apply", "stop"):
            block = self.function(name)
            guard = block.index("if not Config.BLOCKY_BODY then")
            self.assertGreater(guard, block.index("function BlockyBody.%s(" % name),
                               "the switch is not read by %s" % name)
            # nothing is created, connected or written before the switch is read
            for write in ("Instance.new", ":Connect(", "LoadCharacterAppearance =", "HipHeight ="):
                index = block.find(write)
                if index != -1:
                    self.assertLess(guard, index,
                                    "%s happens in %s even when the switch is off" % (write, name))
        lines = [line.strip() for line in self.function("apply").splitlines() if line.strip()]
        self.assertEqual("if not Config.BLOCKY_BODY then", lines[1],
                         "the switch is not the first thing apply does")
        self.assertEqual('return false, "off"', lines[2],
                         "apply does not stop on the switch")
        # start returns before the platform is touched, and says why
        self.assertIn('log("off: Config.BLOCKY_BODY is false, the player\'s own avatar comes back")',
                      self.function("start"))
        self.assertIn("return false", self.function("start"))


if __name__ == "__main__":
    unittest.main()
