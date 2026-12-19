"""Pickaxe feel pass 1 round 1: shoulder carry module (TEST ONLY, v794 baseline)."""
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


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text(path).splitlines())


class Round01ShoulderCarryCore(unittest.TestCase):
    def test_shoulder_carry_module_and_wiring(self) -> None:
        self.assertTrue(CARRY.is_file(), "PickaxeCarry.luau missing from BETA client")
        self.assertEqual(CARRY.read_bytes(), (MAP / "Client" / "PickaxeCarry.luau").read_bytes(),
                         "map Client/PickaxeCarry.luau must be byte-identical")
        self.assertEqual(CLIENT.read_bytes(), (MAP / "Client" / "PickaxeClient.luau").read_bytes(),
                         "map Client/PickaxeClient.luau must be byte-identical")
        c = code(CARRY)
        raw = text(CARRY)
        self.assertIn("PickaxeCarry.RENDER_NAME = \"HG_PickaxeCarry\"", c)
        self.assertIn("PickaxeCarry.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 13", c)
        self.assertIn("PickaxeCarry.BLEND_SECONDS = 0.2", c)
        self.assertIn("PickaxeCarry.CARRY_OFFSET = Vector3.new(0.35, 0.75, 0.65)", c)
        self.assertIn("PickaxeCarry.CARRY_HEAD_DIR = Vector3.new(0.25, 0.86, 0.44).Unit", c)

        off = re.search(r"CARRY_OFFSET = Vector3\.new\(([^)]+)\)", c)
        head = re.search(r"CARRY_HEAD_DIR = Vector3\.new\(([^)]+)\)\.Unit", c)
        self.assertIsNotNone(off)
        self.assertIsNotNone(head)
        ox, oy, oz = [float(v) for v in off.group(1).split(",")]
        hx, hy, hz = [float(v) for v in head.group(1).split(",")]
        mag = math.sqrt(hx * hx + hy * hy + hz * hz)
        hx, hy, hz = hx / mag, hy / mag, hz / mag
        self.assertGreater(oy, 0.4, "handle centre sits above the torso centre")
        self.assertGreater(oz, 0.3, "handle centre sits behind the torso on the back")
        self.assertGreater(ox, 0.0, "handle centre sits on the right side")
        self.assertGreater(hy, 0.7, "head points up")
        self.assertGreater(hz, 0.3, "head points back over the shoulder")
        self.assertGreater(hx, 0.0, "head leans to the right shoulder")

        self.assertIn("function PickaxeCarry.isSwinging(character): boolean", c)
        self.assertIn("function PickaxeCarry.targetFor(tool, character): number", c)
        self.assertIn("function PickaxeCarry.attach(tool, character)", c)
        self.assertIn("function PickaxeCarry.detach(tool, character)", c)
        self.assertIn('if PickaxeCarry.isSwinging(character) then', c)
        self.assertIn("return 1", c)
        # The carry target does not depend on movement state: idle, walk, run and jump all carry.
        for banned in ("WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning", "FloorMaterial"):
            self.assertNotIn(banned, c, "carry target must not gate on movement: " + banned)
        # R6 only, joint C0 only, no Transform, no R15, no direct handle write.
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertNotIn("RightHand", c)
        self.assertIn("HGGrip", c)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0", c)
        self.assertNotIn("Handle.CFrame =", c)
        self.assertIn("[Pick] carry ready: pickaxe slung over the right shoulder unless swinging", raw)

        cl = code(CLIENT)
        self.assertIn('PickaxeCarry = require(script.Parent:WaitForChild("PickaxeCarry"))', cl)
        equip = cl[cl.index("tool.Equipped:Connect(function()"):cl.index("tool.Unequipped:Connect(function()")]
        self.assertIn("PickaxeCarry.attach(tool, char)", equip)
        unequip = cl[cl.index("tool.Unequipped:Connect(function()"):cl.index("local noticeMutedUntil = 0")]
        self.assertIn("PickaxeCarry.detach(tool, char)", unequip)
        self.assertNotIn(".Transform", cl)


if __name__ == "__main__":
    unittest.main()
