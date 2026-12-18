"""Pickaxe feel pass 66 baseline: check the known-good v794-base carry build and pre-feel movement first (TEST ONLY).

The pre-feel base is the base build before passes 54-60 (`2e66876ad`) with the arm-follow fix
(`2d14acdb3`), on the v794 restored pickaxe scripts (`baseline/pickaxe-v794`, PickaxeCarry was
added later and does not exist in v794). Pass 66 must add to it, keep the pickaxe in the right
hand across idle, walk, run, jump, landing and swing, and leave the movement files untouched.
"""
from __future__ import annotations

import hashlib
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
CARRY = SRC / "client" / "PickaxeCarry.luau"
CLIENT = SRC / "client" / "PickaxeClient.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
JUICE = SRC / "shared" / "PickaxeJuice.luau"
JUICE_CLIENT = SRC / "client" / "PickaxeJuiceClient.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"
PICKAXE = SRC / "shared" / "Pickaxe.luau"
BASE = ROOT / "baseline" / "pickaxe-v794"

BASE_HASHES = {
    SRC / "client" / "MoveFeel.luau": "0e6f295ac68a1b0c89e528f1a3b56363bc770a8a2a5032069473d64657a88946",
    SRC / "client" / "MoveStride.luau": "cb4448f09451168f13049e90f57a39d99f9533f4fe969a7aef7dd2fe41565c71",
    SRC / "client" / "MovePoseRunner.luau": "b5a783a6b3ac1a099a8edce7129f07b528a2f9293a33f81ae90f43d4efd43f73",
    SRC / "client" / "Locomotion.luau": "b9f6abc98334db4076c04d943c788876ca3d6c6cdca7a4650ee94bb5b4fdc723",
    SRC / "client" / "StancePoseRunner.luau": "9a3d103e092b141d9f55e6997c1b89b2ddd437f45b194036da5486f806d5824c",
    SRC / "client" / "PlayerMoves.luau": "dbf69d35df3a7d893d3ba32d19654949c02c881fa8473e4ce4a7074793e64d0a",
    SRC / "shared" / "MovePose.luau": "3c0ccb73cffc23d51337df639c6588ea4c894378f40a77cdedce9574950f6f05",
    SRC / "shared" / "MoveClip.luau": "36dfc849ef1b61937f72da1cf0ebae4fbba050924a0394ffc304cdc4768c26b0",
    SRC / "shared" / "MovementClips.luau": "1544a23df67e75092c08824f27b8a3ec1c12b187cf993ecce15ce10dbcc8e9a5",
    PICKAXE: "153f021c0278137f5499ebb58839867f75ea01c7d9daf3606bb0de189edcfd92",
}

V794_HASHES = {
    BASE / "shared" / "Pickaxe.luau": "3ede88cba89120707b0045720cec303079b3bc0ecde10fbea2866de968418fda",
    BASE / "shared" / "PickaxeJuice.luau": "0bf1f77270caf56201c83a7a19ac6281ee710360cfe83bfa4c4a216623046f6b",
    BASE / "shared" / "PickaxeSwing.luau": "260fae56a30c98541324f8633f7474a58a94be99b0473f3f86144866fc23ae63",
    BASE / "shared" / "PickaxeClip.luau": "37752b75d9e130e9f798dd44b9379f7e1e2562c27850ad5115827ba7e626c192",
    BASE / "client" / "PickaxeClient.luau": "6a9ba2c28f60f96e3288ffaffe1247eb66aa6a02391b82936c78af4d3fbd5fcc",
    BASE / "client" / "PickaxeJuiceClient.luau": "e8650aae8bf64bc7348d8a6dff65016844a0fb9b1fde2145743e71cbe689ab01",
}


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


def vec(source: str, name: str) -> tuple[float, float, float]:
    found = re.search(re.escape(name) + r"\s*=\s*Vector3\.new\(([^)]+)\)", source)
    if not found:
        raise AssertionError("missing " + name)
    return tuple(float(part) for part in found.group(1).split(","))


def mat_vec(r, v):
    return tuple(sum(r[i][j] * v[j] for j in range(3)) for i in range(3))


def hand_at(c0, c1, arm_half):
    r0, p0 = c0
    r1, p1 = c1
    rt = [[r1[j][i] for j in range(3)] for i in range(3)]
    inv_p = mat_vec(rt, p1)
    rest_p = tuple(mat_vec(r0, tuple(-x for x in inv_p))[i] + p0[i] for i in range(3))
    return tuple(rest_p[i] + (0.0 if i != 1 else -arm_half) for i in range(3))


class PickaxePass66Base(unittest.TestCase):
    def test_pre_feel_movement_mechanics_are_unchanged(self) -> None:
        for path, digest in BASE_HASHES.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest,
                             f"{path.name} must match the pre-feel base build")
        for path, digest in V794_HASHES.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest,
                             f"{path.name} must match the v794 baseline snapshot")
        self.assertFalse((BASE / "client" / "PickaxeCarry.luau").exists(), "PickaxeCarry is not a v794 file")
        self.assertIn("PickaxeCarry` does not exist in", (BASE / "README.md").read_text(encoding="utf-8"))
        carry = code(CARRY)
        swing = code(SWING)
        client = code(CLIENT)
        for needed in (
            "PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 13",
            "local function findRightShoulder(character, torso, arm)",
            "local function canonicalShoulderC0",
            "local function canonicalShoulderC1",
            "local function restShoulderBase",
            "if not st.shoulder then",
        ):
            self.assertIn(needed, carry)
        self.assertIn("PickaxeCarry.attach(tool, char)", client)
        self.assertIn("local function retryCarry(tool, char)", client)
        self.assertIn("restShoulderBase(anchors[character], joint)", swing)
        self.assertIn("anchors[character] = canonicalShoulderC0()", swing)
        self.assertIn("local function toolOf(character)", swing)
        for src in (carry, swing, client):
            self.assertNotIn(".Transform", src)
            self.assertNotIn("R15", src)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", carry)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", carry)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", swing)
        self.assertIn("PickaxeSwing.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10", swing)
        self.assertIn("StancePoseRunner.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 11", code(SRC / "client/StancePoseRunner.luau"))
        self.assertIn("MoveStride.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 12", code(SRC / "client/MoveStride.luau"))
        self.assertIn("PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 13", carry)
        move = code(SRC / "client/MoveFeel.luau")
        self.assertIn('local carriesTool = character:FindFirstChildOfClass("Tool") ~= nil', move)
        self.assertIn("local rightAllowed = not carriesTool and not ikActive", move)
        stance = code(SRC / "client/StancePoseRunner.luau")
        keys = stance[stance.index("local JOINT_KEYS = {"):stance.index("local function round2")]
        self.assertNotIn("Shoulder", keys)
        stride = code(SRC / "client/MoveStride.luau")
        self.assertNotIn('"Right Shoulder"', stride)

    def test_known_good_pickaxe_position_constants_are_unchanged(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.CARRY_OFFSET = Vector3.new(0.35, 0.75, 0.65)", c)
        self.assertIn("PickaxeCarry.CARRY_HEAD_DIR = Vector3.new(0.25, 0.86, 0.44).Unit", c)
        self.assertIn("PickaxeCarry.SHOULDER_GRIP = Vector3.new(1.5, 0.5, -1.32)", c)
        self.assertIn("PickaxeCarry.SHOULDER_HEAD_DIR = Vector3.new(0, 0.55, 1.32).Unit", c)
        self.assertIn("PickaxeCarry.SHOULDER_PIVOT = Vector3.new(1, 0.5, 0)", c)
        self.assertIn("PickaxeCarry.SHOULDER_ARM_LENGTH = 1.4115", c)
        r = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]
        base = (r, (1.0, 0.5, 0.0))
        c1 = (r, (-0.5, 0.5, 0.0))
        hand = hand_at(base, c1, 0.82)
        grip = vec(c, "PickaxeCarry.SHOULDER_GRIP")
        v = tuple(hand[i] - base[1][i] for i in range(3))
        d = tuple(grip[i] - base[1][i] for i in range(3))
        reach = math.sqrt(sum(x * x for x in v))
        self.assertAlmostEqual(reach, 1.4115, places=3)
        self.assertAlmostEqual(math.sqrt(sum(x * x for x in d)), reach, places=2)
        self.assertAlmostEqual(hand[0], 1.5, places=5)
        self.assertAlmostEqual(hand[1], -0.82, places=5)
        self.assertAlmostEqual(hand[2], 0.0, places=5)
        self.assertAlmostEqual(hand[0] - base[1][0], 0.5, places=5)
        self.assertAlmostEqual(hand[1] - base[1][1], -1.32, places=5)
        self.assertAlmostEqual(hand[2] - base[1][2], 0.0, places=5)

    def test_pickaxe_hold_states_and_clip_rules_stay_locked(self) -> None:
        c = code(CARRY)
        clip = code(CLIP)
        swing = code(SWING)
        for banned in ("WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning", "FloorMaterial"):
            self.assertNotIn(banned, c, "carry must not gate on movement state: " + banned)
        for state in ("idle", "walk", "sprint", "air"):
            self.assertIn(f'"{state}"', c)
        self.assertIn("if joint.Part1 ~= handle or joint.Part0 ~= arm then", c)
        self.assertIn("local swingingNow = PickaxeCarry.isSwinging(character)", c)
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", c)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", clip)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", clip)
        self.assertIn("PickaxeClip.PATTERN_TOTAL_FRAMES = 20", clip)
        self.assertIn('PickaxeClip.R6_SHOULDER = "Right Shoulder"', clip)
        self.assertIn('shoulderBaseC0 = if shoulder:IsA("Motor6D") then shoulder.C0 else nil', swing)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", swing)
        juice = code(JUICE)
        self.assertIn("trail = false", juice)
        self.assertIn("aura = false", juice)
        self.assertIn("flash = false", juice)
        self.assertIn("slashSeconds = 1.0", juice)
        self.assertIn("impactCrack = true", juice)
        self.assertIn("oreImpactStarWarm = 0.35", juice)
        for p in (CARRY, JUICE, JUICE_CLIENT):
            rel = p.relative_to(SRC)
            mp = MAP / ("Client/" + p.name if rel.parts[0] == "client" else "Shared/" + p.name)
            self.assertEqual(p.read_bytes(), mp.read_bytes(), f"map copy mismatch: {p.name}")


if __name__ == "__main__":
    unittest.main()
