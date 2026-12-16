"""Clip 8860 pickaxe pose: shoulder pitch +60 / -30 / -30, contact roll -40, and no overhead swing.

Reads the live `Shared/PickaxeClip` keys and samples the same smoothstep the R6 route runs.
The Studio Play proof on commit 321abb99 measured shoulder C0 pitch 0 / +15 / -75 / -95 / 0
because the R6 sampler added the elbow fold to the shoulder pitch and stage 1 contact had
roll 0. Clip 8860 and `plans/CLIP-SPEC-v2.md` section 4 want +60 windup / -30 contact / -30
follow-through, roll -40 at contact, with the contact pose (row 7) carrying pick head +0.64
studs above the sole and +2.87 studs ahead of the hip line.
"""

from __future__ import annotations

import json
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"
SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
PROOF = ROOT / "captures" / "pickaxe-clip-8860" / "proof.json"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def stage1_keys(seed: str) -> dict[int, dict[str, float]]:
    strikes = seed[seed.index("PickaxeClip.STRIKES = {"):]
    stage1 = strikes[strikes.index("stage = 1"):strikes.index("stage = 2")]
    rows = {}
    for match in re.finditer(
        r"strikeKey\(\s*(\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*\)",
        stage1,
    ):
        frame, shoulder, roll, elbow, waist = (float(v) for v in match.groups())
        rows[int(frame)] = {
            "RightShoulder": shoulder,
            "RightShoulderRoll": roll,
            "RightElbow": elbow,
            "Waist": waist,
        }
    return rows


def sample_r6(keys: dict[int, dict[str, float]], frame: float, root_cap: float = 8.0) -> dict[str, float]:
    rows = sorted(keys.items())
    def row(k: dict[str, float]) -> dict[str, float]:
        return {
            "pitch": k["RightShoulder"],
            "roll": k["RightShoulderRoll"],
            "rootPitch": max(-root_cap, min(root_cap, k["Waist"])),
        }
    if frame <= rows[0][0]:
        return row(rows[0][1])
    if frame >= rows[-1][0]:
        return row(rows[-1][1])
    for (fa, a), (fb, b) in zip(rows, rows[1:]):
        if fa <= frame <= fb:
            span = fb - fa
            k = (frame - fa) / span if span > 0 else 1.0
            k = k * k * (3.0 - 2.0 * k)
            ra, rb = row(a), row(b)
            return {name: ra[name] + (rb[name] - ra[name]) * k for name in ra}
    raise AssertionError("frame outside keys")


def spec_swing_row(spec: str, row_number: int) -> dict[str, float]:
    lines = [line.strip() for line in spec.splitlines() if line.strip().startswith("|")]
    header = None
    for line in lines:
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        names = [cell.lower().replace("*", "").strip() for cell in cells]
        if header is None:
            if {"row", "shoulder pitch", "shoulder roll", "elbow", "wrist", "torso twist"} <= set(names):
                header = names
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        if int(cells[0].replace("*", "").strip()) == row_number:
            return {header[i]: float(cells[i].replace("+", "").replace("−", "-").replace("*", ""))
                    for i in range(len(header))}
    raise AssertionError("spec swing row %d missing" % row_number)


class PickaxePose8860Test(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = CLIP.read_text(encoding="utf-8")
        self.code = code_only(self.raw)
        self.keys = stage1_keys(self.raw)
        self.spec = SPEC.read_text(encoding="utf-8")

    def test_stage1_keys_are_the_clip_8860_rows_4_7_12(self) -> None:
        self.assertEqual({0, 4, 7, 12, 20}, set(self.keys))
        for frame in (4, 7, 12):
            spec = spec_swing_row(self.spec, frame)
            key = self.keys[frame]
            self.assertAlmostEqual(spec["shoulder pitch"], key["RightShoulder"], places=6,
                                   msg="frame %d shoulder pitch must match clip 8860 row %d" % (frame, frame))
            self.assertAlmostEqual(spec["shoulder roll"], key["RightShoulderRoll"], places=6)
            self.assertAlmostEqual(spec["elbow"], key["RightElbow"], places=6)
            self.assertAlmostEqual(spec["torso twist"], key["Waist"], places=6)

    def test_r6_shoulder_pitch_is_the_clip_pitch_not_shoulder_plus_elbow(self) -> None:
        formula = re.search(r"pitch\s*=\s*math\.clamp\(([^\n]+?),\s*-PickaxeClip\.PITCH_CAP_DEG", self.code)
        self.assertIsNotNone(formula, "R6 shoulder pitch formula missing")
        self.assertIn("k.RightShoulder", formula.group(1))
        self.assertNotIn("RightElbow", formula.group(1),
                         "R6 shoulder pitch must not add the elbow fold; the Play proof read -75 / -95")

        windup = sample_r6(self.keys, 4)
        contact = sample_r6(self.keys, 7)
        follow = sample_r6(self.keys, 12)
        self.assertAlmostEqual(60.0, windup["pitch"], places=6)
        self.assertAlmostEqual(-30.0, contact["pitch"], places=6)
        self.assertAlmostEqual(-30.0, follow["pitch"], places=6)
        self.assertAlmostEqual(0.0, windup["roll"], places=6)
        self.assertAlmostEqual(-40.0, contact["roll"], places=6)
        self.assertAlmostEqual(0.0, follow["roll"], places=6)
        self.assertAlmostEqual(8.0, contact["rootPitch"], places=6)
        self.assertAlmostEqual(8.0, follow["rootPitch"], places=6)

    def test_no_overhead_guard_keeps_the_chop_short_low_and_forward(self) -> None:
        # A big overhead swing would raise the shoulder past the clip's +60 chamber or drop the
        # contact/follow below the clip's -30. Every key and sampled frame stays inside that band.
        for frame, key in sorted(self.keys.items()):
            self.assertLessEqual(key["RightShoulder"], 60.0, "frame %d raises above the +60 chamber" % frame)
            self.assertGreaterEqual(key["RightShoulder"], -30.0, "frame %d goes below the -30 contact" % frame)
        for frame in range(0, 21):
            sample = sample_r6(self.keys, float(frame))
            self.assertLessEqual(sample["pitch"], 60.0 + 1e-9, "frame %d is an overhead swing" % frame)
            self.assertGreaterEqual(sample["pitch"], -30.0 - 1e-9, "frame %d goes past the -30 chop" % frame)

        # The contact row is the clip's row 7, whose pick head is +0.64 above the sole and
        # +2.87 ahead of the hip line (the proof target and the spec table agree).
        row7 = spec_swing_row(self.spec, 7)
        self.assertIn("+0.64", self.spec)
        self.assertIn("+2.87", self.spec)
        self.assertEqual(-30.0, row7["shoulder pitch"])
        self.assertEqual(-40.0, row7["shoulder roll"])
        proof = json.loads(PROOF.read_text(encoding="utf-8"))
        measured = proof["measured"]
        self.assertEqual(0.64, measured["pick_head_height_above_planted_sole_studs"]["clip_target_contact"])
        self.assertEqual(2.87, measured["pick_head_forward_of_hip_line_studs"]["clip_target_contact"])


if __name__ == "__main__":
    unittest.main()
