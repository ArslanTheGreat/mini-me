"""R6 rebuild audit round 2: movement runner cleanup, R6 foot IK, retired HGFootIK.

Source-level guards only. No Studio or Play read exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
FOOT = SRC / "client" / "FootIK.luau"
HG = SRC / "client" / "HGFootIK.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def block(source: str, start: str, end: str) -> str:
    at = source.index(start)
    return source[at:source.index(end, at)]


class R6Round2Audit(unittest.TestCase):
    def test_move_runner_detach_cleans_turn_constraint_and_fov_uses_dt(self) -> None:
        code = strip_comments(text(RUNNER))
        self.assertIn('runner["turn" .. "Attach"] = turnAttach', code)
        detach_at = code.index("function MovePoseRunner.detach(character)")
        detach = code[detach_at:code.index("\nfunction MovePoseRunner.tick", detach_at)]
        self.assertIn('align:Destroy(); runner["turn" .. "Align"] = nil', detach)
        self.assertIn('attach:Destroy(); runner["turn" .. "Attach"] = nil', detach)
        fov = block(code, "function MovePoseRunner.easeFov(", "\nlocal function publish")
        self.assertIn("function MovePoseRunner.easeFov(character, state, dt)", code)
        self.assertIn("MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)", fov)
        self.assertIn("if type(fov0) ~= \"number\" or fov0 ~= fov0 or math.abs(fov0) == math.huge then fov0 = MovePose.FOV.base end", fov)
        self.assertIn("MovePoseRunner.easeFov(runner.character, runner.state, dt)", code)
        self.assertNotIn("MovePoseRunner.easeFov(runner.character, runner.state)\n", code)

    def test_attach_retry_stops_when_the_character_is_gone_or_replaced(self) -> None:
        code = strip_comments(text(RUNNER))
        retry = block(code, "local function attachWithRetry(character, player)", "\nlocal function watchPlayer")
        self.assertIn("if not character or not character.Parent or (player and player.Character ~= character) then", retry)
        self.assertIn("return", retry)
        self.assertIn("task.defer(attachWithRetry, character, player)", code)
        self.assertIn("task.defer(attachWithRetry, player.Character, player)", code)

    def test_foot_ik_is_r6_only_and_cleans_partial_setup(self) -> None:
        code = strip_comments(text(FOOT))
        for gone in ("LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg", "RightLowerLeg",
                     "RightFoot", "UpperLeg", "LowerLeg"):
            self.assertNotIn(gone, code, "FootIK still names an R15 part: " + gone)
        self.assertIn('part = "Left Leg"', code)
        self.assertIn('joint = "Left Hip"', code)
        self.assertIn('part = "Right Leg"', code)
        self.assertIn('joint = "Right Hip"', code)
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", code)
        self.assertIn("local foot = character:FindFirstChild(leg.part)", code)
        self.assertIn("local joint = torso:FindFirstChild(leg.joint)", code)
        start_at = code.index("function FootIK.start(character)")
        start = code[start_at:code.index("function FootIK.stop", start_at)]
        self.assertLess(start.index("states[character] = state"), start.index("for _, leg in ipairs(FootIK.LEGS)"),
                        "register the state before the loop so a partial failure can be cleaned")
        self.assertIn("FootIK.stop(character)", start[start.index("for _, leg in ipairs(FootIK.LEGS)"):])
        self.assertIn("control.ChainRoot = torso", start)
        self.assertIn("control.EndEffector = foot", start)
        for gone in (".C0 =", ".C1 =", ".Transform ="):
            self.assertNotIn(gone, code, "FootIK must use IKControl targets, not a joint write: " + gone)

    def test_hg_foot_ik_has_no_limb_c0_writer_or_frame_loop(self) -> None:
        raw = text(HG)
        code = strip_comments(raw)
        for gone in ("Instance.new", "Motor6D", ".C0 =", ".C1 =", "RenderStepped:Connect", "Heartbeat:Connect"):
            self.assertNotIn(gone, code, "retired HGFootIK still has a writer or loop: " + gone)
        self.assertIn('return "HGFootIK retired"', code)


if __name__ == "__main__":
    unittest.main()
