"""Pass 3 round 1: the five-seam guide step counts only real seams broken after it opens."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDANCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass3Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUIDANCE.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())

    def test_five_seams_step_has_its_own_count_and_accurate_line(self) -> None:
        self.assertIn('line = "Break five real seams with it."', self.code)
        self.assertNotIn('line = "Break one real seam with it."', self.code)
        self.assertIn("stepBreaks = 0,", self.code)
        self.assertIn('elseif step.key == "five_seams" then\n\t\treturn math.min(s.stepBreaks or 0, step.goal)', self.code)
        self.assertIn('if s.step <= #STEPS and STEPS[s.step].key == "five_seams" then\n\t\t\ts.stepBreaks = 0', self.code)
        seam = self.code[self.code.index("function Guidance.seamBroke(player: Player, tier: string)"):
                         self.code.index("function Guidance.coreTaken(player: Player)")]
        self.assertIn('local step = STEPS[s.step]', seam)
        self.assertIn('if step and step.key == "five_seams" then', seam)
        self.assertIn("s.stepBreaks = (s.stepBreaks or 0) + 1", seam)

    def test_starter_break_does_not_prefill_five_seams(self) -> None:
        state = {"step": 1, "accepted": True, "breaks": 0, "stepBreaks": 0, "taken": 0, "cut": 0, "bought": 0}
        keys = ["first_seam", "take_core", "cut_core", "buy_pick", "five_seams", "dark_tier"]
        goals = [1, 1, 1, 1, 5, 1]
        rewards = [250, 0, 0, 25, 15, 20]
        paid = []

        def have(step):
            key = keys[step - 1]
            if key == "first_seam":
                return state["breaks"]
            if key == "five_seams":
                return state["stepBreaks"]
            if key == "take_core":
                return state["taken"]
            if key == "cut_core":
                return state["cut"]
            if key == "buy_pick":
                return state["bought"]
            return 1

        def advance(event=None):
            while state["step"] <= len(keys):
                i = state["step"]
                if event == "seam" and keys[i - 1] == "five_seams":
                    state["stepBreaks"] += 1
                event = None
                if have(i) < goals[i - 1] or not state["accepted"]:
                    break
                paid.append((keys[i - 1], rewards[i - 1]))
                state["step"] += 1
                if state["step"] <= len(keys) and keys[state["step"] - 1] == "five_seams":
                    state["stepBreaks"] = 0
                state["accepted"] = False

        # Starter rock breaks: first seam pays and the next step is offered.
        state["breaks"] += 1
        advance("seam")
        self.assertEqual([("first_seam", 250)], paid)
        self.assertEqual(2, state["step"])
        # Take, cut, buy advance through the chain; five_seams opens at 0 of 5.
        for key, field in (("take_core", "taken"), ("cut_core", "cut"), ("buy_pick", "bought")):
            state["accepted"] = True
            state[field] = 1
            advance()
        self.assertEqual(5, state["step"])
        self.assertEqual("five_seams", keys[state["step"] - 1])
        self.assertEqual(0, state["stepBreaks"], "starter rock must not prefill the five-seam step")
        # Four real seams do not finish it; the fifth does and pays once.
        for _ in range(4):
            state["accepted"] = True
            advance("seam")
        self.assertEqual(5, state["step"])
        self.assertEqual(4, state["stepBreaks"])
        self.assertNotIn(("five_seams", 15), paid)
        advance("seam")
        self.assertEqual(6, state["step"])
        self.assertIn(("five_seams", 15), paid)
        self.assertEqual(1, paid.count(("five_seams", 15)))

    def test_first_rock_and_first_reward_paths_are_unchanged(self) -> None:
        self.assertIn('key = "first_seam"', self.code)
        self.assertIn("reward = 250,", self.code)
        self.assertIn("glimmer = 20,", self.code)
        self.assertIn("if (step.reward or 0) > 0 and not partial.dust then", self.code)
        self.assertIn('if step.glimmer then', self.code)
        self.assertNotIn("SwingTrail", self.code)
        self.assertNotIn("Aura", self.code)


if __name__ == "__main__":
    unittest.main()
