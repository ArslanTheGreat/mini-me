"""Movement audit pass 2 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Reads the fixed modules, the locked baseline, the corrected round 17 reversal rule, the
sprint lean conflict record, the joint writer order and docs/MOVEMENT-AUDIT-PASS2.md.
No Studio and no Play claim: every row in pass 2 is TEST ONLY.
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
LOCOMOTION = SRC / "client" / "Locomotion.luau"
DOC = ROOT / "docs" / "MOVEMENT-AUDIT-PASS2.md"
PASS1 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS1.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass2Test(unittest.TestCase):
    def test_the_fix_modules_are_in_the_tree_and_the_baseline_is_unchanged(self) -> None:
        self.assertTrue(STRIDE.is_file(), "client/MoveStride.luau is missing")
        pose = code(POSE.read_text(encoding="utf-8"))
        self.assertRegex(pose, r"MovePose\.STRIDE = \{\s*walk = 4\.08,\s*sprint = 5\.02\s*\}")
        self.assertRegex(pose, r"MovePose\.GAIT = \{\s*reach = 2\.0,\s*stance = 0\.5,\s*lift = 55\s*\}")
        self.assertIn('WaitForChild("MoveStride")', LOCOMOTION.read_text(encoding="utf-8"))
        self.assertTrue(BACK_NOTE.is_file(), "docs/BACK-REVERSAL-NOTE.md is missing")
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline (walk 18, sprint 26, turn, walkReverse, "
                         "rigidity, walk clip id) must stay unchanged")

    def test_the_back_reversal_rule_is_the_locked_v635_rule(self) -> None:
        note = BACK_NOTE.read_text(encoding="utf-8")
        self.assertIn("180 degrees by design", note)
        self.assertIn("no sustained 46 degree off-travel residual", note)
        self.assertIn("No reversal code change is made here", note)
        runbook = RUNBOOK.read_text(encoding="utf-8")
        self.assertNotIn("Result rule: PASS when reversal angle is 0 degrees off travel", runbook,
                         "the wrong round 17 check rule is still in the runbook")
        self.assertIn("no sustained 46 degree off-travel residual", runbook)
        self.assertIn("Steady backpedal 180 degrees facing-vs-travel is expected", runbook)
        self.assertIn("docs/BACK-REVERSAL-NOTE.md", runbook)
        self.assertTrue(PASS1.is_file())
        self.assertIn("Movement audit pass 1", PASS1.read_text(encoding="utf-8"))

    def test_the_move_pose_doc_matches_the_fixed_gait(self) -> None:
        text = MOVE_DOC.read_text(encoding="utf-8")
        self.assertIn("**2.0 studs**", text)
        self.assertIn("**55 degrees**", text)
        self.assertIn("4.41 cycles a second at walk (0.227 s)", text)
        self.assertIn("5.18 at sprint (0.193 s)", text)
        self.assertNotIn("**2.6 studs**", text, "the old 2.6 reach is still documented")
        self.assertNotIn("`2 * stride`", text, "the old doubled cycle distance is still documented")
        self.assertIn("Only the two hips are written on the player rig", text)

    def test_the_sprint_lean_conflict_is_recorded_but_not_resolved(self) -> None:
        pose = code(POSE.read_text(encoding="utf-8"))
        found = re.search(r"MovePose\.LEAN = \{\s*walk = (\d+),\s*sprint = (\d+)\s*\}", pose)
        self.assertIsNotNone(found, "MovePose.LEAN is not in the module")
        self.assertEqual(("3", "8"), (found.group(1), found.group(2)),
                         "the rig's sprint lean stays the recorded 8 degree number; the owner decides the conflict")
        self.assertIn("MovePose.SPRINT_GEAR = 25.5", pose)
        self.assertRegex(pose, r"sprint = 0\.45")
        conflict = LEAN_CONFLICT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "12 ±4", "Recommendation"):
            self.assertIn(needle, conflict)
        report = DOC.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "15"):
            self.assertIn(needle, report, "pass 2 must record both lean reads and the Play 15 degree read")

    def test_the_stride_writer_runs_after_every_other_joint_writer(self) -> None:
        priorities = {}
        for path in sorted(SRC.rglob("*.luau")):
            found = re.findall(r"RenderPriority\.Character\.Value\s*\+\s*(\d+)", path.read_text(encoding="utf-8"))
            if found:
                priorities[path.name] = max(int(value) for value in found)
        self.assertEqual(12, priorities.get("MoveStride.luau"))
        self.assertEqual(13, priorities.get("PickaxeCarry.luau"))
        for name, value in priorities.items():
            if name not in ("MoveStride.luau", "PickaxeCarry.luau"):
                self.assertLess(value, 12, f"{name} runs at or after MoveStride and could overwrite the hips")
        stride = code(STRIDE.read_text(encoding="utf-8"))
        for name in ("MoveFeel", "StancePoseRunner"):
            self.assertIn(name, STRIDE.read_text(encoding="utf-8"))

    def test_the_direction_stride_rows_are_wired_and_documented(self) -> None:
        stride = code(STRIDE.read_text(encoding="utf-8"))
        self.assertIn('character:GetAttribute("HG_PoseDirection")', stride)
        self.assertIn("MovePose.strideScaleFor(direction)", stride)
        self.assertIn('MoveStride.DIRECTION_FALLBACK = "forward"', stride)
        text = MOVE_DOC.read_text(encoding="utf-8")
        self.assertNotIn("uses the forward stride for every gait direction", text,
                         "docs/MOVE-POSE.md still says the direction stride rows are unwired")
        self.assertIn("DIRECTION_STRIDE_FALLBACK", text)
        self.assertIn("HG_PoseDirection", text)
        report = DOC.read_text(encoding="utf-8")
        self.assertIn("Direction stride kept rows wired", report,
                      "docs/MOVEMENT-AUDIT-PASS2.md needs the follow-up open note")

    def test_the_pass2_report_has_twenty_rounds_with_the_loop_labels(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS2.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")


if __name__ == "__main__":
    unittest.main()
