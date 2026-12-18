"""Clip 8860 pickaxe pose: shoulder pitch +60 / -30 / -30, contact roll -40, and no overhead swing.

Reads the live `Shared/PickaxeClip` keys and checks the source of the R6 sampler the swing runs;
when a `luau` binary is present it also executes the real module and reads the sampled pose.
The Studio Play proof on commit 321abb99 measured shoulder C0 pitch 0 / +15 / -75 / -95 / 0
because the R6 sampler added the elbow fold to the shoulder pitch and stage 1 contact had
roll 0. Clip 8860 and `plans/CLIP-SPEC-v2.md` section 4 want +60 windup / -30 contact / -30
follow-through, roll -40 at contact. Pass 332 also carries the clip's elbow -45, wrist +10
and torso twist +30 at row 7 in the R6 route sample, and the swing puts the twist on
`RootJoint` as yaw; stock R6 has no elbow or wrist joint, so those two are read-back values.
The clip-table row 7 target (pick head +0.64 studs above the sole and +2.87 studs ahead of
the hip line) is recorded in `captures/pickaxe-clip-8860/proof.json` and the spec; the stock
R6 reach is not computed here and still needs the real Studio Play re-read.
"""

from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"
CLIP = SRC / "PickaxeClip.luau"
SWING = SRC / "PickaxeSwing.luau"
PICKAXE = SRC / "Pickaxe.luau"
SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
PROOF = ROOT / "captures" / "pickaxe-clip-8860" / "proof.json"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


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


def wrist_keys(seed: str) -> dict[int, float]:
    block = seed[seed.index("PickaxeClip.WRIST_DEG = {"):]
    block = block[:block.index("\n}")]
    return {int(frame): float(value) for frame, value in
            re.findall(r"\[(\d+)\] = (-?\d+)", block)}


def sample_r6(keys: dict[int, dict[str, float]], frame: float, root_cap: float = 8.0,
              wrists: dict[int, float] | None = None) -> dict[str, float]:
    rows = sorted(keys.items())
    wrists = wrists or {}
    def row(f: float, k: dict[str, float]) -> dict[str, float]:
        return {
            "pitch": k["RightShoulder"],
            "roll": k["RightShoulderRoll"],
            "rootPitch": max(-root_cap, min(root_cap, k["Waist"])),
            "twist": k["Waist"],
            "elbow": k["RightElbow"],
            "wrist": wrists.get(int(f), 0.0),
        }
    if frame <= rows[0][0]:
        return row(rows[0][0], rows[0][1])
    if frame >= rows[-1][0]:
        return row(rows[-1][0], rows[-1][1])
    for (fa, a), (fb, b) in zip(rows, rows[1:]):
        if fa <= frame <= fb:
            span = fb - fa
            k = (frame - fa) / span if span > 0 else 1.0
            k = k * k * (3.0 - 2.0 * k)
            ra, rb = row(fa, a), row(fb, b)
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
        self.wrists = wrist_keys(self.raw)
        self.spec = SPEC.read_text(encoding="utf-8")

    def test_stage1_keys_are_the_clip_8860_rows_4_7_12(self) -> None:
        self.assertEqual({0, 4, 7, 9, 12, 15, 20}, set(self.keys))
        self.assertEqual({0, 4, 7, 9, 12, 15, 20}, set(self.wrists))
        for frame in (0, 20):
            key = self.keys[frame]
            self.assertEqual((0.0, 0.0, 0.0, 0.0),
                             (key["RightShoulder"], key["RightShoulderRoll"],
                              key["RightElbow"], key["Waist"]),
                             "frame %d must stay the neutral rest key" % frame)
            self.assertAlmostEqual(0.0, self.wrists[frame], places=6)
        for frame in (4, 7, 12):
            spec = spec_swing_row(self.spec, frame)
            key = self.keys[frame]
            self.assertAlmostEqual(spec["shoulder pitch"], key["RightShoulder"], places=6,
                                   msg="frame %d shoulder pitch must match clip 8860 row %d" % (frame, frame))
            self.assertAlmostEqual(spec["shoulder roll"], key["RightShoulderRoll"], places=6)
            self.assertAlmostEqual(spec["elbow"], key["RightElbow"], places=6)
            self.assertAlmostEqual(spec["wrist"], self.wrists[frame], places=6,
                                   msg="frame %d wrist must match clip 8860 row %d" % (frame, frame))
            self.assertAlmostEqual(spec["torso twist"], key["Waist"], places=6)

    def test_r6_route_carries_elbow_wrist_and_torso_twist(self) -> None:
        # Clip 8860 row 4 / 7 / 12 elbow -45 / -45 / -65, wrist -15 / +10 / +16, twist 0 / +30 / +30.
        windup = sample_r6(self.keys, 4, wrists=self.wrists)
        contact = sample_r6(self.keys, 7, wrists=self.wrists)
        follow = sample_r6(self.keys, 12, wrists=self.wrists)
        self.assertEqual((-45.0, -45.0, -65.0),
                         (windup["elbow"], contact["elbow"], follow["elbow"]))
        self.assertEqual((-15.0, 10.0, 16.0),
                         (windup["wrist"], contact["wrist"], follow["wrist"]))
        self.assertEqual((0.0, 30.0, 30.0),
                         (windup["twist"], contact["twist"], follow["twist"]))
        # Smoothstep keeps them on the same clock as the shoulder: halfway between rows 4 and 7.
        mid = sample_r6(self.keys, 5.5, wrists=self.wrists)
        self.assertAlmostEqual(-45.0, mid["elbow"], places=6)
        self.assertAlmostEqual(-2.5, mid["wrist"], places=6)
        self.assertAlmostEqual(15.0, mid["twist"], places=6)
        # Shoulder pitch / roll and the capped root pitch are unchanged.
        self.assertEqual((60.0, -30.0, -30.0, 8.0),
                         (windup["pitch"], contact["pitch"], follow["pitch"], contact["rootPitch"]))

        # The real Lua sampler and the R6 swing writer must carry the same three fields.
        for line in (
            "PickaxeClip.WRIST_DEG = {",
            "local function wristOf(key)",
            "return PickaxeClip.WRIST_DEG[key.frame] or 0",
            "wrist = wristOf(k)",
            "twist = angle(k.Waist)",
            "elbow = angle(k.RightElbow)",
            "twist = ra.twist + (rb.twist - ra.twist) * k",
            "elbow = ra.elbow + (rb.elbow - ra.elbow) * k",
            "wrist = ra.wrist + (rb.wrist - ra.wrist) * k",
        ):
            self.assertIn(line, self.code)
        swing = code_only(SWING.read_text(encoding="utf-8"))
        self.assertIn("state.rootPose = CFrame.Angles(math.rad(pose.rootPitch), math.rad(pose.twist or 0), 0)", swing)
        self.assertIn('character:SetAttribute("HG_SwingRootTwist", pose.twist or 0)', swing)
        self.assertIn('character:SetAttribute("HG_SwingElbow", pose.elbow or 0)', swing)
        self.assertIn('character:SetAttribute("HG_SwingWrist", pose.wrist or 0)', swing)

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

        # The Python mirror above is not the code under test: the real Lua sampler body must
        # carry the same fields, the same smoothstep and the same stage route.
        self.assertIn("roll = angle(k.RightShoulderRoll)", self.code)
        self.assertIn("rootPitch = math.clamp(angle(k.Waist), -PickaxeClip.ROOT_CAP_DEG, PickaxeClip.ROOT_CAP_DEG)",
                      self.code)
        self.assertIn("k = k * k * (3 - 2 * k)", self.code)
        self.assertIn("local row = PickaxeClip.strike(stage)", self.code)
        self.assertIn("return sampleR6Keys(row.keys, time)", self.code)

        binary = luau_binary()
        if binary:
            body = re.sub(r"\nreturn PickaxeClip\s*$", "", self.raw.rstrip())
            header = (
                "local Enum = { AnimationPriority = { Action2 = 0 } }\n"
                "if not math.clamp then\n"
                "\tmath.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end\n"
                "end\n"
            )
            spec = header + body + "\n" + r'''
local function near(a, b)
	return math.abs(a - b) < 1e-6
end
local want = {
	{ 0, 0, 0, 0 },
	{ 4, 60, 0, 0 },
	{ 7, -30, -40, 8 },
	{ 12, -30, 0, 8 },
	{ 20, 0, 0, 0 },
}
for _, row in ipairs(want) do
	local frame, pitch, roll, root = row[1], row[2], row[3], row[4]
	local s = PickaxeClip.sampleStrikeR6(1, frame / PickaxeClip.FPS)
	assert(near(s.frame, frame), "stage 1 frame " .. frame)
	assert(near(s.pitch, pitch), "stage 1 pitch frame " .. frame .. " got " .. tostring(s.pitch))
	assert(near(s.roll, roll), "stage 1 roll frame " .. frame .. " got " .. tostring(s.roll))
	assert(near(s.rootPitch, root), "stage 1 rootPitch frame " .. frame .. " got " .. tostring(s.rootPitch))
end
local base = PickaxeClip.sampleR6(7 / PickaxeClip.FPS)
assert(near(base.pitch, -30) and near(base.roll, -40), "base clip frame 7")
local added = {
	{ 4, -45, -15, 0 },
	{ 7, -45, 10, 30 },
	{ 12, -65, 16, 30 },
}
for _, row in ipairs(added) do
	local frame, elbow, wrist, twist = row[1], row[2], row[3], row[4]
	local s = PickaxeClip.sampleStrikeR6(1, frame / PickaxeClip.FPS)
	assert(near(s.elbow, elbow), "stage 1 elbow frame " .. frame .. " got " .. tostring(s.elbow))
	assert(near(s.wrist, wrist), "stage 1 wrist frame " .. frame .. " got " .. tostring(s.wrist))
	assert(near(s.twist, twist), "stage 1 twist frame " .. frame .. " got " .. tostring(s.twist))
	assert(near(s.rootPitch, math.clamp(twist, -8, 8)), "stage 1 rootPitch frame " .. frame)
end
for frame = 0, 20 do
	local s = PickaxeClip.sampleStrikeR6(1, frame / PickaxeClip.FPS)
	assert(s.pitch <= 60 + 1e-6 and s.pitch >= -30 - 1e-6, "overhead band frame " .. frame)
end
print("POSE8860 OK")
'''
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "pose.spec.luau"
                path.write_text(spec, encoding="utf-8")
                run = subprocess.run([binary, str(path)], cwd=folder,
                                     capture_output=True, text=True, timeout=30)
            out = (run.stdout + run.stderr).strip()
            self.assertEqual(0, run.returncode, out)
            self.assertIn("POSE8860 OK", out)

    def test_locked_grip_timing_and_hit_are_unchanged(self) -> None:
        # Timing and hit are the locked 20-frame clip: contact frame 7, follow 12, one hit per click.
        for line in (
            "PickaxeClip.FPS = 30",
            "PickaxeClip.LENGTH_FRAMES = 20",
            "PickaxeClip.CONTACT_FRAME = 7",
            "PickaxeClip.CONTACT_TIME = 7 / 30",
            "PickaxeClip.FOLLOW_FRAME = 12",
            "PickaxeClip.FOLLOW_TIME = 12 / 30",
            "PickaxeClip.PATTERN_HOLD_FRAMES = { 2, 2, 2 }",
            "PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }",
            "PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }",
            "PickaxeClip.PATTERN_RESET_SECONDS = 1.0",
        ):
            self.assertIn(line, self.code)
        # Grip stays the accepted bf3381e R6 basis: 0 out, 45 forward, right arm HGGrip.
        pickaxe = code_only(PICKAXE.read_text(encoding="utf-8"))
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", pickaxe)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", pickaxe)
        self.assertIn("local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * r6GripBasis()", pickaxe)
        # The hit still fires once on contact from the PreSimulation clock, and the pose reaches
        # the shoulder C0 with the sampled pitch and roll.
        swing = code_only(SWING.read_text(encoding="utf-8"))
        self.assertIn("if state.fired then", swing)
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then", swing)
        self.assertIn("if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then", swing)
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", swing)
        self.assertIn("state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))", swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", swing)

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

        # The contact row is the clip's row 7. Its pick head target (+0.64 above the sole,
        # +2.87 ahead of the hip line) is checked only as the recorded target in the spec and
        # proof; the stock R6 pose reach needs the real Studio Play re-read.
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
