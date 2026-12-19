"""Pass 337: R6 contact-pose root cause, rig-derived contact numbers, body-facing and bloom fix (TEST ONLY).

Play 97a3d8bf shot 11 measured the contact pick head at 3.2781 above the sole, 1.7699 ahead of
the hip in the torso frame (2.6635 along root facing) and 7.2219 from the seam, while the study
predicted 5.14 / -0.04 / +0.99 using the old Play 6011ff69 base pose. This test computes the
contact pick head from the stock R6 rig (`StarterCharacter.rbxmx`), the accepted grip
(`Pickaxe.luau`) and the clip keys (`PickaxeClip.luau`) with no animation Transform: the base
arm pose is the stock arm with the grip, not the old Play animation pose. That rig model
predicts 2.99 / +1.91 / +2.60, close to the new Play read (the gap is the live idle Transform),
so the old study base was animation-dependent; stock R6 still cannot reach row 7 (+0.64 above
sole, +2.87 ahead of hip), so the Forge stat hit stays and the swing reads forward and low.
No Studio Play ran here: rows 7 and 10 of docs/R6-ACCEPTANCE.md stay OPEN.
"""

from __future__ import annotations

import json
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = SRC / "shared"
RIG = SRC / "world" / "StarterCharacter.rbxmx"
CLIP = SHARED / "PickaxeClip.luau"
SWING = SHARED / "PickaxeSwing.luau"
PICKAXE = SHARED / "Pickaxe.luau"
TIERS = SHARED / "PickaxeTiers.luau"
JUICE = SHARED / "PickaxeJuice.luau"
JUICE_CLIENT = SRC / "client" / "PickaxeJuiceClient.luau"
MINECLIENT = SRC / "client" / "MineLifeClient.luau"
R2_PROOF = ROOT / "captures" / "movement-play-proof-r2" / "11-pickaxe-contact" / "proof.json"

TORSO_ABOVE_SOLE = 2.9444  # calibrated in docs/PICKAXE-CONTACT-STUDY.md from Play 6011ff69


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mv(a, v):
    return [sum(a[i][k] * v[k] for k in range(3)) for i in range(3)]


def sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def add(a, b):
    return [a[i] + b[i] for i in range(3)]


def rx(deg: float):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def ry(deg: float):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def rz(deg: float):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def joint_frame(rbxmx: str, joint: str, field: str) -> tuple[list[float], list[list[float]]]:
    start = rbxmx.index('<string name="Name">%s</string>' % joint)
    block = rbxmx[start:]
    block = block[: block.index("</Item>")]
    frame = block[block.index('<CoordinateFrame name="%s">' % field):]
    frame = frame[: frame.index("</CoordinateFrame>")]

    def num(tag: str) -> float:
        return float(re.search(r"<%s>(-?[\d.]+)</%s>" % (tag, tag), frame).group(1))

    pos = [num("X"), num("Y"), num("Z")]
    mat = [
        [num("R00"), num("R01"), num("R02")],
        [num("R10"), num("R11"), num("R12")],
        [num("R20"), num("R21"), num("R22")],
    ]
    return pos, mat


def rig_model() -> dict[str, float]:
    rbxmx = RIG.read_text(encoding="utf-8")
    c0_pos, c0_rot = joint_frame(rbxmx, "Right Shoulder", "C0")
    c1_pos, c1_rot = joint_frame(rbxmx, "Right Shoulder", "C1")
    # Arm centre in torso space: Part1 = Part0 * C0 * C1^-1.
    inv_c1 = [[c1_rot[j][i] for j in range(3)] for i in range(3)]
    inv_c1_pos = mv(inv_c1, [-v for v in c1_pos])
    arm_centre = add(c0_pos, mv(c0_rot, inv_c1_pos))
    # Part0 * C0 * C1^-1 rotation must be identity for the stock arm to hang along torso axes.
    arm_rot = mm(c0_rot, inv_c1)
    assert all(abs(arm_rot[i][j] - (1.0 if i == j else 0.0)) < 1e-6 for i in range(3) for j in range(3))

    pick = PICKAXE.read_text(encoding="utf-8")
    length_m = float(re.search(r"Pickaxe\.MESH_LENGTH_M = ([\d.]+)", pick).group(1))
    from_butt_m = float(re.search(r"Pickaxe\.GRIP_FROM_BUTT_M = ([\d.]+)", pick).group(1))
    lean_out = float(re.search(r"Pickaxe\.GRIP_LEAN_OUT_DEG = (-?[\d.]+)", pick).group(1))
    lean_fwd = float(re.search(r"Pickaxe\.GRIP_LEAN_FORWARD_DEG = (-?[\d.]+)", pick).group(1))
    inset = float(re.search(r"Pickaxe\.R6_HAND_INSET = ([\d.]+)", pick).group(1))
    arm_y = float(re.search(r"local R6_ARM_SIZE = Vector3\.new\([\d.]+, ([\d.]+), [\d.]+\)", pick).group(1))
    handle_size = float(re.search(r"TARGET_STUDS\s*=\s*([\d.]+)", TIERS.read_text(encoding="utf-8")).group(1))
    grip_from_centre = 0.5 - (from_butt_m / length_m)

    hand = [0.0, -arm_y / 2 + inset, 0.0]
    out, fwd = math.radians(lean_out), math.radians(lean_fwd)
    head_axis = [math.sin(out), math.cos(out) * math.cos(fwd), -math.sin(fwd)]
    reach_along_head = grip_from_centre * handle_size + handle_size / 2
    head_rel_arm = add(hand, [head_axis[i] * reach_along_head for i in range(3)])

    clip = code_only(CLIP.read_text(encoding="utf-8"))
    strikes = clip[clip.index("PickaxeClip.STRIKES = {"):]
    stage1 = strikes[strikes.index("stage = 1"):strikes.index("stage = 2")]
    key7 = re.search(r"strikeKey\(\s*7\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*\)", stage1)
    shoulder, roll, _elbow, waist = (float(v) for v in key7.groups())
    cap = float(re.search(r"PickaxeClip\.ROOT_CAP_DEG = ([\d.]+)", clip).group(1))
    root_pitch = max(-cap, min(cap, waist))
    twist = waist

    pivot = c0_pos
    rel_pivot = sub(add(arm_centre, head_rel_arm), pivot)
    pose = mm(rx(shoulder), rz(roll))
    torso_head = add(pivot, mv(pose, rel_pivot))
    root = mm(rx(root_pitch), ry(twist))
    hrp_head = mv(root, torso_head)
    head_above_hand = mv(pose, sub(head_rel_arm, hand))[1]
    return {
        "shoulder": shoulder,
        "roll": roll,
        "root_pitch": root_pitch,
        "twist": twist,
        "base_radius": math.sqrt(sum(x * x for x in rel_pivot)),
        "height": TORSO_ABOVE_SOLE + hrp_head[1],
        "aheadT": -torso_head[2],
        "aheadF": -hrp_head[2],
        "rightT": torso_head[0],
        "head_above_hand": head_above_hand,
        "base_rel_pivot": rel_pivot,
    }


class PickaxeContactPass337Test(unittest.TestCase):
    def setUp(self) -> None:
        self.model = rig_model()
        self.proof = json.loads(R2_PROOF.read_text(encoding="utf-8"))["measurements"]

    def test_locked_contact_values_and_rig_model_numbers(self) -> None:
        m = self.model
        self.assertEqual(-30.0, m["shoulder"])
        self.assertEqual(-40.0, m["roll"])
        self.assertEqual(8.0, m["root_pitch"])
        self.assertEqual(30.0, m["twist"])
        self.assertAlmostEqual(2.247, m["base_radius"], delta=0.002)
        # The stock rig base is the arm hanging at (1.5, 0, 0) with the accepted 45-degree grip.
        self.assertAlmostEqual(0.5, m["base_rel_pivot"][0], places=3)
        self.assertAlmostEqual(0.7412, m["base_rel_pivot"][1], places=3)
        self.assertAlmostEqual(-2.0612, m["base_rel_pivot"][2], places=3)
        # Rig-derived contact prediction (no animation Transform), not the old study base number.
        self.assertAlmostEqual(2.990, m["height"], delta=0.02)
        self.assertAlmostEqual(1.908, m["aheadT"], delta=0.02)
        self.assertAlmostEqual(2.601, m["aheadF"], delta=0.02)
        self.assertGreater(m["head_above_hand"], 0.0, "pick head stays above the fist")

    def test_new_play_read_matches_the_rig_model_and_not_the_stale_study_base(self) -> None:
        m = self.model
        measured_h = self.proof["pick_head_above_sole_studs"]
        measured_t = self.proof["pick_head_ahead_hip_studs"]
        measured_f = self.proof["pick_head_ahead_facing_studs"]
        self.assertEqual(3.2781, measured_h)
        self.assertEqual(1.7699, measured_t)
        self.assertEqual(2.6635, measured_f)
        # The real Play read is within half a stud of the rig model on all three axes; the
        # residual is the live idle animation Transform composed on the joint.
        self.assertAlmostEqual(measured_h, m["height"], delta=0.5)
        self.assertAlmostEqual(measured_t, m["aheadT"], delta=0.5)
        self.assertAlmostEqual(measured_f, m["aheadF"], delta=0.5)

        # The old study prediction (5.14 / -0.04 / +0.99) came from the old Play animation base
        # r0 = (0.419, 2.057, 0.800), which is not the stock rig base. It still reproduces the
        # old prediction, so the model itself is right and the base was animation-dependent.
        pivot = [1.0, 0.5, 0.0]
        old_rel = [0.419, 2.057, 0.800]
        old_pose = mm(rx(-30), rz(-40))
        old_torso = add(pivot, mv(old_pose, old_rel))
        old_root = mm(rx(8), ry(30))
        old_hrp = mv(old_root, old_torso)
        self.assertAlmostEqual(5.136, TORSO_ABOVE_SOLE + old_hrp[1], delta=0.01)
        self.assertAlmostEqual(-0.040, -old_torso[2], delta=0.01)
        self.assertAlmostEqual(0.992, -old_hrp[2], delta=0.01)
        old_radius = math.sqrt(sum(x * x for x in old_rel))
        self.assertGreater(math.dist(old_rel, m["base_rel_pivot"]), 1.0,
                           "the old base differs from the stock rig base by more than a stud")
        self.assertAlmostEqual(m["base_radius"], old_radius, delta=0.002)

        # Targets stay unmet and rows 7 and 10 stay open: stock R6 reach is 2.247 < 2.87.
        self.assertLess(m["base_radius"], 2.87)
        self.assertEqual(0.64, json.loads((ROOT / "captures" / "pickaxe-clip-8860" / "proof.json")
                                          .read_text(encoding="utf-8"))["measured"]
                         ["pick_head_height_above_planted_sole_studs"]["clip_target_contact"])

    def test_body_faces_the_camera_aim_before_the_swing(self) -> None:
        swing = code_only(SWING.read_text(encoding="utf-8"))
        mine = code_only(MINECLIENT.read_text(encoding="utf-8"))
        self.assertIn("function PickaxeSwing.flatAimYaw(aim): number?", swing)
        self.assertIn("return math.deg(math.atan2(-flat.X, -flat.Z))", swing)
        self.assertIn("function PickaxeSwing.faceAim(character, aim): boolean", swing)
        self.assertIn('local align = root:FindFirstChild("HG_Turn")', swing)
        self.assertIn("align.CFrame = CFrame.Angles(0, rad, 0)", swing)
        self.assertIn("local pos = root.Position", swing)
        self.assertIn("root.CFrame = CFrame.new(pos) * CFrame.Angles(0, rad, 0)", swing)
        self.assertIn('character:SetAttribute("HG_SwingFaceYaw", deg)', swing)
        start = mine[mine.index("local function startStrike(stage: number)"):mine.index("local function swingGap(): number")]
        self.assertIn("PickaxeSwing.faceAim(ch, aim)", start)
        self.assertLess(start.index("PickaxeSwing.faceAim(ch, aim)"), start.index("swingArm(function()"))
        self.assertIn("ev:FireServer(aim)", start)
        # The yaw formula makes root.LookVector equal the flat aim vector (dot = 1).
        for aim in ((0.56, -0.34, -0.75), (1.0, 0.0, 0.0), (0.0, 0.2, 0.9)):
            flat = [aim[0], aim[2]]
            mag = math.sqrt(flat[0] ** 2 + flat[1] ** 2)
            flat = [flat[0] / mag, flat[1] / mag]
            yaw = math.atan2(-flat[0], -flat[1])
            look = [-math.sin(yaw), -math.cos(yaw)]
            self.assertAlmostEqual(1.0, look[0] * flat[0] + look[1] * flat[1], places=6)

    def test_white_hit_flash_bloom_is_off(self) -> None:
        juice = code_only(JUICE.read_text(encoding="utf-8"))
        client = code_only(JUICE_CLIENT.read_text(encoding="utf-8"))
        self.assertIn("\tflash = false,", juice)
        self.assertNotIn("\tflash = true,", juice)
        # The client still guards the Neon flash ball behind Juice.on("flash"), so no HG_HitFlash
        # is shown at contact while the switch is off.
        flash_fn = client[client.index("local function flash(at: Vector3, colour: Color3)"):]
        flash_fn = flash_fn[: flash_fn.index("local function chips(")]
        self.assertTrue(flash_fn.startswith("local function flash(at: Vector3, colour: Color3)\n\tif not Juice.on(\"flash\") then"))
        self.assertIn("return", flash_fn)
        self.assertIn("HG_HitFlash", client)
        self.assertIn("Enum.Material.Neon", client)
        # No trail, Beam, ParticleEmitter or Highlight is created by the hit juice.
        for gone in ('Instance.new("Beam")', 'Instance.new("ParticleEmitter")', 'Instance.new("Highlight")'):
            self.assertNotIn(gone, client, gone)


if __name__ == "__main__":
    unittest.main()
