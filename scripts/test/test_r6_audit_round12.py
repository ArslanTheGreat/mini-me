"""R6 rebuild audit round 12: FootIK keeps a planted foot planted and does not flicker on slopes or stairs.

Source checks plus Python simulation only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
FOOT = SRC / "client" / "FootIK.luau"


class R6Round12Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.foot = FOOT.read_text(encoding="utf-8")
        self.step = self.foot[self.foot.index("function FootIK.step(state, leg, dt: number): boolean"):
                              self.foot.index("-- Turn foot planting on for one character.")]

    def test_planted_foot_keeps_ground_contact_when_plan_reads_flat(self) -> None:
        self.assertIn("function FootIK.airborne(stateName: any): boolean", self.foot)
        self.assertIn("function FootIK.planted(weight: number, reason: string?, airborne: boolean): boolean", self.foot)
        self.assertIn('return weight > 0 and reason == "flat" and not airborne', self.foot)
        self.assertIn("local weightNow = tonumber(state[leg.name .. \"Weight\"]) or 0; if weightNow ~= weightNow or math.abs(weightNow) == math.huge then weightNow = 0 end; state[leg.name .. \"Weight\"] = weightNow", self.step)
        self.assertIn("local airborne = state.humanoid ~= nil and FootIK.airborne(state.humanoid:GetState())", self.step)
        self.assertIn("if airborne then", self.step)
        self.assertIn("if delta == nil and groundY ~= nil and FootIK.planted(weightNow, reason, airborne) then", self.step)
        # Pass 26 round 7 (68193739): step sanitizes the stored sole first, so the planted branch adds the finite sole.
        self.assertIn("if type(sole) ~= \"number\" or sole ~= sole or math.abs(sole) == math.huge then sole = FootIK.SOLE end", self.step)
        self.assertIn("delta = (groundY + sole) - to.Y", self.step)
        self.assertIn("elseif wanted == state[leg.name .. \"Weight\"] and state[leg.name .. \"Weight\"] == 0 then", self.step)
        self.assertIn("return false", self.step)

    def test_stair_and_slope_frames_stay_planted_without_the_old_flicker(self) -> None:
        tolerance = 0.05
        step_up = 1.20

        def plan(rest_y: float, ground_y: float, sole: float) -> tuple[float | None, str]:
            delta = (ground_y + sole) - rest_y
            if abs(delta) <= tolerance:
                return None, "flat"
            if delta > step_up or delta < -0.80:
                return None, "out of reach"
            return delta, "ok"

        def planted(weight: float, reason: str, airborne: bool) -> bool:
            return weight > 0 and reason == "flat" and not airborne

        def run(grounds: list[float], airborne: bool) -> tuple[list[float], float]:
            weight = 0.0
            foot_y = 3.15
            targets: list[float] = []
            for ground in grounds:
                delta, reason = plan(foot_y, ground, 0.15)
                if airborne:
                    delta = None
                elif delta is None and planted(weight, reason, airborne):
                    delta = (ground + 0.15) - foot_y
                wanted = 1 if delta is not None else 0
                if wanted == 1:
                    target = foot_y + delta
                    foot_y = target  # IK moves the foot onto its target before the next frame.
                    weight = min(1.0, weight + 1.0 / 0.12 / 60.0)
                else:
                    weight = max(0.0, weight - 1.0 / 0.12 / 60.0)
                    target = foot_y
                targets.append(target)
            return targets, weight

        # A 1.0 stair and a 0.5 slope with tiny height changes: once planted, the target stays at ground + sole.
        frames, weight = run([4.0] * 30, airborne=False)
        self.assertEqual([4.15] * 30, frames, "the planted stair target must not flicker back to the animated foot")
        self.assertAlmostEqual(1.0, weight)

        slope, _ = run([3.0, 3.0, 3.02, 3.04, 3.02, 3.0] * 4, airborne=False)
        self.assertTrue(all(abs(y - 3.15) <= 0.04 for y in slope[2:]),
                        "small slope changes stay near the same plant, not a pop")
        self.assertGreater(slope[0], 3.10)

        # Release remains: airborne frames and empty weight drop back toward animation.
        air, air_weight = run([4.0] * 20, airborne=True)
        self.assertLess(air_weight, 1.0)
        self.assertEqual(3.15, air[0], "airborne starts unplanted")

    def test_footik_keeps_r6_only_and_no_limb_c0_write(self) -> None:
        code = "\n".join(line.split("--")[0] for line in self.foot.splitlines())
        for gone in ("LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot"):
            self.assertNotIn(gone, code)
        for gone in ("joint.C0", "joint.C1", "Transform ="):
            self.assertNotIn(gone, code)
        self.assertIn('if humanoid.RigType ~= Enum.HumanoidRigType.R6 then', self.foot)
        self.assertIn("if humanoid.Health <= 0 then", self.foot)
        self.assertIn("control.SmoothTime = 0", self.foot)
        stop = self.foot[self.foot.index("function FootIK.stop(character)"):]
        for phrase in ("state.connection:Disconnect()", "control:Destroy()", "target:Destroy()", "states[character] = nil"):
            self.assertIn(phrase, stop)


if __name__ == "__main__":
    unittest.main()
