"""R6 rebuild audit round 5: FootIK cleanup/fade and stance writer ordering/death state.

Source checks only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
FOOT = SRC / "client" / "FootIK.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"


class R6Round5Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.foot = FOOT.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")

    def test_footik_refuses_a_dead_body_and_stops_on_death(self) -> None:
        start = self.foot[self.foot.index("function FootIK.start(character)"):
                         self.foot.index("function FootIK.stop(character)")]
        dead = start.index('if humanoid.Health <= 0 then')
        self.assertIn('return nil, "dead"', start[dead:dead + 80])
        self.assertLess(dead, start.index("FootIK.stop(character)"), "dead guard must run before building state")
        heartbeat = start[start.index("state.connection ="):]
        check = heartbeat.index("state.humanoid.Health <= 0")
        stop = heartbeat.index("FootIK.stop(character)")
        loop = heartbeat.index("for _, leg in ipairs(FootIK.LEGS)")
        self.assertLess(check, stop)
        self.assertLess(stop, loop, "death must stop before stepping a leg")

    def test_footik_fade_out_follows_the_current_foot_not_the_old_step_target(self) -> None:
        step = self.foot[self.foot.index("function FootIK.step(state, leg, dt: number): boolean"):
                        self.foot.index("function FootIK.start(character)")]
        climb = step.index("if wanted == 1 then")
        asleep = step.index("elseif wanted == state[leg.name", climb)
        fade = step.index("target.CFrame = if footFrameOk then footCFrame", asleep)
        self.assertLess(asleep, fade, "fade-out branch must move the target after the asleep guard")
        self.assertLess(fade, step.index("local weight = state[leg.name", fade),
                        "target follows the foot before the weight fade")
        self.assertIn("old step target", step[asleep:fade])

    def test_footik_has_no_r15_part_names_or_joint_writes(self) -> None:
        code = "\n".join(line.split("--")[0] for line in self.foot.splitlines())
        for gone in ("LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot"):
            self.assertNotIn(gone, code)
        for gone in ("joint.C0", "joint.C1", "Transform ="):
            self.assertNotIn(gone, code)
        self.assertIn('joint:IsA("Motor6D")', code)

    def test_stance_writer_runs_after_pickaxe_and_publishes_stand_on_death(self) -> None:
        self.assertIn("StancePoseRunner.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 11", self.stance)
        self.assertIn("PickaxeSwing (+10)", self.stance)
        frame = self.stance[self.stance.index("local function frame(_dt)"):self.stance.index("player.CharacterRemoving:Connect")]
        dead = frame.index("humanoid.Health <= 0")
        restore = frame.index("restorePose(state)", dead)
        publish = frame.index('publish(state, "stand")', dead)
        self.assertLess(dead, restore)
        self.assertLess(restore, publish, "death must restore the pose and publish stand attributes")
        self.assertIn('publish(state, "stand")', frame)
        for gone in ("UpperTorso", "LowerTorso", "LeftUpperLeg", "RightUpperLeg"):
            self.assertNotIn(gone, self.stance)


if __name__ == "__main__":
    unittest.main()
