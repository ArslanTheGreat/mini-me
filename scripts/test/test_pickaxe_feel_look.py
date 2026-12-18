"""Pickaxe feel and look job: shoulder rest, swing slash, ore impact (TEST ONLY)."""
from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
CARRY = SRC / "client" / "PickaxeCarry.luau"
JUICE = SRC / "client" / "PickaxeJuiceClient.luau"
MINING = SRC / "server" / "PhysicalMining.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


def vec(text: str, name: str) -> tuple[float, float, float]:
    m = re.search(re.escape(name) + r"\s*=\s*Vector3\.new\(([^)]+)\)", text)
    if not m:
        raise AssertionError("missing " + name)
    return tuple(float(v) for v in m.group(1).split(","))


class PickaxeFeelLook(unittest.TestCase):
    def test_shoulder_rest_geometry_and_arm_pose(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SHOULDER_GRIP = Vector3.new(1.5, 0.5, -1.32)", c)
        self.assertIn("PickaxeCarry.SHOULDER_HEAD_DIR = Vector3.new(0, 0.55, 1.32).Unit", c)
        self.assertIn("PickaxeCarry.SHOULDER_PIVOT = Vector3.new(1, 0.5, 0)", c)
        self.assertIn("PickaxeCarry.SHOULDER_ARM_LENGTH = 1.4115", c)
        self.assertIn("local armRest = base * c1:Inverse()", c)
        self.assertIn("local handRest = armRest:PointToWorldSpace(Vector3.new(0, -armHalf, 0))", c)
        self.assertIn("local vRest = handRest - pivot", c)
        self.assertIn("local xAxis = (b * xDot + ePerp * math.sqrt(1 - xDot * xDot)).Unit", c)
        self.assertIn("local yAxis = (d - xAxis * vx) / vy", c)
        self.assertIn("local shoulderSide = math.clamp(side, -0.06, 0.06)", c)
        self.assertIn("local gripRel = grip - (torsoPos + pivotBase)", c)
        self.assertIn("local function carryShoulderC0(st, feel): CFrame?", c)
        self.assertIn("local shoulder = torso:FindFirstChild(\"Right Shoulder\")", c)
        self.assertIn("shoulder.Part0 ~= torso or shoulder.Part1 ~= arm", c)
        self.assertIn("st.shoulderBaseC0 = shoulder.C0", c)
        self.assertIn("local swingingNow = PickaxeCarry.isSwinging(character)", c)
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0", c[c.index("local function restore"):c.index("function PickaxeCarry.rhythmFor")])
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertNotIn("Handle.CFrame =", c)
        self.assertEqual(CARRY.read_bytes(), (MAP / "Client" / "PickaxeCarry.luau").read_bytes())

        gx, gy, gz = vec(c, "PickaxeCarry.SHOULDER_GRIP")
        dx, dy, dz = vec(c, "PickaxeCarry.SHOULDER_HEAD_DIR")
        mag = math.sqrt(dx * dx + dy * dy + dz * dz)
        dx, dy, dz = dx / mag, dy / mag, dz / mag
        sx, sy, sz = 1.0, 0.5, 0.0
        reach = math.sqrt((gx - sx) ** 2 + (gy - sy) ** 2 + (gz - sz) ** 2)
        self.assertAlmostEqual(reach, 1.4115, delta=0.01, msg="right hand reaches the grip")
        head_x, head_y, head_z = gx + dx * 2.915, gy + dy * 2.915, gz + dz * 2.915
        self.assertGreater(head_y - sy, 0.5, "head sits above the shoulder")
        self.assertGreater(head_z - sz, 0.5, "head sits behind the shoulder")
        self.assertGreater(head_x, 1.0, "head stays right of the head block")
        t = (0.0 - gz) / dz
        shaft_x = gx + dx * t
        shaft_y = gy + dy * t
        self.assertGreater(shaft_x, 1.0, "shaft passes right of the head block")
        self.assertGreater(shaft_y - sy, 0.15, "shaft clears the shoulder top")
        self.assertLess(shaft_y - sy, 0.8, "shaft lies close to the shoulder")
        for z in (-0.5, 0.0, 0.5):
            tt = (z - gz) / dz
            px, py = gx + dx * tt, gy + dy * tt
            self.assertFalse(-1.0 < px < 1.0 and 1.0 < py < 2.0 and -0.5 < z < 0.5,
                             "shaft must not pass through the head block")

    def test_swing_start_slash_and_impact_gate(self) -> None:
        j = code(JUICE)
        self.assertIn("swingSlashDone = false", j)
        self.assertIn("lastComboPhase = nil", j)
        self.assertIn("local function pickaxeHeadPoint(): Vector3?", j)
        self.assertIn("local function swingSlash()", j)
        head_fn = j[j.index("local function pickaxeHeadPoint"):j.index("local function swingSlash")]
        self.assertLess(head_fn.index("HumanoidRootPart"), head_fn.index("Handle"),
                        "swing-start slash sits in front of the character, not on the shoulder")
        self.assertIn("cf:PointToWorldSpace(Vector3.new(0, 1.2, -2.0))", head_fn)
        self.assertIn("runFx(\"slash\", slash, at, profileNow().glow)", j)
        self.assertIn("character:GetAttributeChangedSignal(\"HG_ComboPhase\")", j)
        self.assertIn("if state.lastComboPhase ~= \"active\" then", j)
        self.assertIn("swingSlash()", j)
        self.assertIn("if not state.swingSlashDone then", j)
        self.assertIn("runFx(\"slash\", slash, at, colour)", j)
        self.assertIn("local seconds = tonumber(CONFIG.slashSeconds) or 1.0", j)
        self.assertIn("TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out)", j)
        self.assertIn("arc.Transparency = 0.08", j)
        self.assertIn("local center = at - look * 0.45 + Vector3.new(0, 0.2, 0)", j)
        self.assertIn("local tiltDeg = if stage == 2 then -25 elseif stage == 3 then 25 else 0", j)
        self.assertIn("if player:GetAttribute(\"HG_CamShake\") ~= true then", j)
        self.assertEqual(JUICE.read_bytes(), (MAP / "Client" / "PickaxeJuiceClient.luau").read_bytes())

    def test_ore_node_hit_fires_impact_remote(self) -> None:
        m = code(MINING)
        ore = m[m.index("local oreNode, oreFace = oreNodeNear(player, aim)"):m.index("local seam, _score, why, seamFace = nearestSeam(player, aim)")]
        self.assertIn("local fx = remotes and remotes:FindFirstChild(\"Impact\")", ore)
        self.assertIn("fx:FireClient(player, face, \"ore\", hitColour, false)", ore)
        self.assertIn("fx:FireClient(other, face, \"ore\", hitColour, false)", ore)
        self.assertIn("if fx and not fx:IsA(\"RemoteEvent\") then", ore)
        self.assertEqual(MINING.read_bytes(), (MAP / "Server" / "PhysicalMining.luau").read_bytes())

    def test_existing_pickaxe_rules_kept(self) -> None:
        clip = code(CLIP)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", clip)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)
        swing = code(SWING)
        self.assertIn("function PickaxeSwing.playR6", swing)
        self.assertNotIn("PickaxeCarry", swing)
        self.assertNotIn("Right Shoulder.Transform", swing)
        self.assertIn("local startC0 = if shoulder:IsA(\"Motor6D\") then shoulder.C0 else nil", swing)
        self.assertIn("startC0 = startC0,", swing)
        self.assertIn("if current.startC0 and current.elapsed < 0.1 then", swing)
        self.assertIn("live.C0 = current.startC0:Lerp(targetC0, math.clamp(current.elapsed / 0.1, 0, 1))", swing)
        self.assertEqual(SWING.read_bytes(), (MAP / "Shared" / "PickaxeSwing.luau").read_bytes())
        self.assertIn("a bare hand cannot cut a seam; hold a pickaxe", code(MINING))


if __name__ == "__main__":
    unittest.main()
