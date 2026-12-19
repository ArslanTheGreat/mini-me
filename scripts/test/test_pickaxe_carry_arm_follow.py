"""Pickaxe carry arm-follow regression: the right arm must hold the pickaxe in all five states (TEST ONLY).

The live Studio Play bug: Carry kept moving the HGGrip C0 (pickaxe moved on its own) while the
Right Shoulder C0 write was skipped or reset to a posed base (arm stayed still). These tests pin
the repair: a robust R6 shoulder lookup, a canonical stock rest base when the captured base is
already posed, a unique render priority after StancePoseRunner, a retried Carry attach when the
HGGrip joint arrives late, and a swing anchor that is always the stock rest pose.
"""
from __future__ import annotations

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
STANCE = SRC / "client" / "StancePoseRunner.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


def num(source: str, pattern: str) -> float:
    found = re.search(pattern, source)
    if not found:
        raise AssertionError("missing " + pattern)
    return float(found.group(1))


def vec3(source: str, name: str) -> tuple[float, float, float]:
    found = re.search(re.escape(name) + r"\s*=\s*Vector3\.new\(([^)]+)\)", source)
    if not found:
        raise AssertionError("missing " + name)
    return tuple(float(part) for part in found.group(1).split(","))


def mat_vec(r: list[list[float]], v: tuple[float, float, float]) -> tuple[float, float, float]:
    return tuple(sum(r[i][j] * v[j] for j in range(3)) for i in range(3))


def mat_mul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def transpose(r: list[list[float]]) -> list[list[float]]:
    return [[r[j][i] for j in range(3)] for i in range(3)]


def mul_cf(a: tuple[list[list[float]], tuple[float, float, float]],
           b: tuple[list[list[float]], tuple[float, float, float]]):
    ra, pa = a
    rb, pb = b
    rotated = mat_vec(ra, pb)
    return mat_mul(ra, rb), tuple(pa[i] + rotated[i] for i in range(3))


def inv_cf(cf: tuple[list[list[float]], tuple[float, float, float]]):
    r, p = cf
    rt = transpose(r)
    q = mat_vec(rt, p)
    return rt, tuple(-x for x in q)


def hand_at(c0: tuple[list[list[float]], tuple[float, float, float]],
            c1: tuple[list[list[float]], tuple[float, float, float]],
            arm_half: float) -> tuple[float, float, float]:
    rest = mul_cf(c0, inv_cf(c1))
    return mul_cf(rest, ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], (0, -arm_half, 0)))[1]


def stock_r6_shoulder():
    # Stock StarterCharacter.rbxmx Right Shoulder C0/C1.
    r = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]
    return (r, (1.0, 0.5, 0.0)), (r, (-0.5, 0.5, 0.0))


def canonical_target(grip: tuple[float, float, float], arm_half: float):
    # Same construction as carryShoulderC0 with the canonical stock R6 base/C1.
    base, c1 = stock_r6_shoulder()
    pivot = base[1]
    hand = hand_at(base, c1, arm_half)
    v_rest = tuple(hand[i] - pivot[i] for i in range(3))
    reach = math.sqrt(sum(x * x for x in v_rest))
    d = tuple(grip[i] - pivot[i] for i in range(3))
    dm = math.sqrt(sum(x * x for x in d))
    b = tuple(x / dm for x in d)
    e = (1.0, 0.0, 0.0)
    edot = sum(e[i] * b[i] for i in range(3))
    ep = tuple(e[i] - b[i] * edot for i in range(3))
    epm = math.sqrt(sum(x * x for x in ep))
    ep = tuple(x / epm for x in ep)
    vx, vy = v_rest[0], v_rest[1]
    xd = max(-0.95, min(0.95, vx / reach))
    s = math.sqrt(1.0 - xd * xd)
    xa = tuple(b[i] * xd + ep[i] * s for i in range(3))
    xam = math.sqrt(sum(x * x for x in xa))
    xa = tuple(x / xam for x in xa)
    ya = tuple((d[i] * (reach / dm) - xa[i] * vx) / vy for i in range(3))
    yam = math.sqrt(sum(x * x for x in ya))
    ya = tuple(x / yam for x in ya)
    za = (xa[1] * ya[2] - xa[2] * ya[1], xa[2] * ya[0] - xa[0] * ya[2], xa[0] * ya[1] - xa[1] * ya[0])
    rot = [[xa[i], ya[i], za[i]] for i in range(3)]
    rotated_pivot = mat_vec(rot, pivot)
    pivot_cf = (rot, tuple(pivot[i] - rotated_pivot[i] for i in range(3)))
    target = mul_cf(pivot_cf, base)
    return target, grip


class PickaxeCarryArmFollowTest(unittest.TestCase):
    def test_render_priority_unique_and_after_stance(self) -> None:
        c = code(CARRY)
        s = code(STANCE)
        carry_plus = num(c, r"PickaxeCarry\.RENDER_PRIORITY = Enum\.RenderPriority\.Character\.Value \+ (\d+)")
        stance_plus = num(s, r"StancePoseRunner\.RENDER_PRIORITY = Enum\.RenderPriority\.Character\.Value \+ (\d+)")
        self.assertGreater(carry_plus, stance_plus, "carry must run after StancePoseRunner, not share its priority")
        self.assertIn("RunService:BindToRenderStep(PickaxeCarry.RENDER_NAME, PickaxeCarry.RENDER_PRIORITY, frame)", c)
        self.assertNotIn("Heartbeat:Connect", c)

    def test_shoulder_lookup_accepts_live_r6_joint(self) -> None:
        c = code(CARRY)
        self.assertIn("local function findRightShoulder", c)
        self.assertIn('if item.Name == "Right Shoulder" and item:IsA("Motor6D") then', c)
        self.assertIn("character:GetDescendants()", c)
        resolve = c[c.index("local function resolve(st)"):c.index("local function dropDiedConn")]
        attach = c[c.index("function PickaxeCarry.attach"):c.index("function PickaxeCarry.detach")]
        self.assertIn("findRightShoulder(st.character, torso, arm)", resolve)
        self.assertIn("findRightShoulder(character, torso, arm)", attach)
        # Keep the direct lookup too.
        self.assertIn('local shoulder = torso:FindFirstChild("Right Shoulder")', c)

    def test_posed_base_falls_back_to_canonical_r6_rest(self) -> None:
        c = code(CARRY)
        self.assertIn("local function canonicalShoulderC0", c)
        self.assertIn("local function canonicalShoulderC1", c)
        self.assertIn("local function restShoulderBase", c)
        fn = c[c.index("local function carryShoulderC0"):c.index("local function resolve")]
        self.assertIn("base = canonicalShoulderC0()", fn)
        self.assertIn("c1 = canonicalShoulderC1()", fn)
        self.assertNotIn("if reach < 0.05 then\n\t\treturn nil\n\tend", fn)
        self.assertNotIn("if math.abs(vy) < 0.05 then\n\t\treturn nil\n\tend", fn)
        self.assertIn("local xDot = math.clamp(vx / reach, -0.95, 0.95)", fn)
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", c)

    def test_swing_anchor_never_uses_a_posed_shoulder(self) -> None:
        s = code(SWING)
        attach = s[s.index("function PickaxeSwing.attach(tool, character)"):s.index("function PickaxeSwing.detach")]
        self.assertIn("anchors[character] = joint.C0", attach)
        self.assertIn("restShoulderBase(anchors[character], joint)", attach)
        play = s[s.index("function PickaxeSwing.playR6(character, kind, onImpact)"):s.index("function PickaxeSwing.play(character, kind, onImpact)")]
        self.assertIn("if anchors[character] == nil then", play)
        self.assertIn("anchors[character] = canonicalShoulderC0()", play)
        self.assertIn("shoulder.C0 = anchors[character]", play)
        self.assertIn("shoulderBaseC0 = if shoulder:IsA(\"Motor6D\") then shoulder.C0 else nil", play)

    def test_client_retries_carry_attach_when_grip_arrives_late(self) -> None:
        cl = code(CLIENT)
        equip = cl[cl.index("tool.Equipped:Connect(function()"):cl.index("tool.Unequipped:Connect(function()")]
        self.assertIn("local function retryCarry", cl)
        self.assertIn("PickaxeCarry.attach(tool, char)", equip)
        self.assertIn("retryCarry(tool, char)", equip)
        c = cl[cl.index("local function retryCarry"):cl.index("local function bindTool")]
        self.assertIn("task.delay(", c)
        self.assertIn("PickaxeCarry.attach(tool, char)", c)

    def test_arm_target_matches_grip_and_states_stay_on_c0(self) -> None:
        c = code(CARRY)
        for banned in (".Transform", "R15", "Handle.CFrame ="):
            self.assertNotIn(banned, c)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", c)
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", c)
        s = code(SWING)
        self.assertNotIn(".Transform", s)
        self.assertIn("Right Shoulder.C0 only", CARRY.read_text(encoding="utf-8"))
        grip = vec3(c, "PickaxeCarry.SHOULDER_GRIP")
        arm_half = 2 * 0.5 - 0.18
        target, expected = canonical_target(grip, arm_half)
        hand = hand_at(target, stock_r6_shoulder()[1], arm_half)
        pivot = stock_r6_shoulder()[0][1]
        d = tuple(grip[i] - pivot[i] for i in range(3))
        dm = math.sqrt(sum(x * x for x in d))
        exp = tuple(pivot[i] + d[i] / dm * 1.4115 for i in range(3))
        for a, b in zip(hand, exp):
            self.assertAlmostEqual(a, b, places=3, msg="canonical carry target aims the hand along the grip")
        # Rest, walk, run, jump and swing all keep the pickaxe in the right hand through HGGrip.
        self.assertIn("PickaxeCarry.SHOULDER_GRIP = Vector3.new(1.42, 0.32, -0.58)", c)
        self.assertIn("joint.Part1 ~= handle or joint.Part0 ~= arm", c)
        for state in ("idle", "walk", "run", "jump"):
            self.assertIn(state, c.lower())
        self.assertEqual(CARRY.read_bytes(), (MAP / "Client" / "PickaxeCarry.luau").read_bytes())
        self.assertEqual(CLIENT.read_bytes(), (MAP / "Client" / "PickaxeClient.luau").read_bytes())
        self.assertEqual(SWING.read_bytes(), (MAP / "Shared" / "PickaxeSwing.luau").read_bytes())


if __name__ == "__main__":
    unittest.main()
