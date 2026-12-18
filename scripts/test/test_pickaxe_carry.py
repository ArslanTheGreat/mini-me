"""Pickaxe carry: slung over the right shoulder unless swinging (TEST ONLY).

Master: the pickaxe is kept slung over the shoulder while walking around and moving,
but is in the right fist only while swinging.  These tests pin the carry module, the
small PickaxeClient wiring, the R6 joint C0 rule, the blend, the three swing stages,
unequip/respawn cleanup and the HL/LM map copy parity.
"""
from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
CARRY = SRC / "client" / "PickaxeCarry.luau"
CLIENT = SRC / "client" / "PickaxeClient.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"
TIERS = SRC / "shared" / "PickaxeTiers.luau"
MAP = ROOT / "projects" / "hidden-gems"
MAP_CARRY = MAP / "Client" / "PickaxeCarry.luau"
MAP_CLIENT = MAP / "Client" / "PickaxeClient.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def vec3(source: str, name: str) -> tuple[float, float, float]:
    found = re.search(rf"PickaxeCarry\.{name}\s*=\s*Vector3\.new\(([^)]+)\)", source)
    if not found:
        raise AssertionError(f"{name} missing")
    parts = [float(part.strip()) for part in found.group(1).split(",")]
    if len(parts) != 3:
        raise AssertionError(f"{name} needs three values")
    return parts[0], parts[1], parts[2]


def number(source: str, pattern: str, label: str) -> float:
    found = re.search(pattern, source)
    if not found:
        raise AssertionError(f"{label} missing")
    return float(found.group(1))


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxeCarryTest(unittest.TestCase):
    def setUp(self) -> None:
        self.carry_raw = text(CARRY) if CARRY.is_file() else ""
        self.carry = code_only(self.carry_raw) if self.carry_raw else ""
        self.client_raw = text(CLIENT)
        self.client = code_only(self.client_raw)
        self.swing_raw = text(SWING)
        self.swing = code_only(self.swing_raw)
        self.clip_raw = text(CLIP)
        self.clip = code_only(self.clip_raw)

    # ------------------------------------------------------------------ geometry
    def test_carry_pose_geometry_is_slung_across_right_shoulder(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau is missing")
        self.assertIn("PickaxeCarry.BLEND_SECONDS = 0.2", self.carry)
        blend = number(self.carry, r"PickaxeCarry\.BLEND_SECONDS\s*=\s*([\d.]+)", "BLEND_SECONDS")
        self.assertGreaterEqual(blend, 0.15)
        self.assertLessEqual(blend, 0.25)
        self.assertIn("PickaxeCarry.RENDER_NAME = \"HG_PickaxeCarry\"", self.carry)
        self.assertIn("PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 13", self.carry)
        self.assertIn("PickaxeCarry.CARRY_OFFSET = Vector3.new(0.35, 0.75, 0.65)", self.carry)
        self.assertIn("PickaxeCarry.CARRY_HEAD_DIR = Vector3.new(0.25, 0.86, 0.44).Unit", self.carry)
        offset = vec3(self.carry, "CARRY_OFFSET")
        head_raw = vec3(self.carry, "CARRY_HEAD_DIR")
        length = math.sqrt(sum(value * value for value in head_raw))
        head = tuple(value / length for value in head_raw)
        # Torso local axes: +X right, +Y up, +Z back; CARRY_OFFSET is the handle centre.
        self.assertGreater(offset[0], 0.1, "handle centre sits right of the torso centre")
        self.assertGreater(offset[1], 0.3, "handle centre sits up toward the right shoulder")
        self.assertGreater(offset[2], 0.3, "handle centre sits behind the torso as a sling")
        self.assertGreater(head[0], 0.15, "the head points over the right shoulder")
        self.assertGreater(head[1], 0.6, "the head points up")
        self.assertGreater(head[2], 0.2, "the head points behind the shoulder")
        butt = tuple(-value for value in head)
        self.assertLess(butt[1], -0.6, "the butt hangs down across the back")
        target = number(text(TIERS), r"PickaxeTiers\.TARGET_STUDS\s*=\s*([\d.]+)", "TARGET_STUDS")
        half = target / 2
        head_end = tuple(offset[index] + head[index] * half for index in range(3))
        butt_end = tuple(offset[index] + butt[index] * half for index in range(3))
        self.assertGreater(head_end[1], 1.5, "head end rises above the shoulder")
        self.assertGreater(head_end[2], 0.8, "head end sits behind the shoulder")
        self.assertGreater(head_end[0], 0.35, "head end sits over the right shoulder")
        self.assertLess(butt_end[1], 0.0, "butt end drops down across the back")
        self.assertLess(butt_end[0], head_end[0], "the handle lies diagonal across the back, not upright in a fist")
        off_vertical = math.degrees(math.acos(max(-1.0, min(1.0, head[1]))))
        self.assertGreater(off_vertical, 10.0)
        self.assertLess(off_vertical, 55.0)
        self.assertIn("local function carryBasis(): CFrame", self.carry)
        self.assertIn("PickaxeCarry.carryHandleCFrame", self.carry)
        self.assertIn("st.arm.CFrame:Inverse() * st.torso.CFrame * PickaxeCarry.carryHandleCFrame() * joint.C1", self.carry)

    # ------------------------------------------------------- carry while moving
    def test_carry_pose_holds_for_idle_walk_sprint_and_jump(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau is missing")
        target_fn = self.carry[self.carry.index("function PickaxeCarry.targetFor"):self.carry.index("local state = nil")]
        self.assertIn("if not tool or not character or not character.Parent then", target_fn)
        self.assertIn("if not tool:IsA(\"Tool\") or tool:GetAttribute(\"ToolId\") ~= \"pickaxe\" then", target_fn)
        self.assertIn("return 1", target_fn)
        for moving_word in ("MoveDirection", "WalkSpeed", "JumpPower", "FloorMaterial", "Velocity", "speed"):
            self.assertNotIn(moving_word, target_fn,
                             "carry target must not depend on a movement state: idle, walk, sprint and jump all carry")
        self.assertNotIn("MoveDirection", self.carry)
        self.assertNotIn("WalkSpeed", self.carry)
        self.assertNotIn("JumpPower", self.carry)
        self.assertIn("local target = PickaxeCarry.targetFor(tool, character)", self.carry)
        self.assertIn("if target > st.weight then", self.carry)
        self.assertIn("st.weight = math.min(1, st.weight + rate)", self.carry)
        self.assertIn("st.weight = math.max(0, st.weight - rate)", self.carry)
        self.assertIn("character:SetAttribute(\"HG_PickCarry\", weight)", self.carry)
        self.assertIn("character:SetAttribute(\"HG_PickCarryState\", pose)", self.carry)
        self.assertIn("local pose = if weight <= 0 then \"grip\" elseif target == 1 and weight >= 1 then \"carry\" elseif target == 1 then \"blend\" else \"swing\"", self.carry)

    # ---------------------------------------------- swings, return and blend
    def test_three_swings_disable_carry_and_return_to_carry_after(self) -> None:
        stages = re.findall(r"stage = (\d+),\s*\n\s*id = \"(\w+)\",", self.clip)
        self.assertEqual([("1", "down"), ("2", "left"), ("3", "right")], stages)
        self.assertIn("contactFrame = 7", self.clip)
        self.assertIn("totalFrames = PickaxeClip.PATTERN_TOTAL_FRAMES", self.clip)
        self.assertIn("PickaxeClip.LENGTH = 20 / 30", self.clip)
        is_swing = self.carry[self.carry.index("function PickaxeCarry.isSwinging"):self.carry.index("local function toolIn")]
        self.assertIn('character:GetAttribute(PickaxeCarry.SWING_FRAME_ATTR) ~= nil', is_swing)
        self.assertIn('character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR) == PickaxeCarry.COMBO_ACTIVE', is_swing)
        self.assertNotIn("HG_ComboStage", is_swing, "all three swings use the same swing-active gate")
        self.assertIn('PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"', self.carry)
        self.assertIn('PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"', self.carry)
        self.assertIn('PickaxeCarry.COMBO_ACTIVE = "active"', self.carry)
        target_fn = self.carry[self.carry.index("function PickaxeCarry.targetFor"):self.carry.index("local state = nil")]
        self.assertIn("if PickaxeCarry.isSwinging(character) then", target_fn)
        self.assertIn("return 0", target_fn)
        self.assertIn("return 1", target_fn)
        # No carry pose during a swing: target 0 and the state label is never "carry".
        self.assertIn("local pose = if weight <= 0 then \"grip\" elseif target == 1 and weight >= 1 then \"carry\" elseif target == 1 then \"blend\" else \"swing\"", self.carry)
        self.assertIn("st.carrying = target == 1 and weight > 0", self.carry)
        # Short smooth blend, never a snap.
        self.assertIn("local eased = weight * weight * (3 - 2 * weight)", self.carry)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", self.carry)
        self.assertNotIn("joint.C0 = carryC0", self.carry)
        self.assertIn("if weight <= 0 then", self.carry)
        self.assertIn("st.joint.C0 = st.restC0", self.carry)
        # The swing module keeps its own timing; carry never edits swing attributes or the shoulder.
        self.assertNotIn("HG_SwingFrameNow\", ", self.carry)
        self.assertNotIn("SetAttribute(\"HG_ComboPhase\"", self.carry)
        self.assertNotIn("PickaxeCarry", self.swing)
        self.assertIn("character:SetAttribute(\"HG_SwingDone\", false)", self.swing)
        self.assertIn("if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then", self.swing)
        # Model of the module blend: 0.2 s at 60 fps is 12 frames, with intermediate values.
        blend = number(self.carry, r"PickaxeCarry\.BLEND_SECONDS\s*=\s*([\d.]+)", "BLEND_SECONDS")
        dt = 1 / 60
        weight = 0.0
        weights = []
        for _ in range(20):
            if weight < 1.0:
                weight = min(1.0, weight + dt / blend)
            weights.append(weight)
        self.assertGreater(weights[0], 0.0)
        self.assertLess(weights[0], 1.0)
        self.assertEqual(1.0, weights[11], "blend reaches carry in about 0.2 s")
        out = 1.0
        out_weights = []
        for _ in range(20):
            if out > 0.0:
                out = max(0.0, out - dt / blend)
            out_weights.append(out)
        self.assertGreater(out_weights[0], 0.0)
        self.assertEqual(0.0, out_weights[11], "blend out to the grip in about 0.2 s")

    # ------------------------------------------------------------- bare hand
    def test_bare_hand_does_nothing_and_no_fake_parts_are_made(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau is missing")
        attach = self.carry[self.carry.index("function PickaxeCarry.attach"):self.carry.index("function PickaxeCarry.detach")]
        self.assertIn("if not tool or not character then", attach)
        self.assertIn("if not tool:IsA(\"Tool\") or tool:GetAttribute(\"ToolId\") ~= \"pickaxe\" then", attach)
        self.assertIn("return nil", attach)
        self.assertIn("if tool.Parent ~= character then", attach)
        target_fn = self.carry[self.carry.index("function PickaxeCarry.targetFor"):self.carry.index("local state = nil")]
        self.assertIn("if not tool or not character or not character.Parent then", target_fn)
        self.assertIn("return 0", target_fn)
        for gone in ("Instance.new", "WeldConstraint", "Weld", "Trail", "Beam", "Highlight", "PointLight", "Attachment", "Aura"):
            self.assertNotIn(gone, self.carry, f"carry must not build a fake part or effect: {gone}")
        self.assertIn("PickaxeCarry.attach(tool, char)", self.client)
        self.assertNotIn("PickaxeCarry.attach(char", self.client)

    # ---------------------------------------------- unequip, respawn, clear
    def test_unequip_and_respawn_clear_the_carry_pose(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau is missing")
        self.assertIn("require(script.Parent:WaitForChild(\"PickaxeCarry\"))", self.client)
        equip = self.client[self.client.index("tool.Equipped:Connect(function()"):self.client.index("tool.Unequipped:Connect(function()")]
        self.assertIn("PickaxeCarry.attach(tool, char)", equip)
        self.assertLess(equip.index("PickaxeSwing.idle(char)"), equip.index("PickaxeCarry.attach(tool, char)"))
        unequip = self.client[self.client.index("tool.Unequipped:Connect(function()"):self.client.index("\nlocal function refresh()")]
        self.assertIn("PickaxeCarry.detach(tool, char)", unequip)
        self.assertIn("PickaxeSwing.detach(tool, char)", unequip)
        pending = self.client[self.client.index("task.delay(0.5, function()"):]
        self.assertIn("PickaxeCarry.attach(tool, char)", pending)
        removed = self.client[self.client.index("char.ChildRemoved:Connect(function(child)"):self.client.index("\n\tend))", self.client.index("char.ChildRemoved:Connect(function(child)"))]
        self.assertIn("PickaxeCarry.detach(child, char)", removed)
        removing = self.client[self.client.index("player.CharacterRemoving:Connect(function()"):]
        self.assertIn("PickaxeCarry.reset()", removing)
        self.assertIn("function PickaxeCarry.detach(tool, character)", self.carry)
        self.assertIn("function PickaxeCarry.reset()", self.carry)
        self.assertIn("st.joint.C0 = st.restC0", self.carry)
        self.assertIn('character:SetAttribute("HG_PickCarry", nil)', self.carry)
        self.assertIn('character:SetAttribute("HG_PickCarryState", nil)', self.carry)
        self.assertIn("player.CharacterRemoving:Connect(function()", self.carry)
        self.assertIn("PickaxeCarry.reset()", self.carry)
        self.assertIn("player.CharacterAdded:Connect(function()", self.carry)
        reset = self.carry[self.carry.index("function PickaxeCarry.reset()"):self.carry.index("local player = Players.LocalPlayer")]
        self.assertIn("restore(st)", reset)
        self.assertIn("clearAttributes(st.character, st.tool)", reset)
        detach = self.carry[self.carry.index("function PickaxeCarry.detach(tool, character)"):self.carry.index("function PickaxeCarry.reset()")]
        self.assertIn("state = nil", detach)
        self.assertIn("restore(st)", detach)
        self.assertIn("clearAttributes(st.character, st.tool)", detach)

    # ------------------------------------------------------ R6 C0 only scope
    def test_r6_joint_c0_only_no_shoulder_transform_no_r15(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau is missing")
        for gone in (".Transform", "Right Shoulder", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame =", "RightGrip"):
            self.assertNotIn(gone, self.carry, f"carry must not write or name this: {gone}")
        self.assertIn('local joint = arm and arm:FindFirstChild("HGGrip")', self.carry)
        self.assertIn("joint:IsA(\"Motor6D\")", self.carry)
        self.assertIn("joint.Part1 ~= handle", self.carry)
        self.assertIn("st.joint.C0 = st.restC0", self.carry)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", self.carry)
        self.assertIn("local carryC0 = st.arm.CFrame:Inverse() * st.torso.CFrame * PickaxeCarry.carryHandleCFrame() * joint.C1", self.carry)
        self.assertIn("Right Shoulder", self.swing)  # the swing owns the shoulder; carry does not
        self.assertIn("PickaxeClip.R6_SHOULDER = \"Right Shoulder\"", self.clip)

    # ----------------------------------------------------------- map parity
    def test_map_copy_parity_for_carry_and_wired_client(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau is missing")
        self.assertTrue(MAP_CARRY.is_file(), "map copy projects/hidden-gems/Client/PickaxeCarry.luau is missing")
        self.assertEqual(text(CARRY), text(MAP_CARRY), "PickaxeCarry map copy must match BETA")
        self.assertEqual(text(CLIENT), text(MAP_CLIENT), "PickaxeClient map copy must match BETA")


if __name__ == "__main__":
    unittest.main()
