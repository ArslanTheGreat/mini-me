"""Pickaxe feel pass 1 round 8: client wiring complete, map parity and scope guards (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
CARRY = SRC / "client" / "PickaxeCarry.luau"
CLIENT = SRC / "client" / "PickaxeClient.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round08WiringParityScope(unittest.TestCase):
    def test_client_wiring_parity_and_r6_scope(self) -> None:
        cl = code(CLIENT)
        bind = cl[cl.index("local function bindTool(tool)"):cl.index("local noticeMutedUntil = 0")]
        self.assertIn("local charNow = player.Character", bind)
        self.assertIn("if charNow and tool.Parent == charNow then", bind)
        self.assertIn("PickaxeCarry.attach(tool, charNow)", bind)
        refresh = cl[cl.index("if tool then\n\t\tbindTool(tool)"):cl.index('print(string.format("[Pick] tier %d in hand')]
        self.assertIn("PickaxeSwing.attach(tool, char)", refresh)
        self.assertIn("PickaxeCarry.attach(tool, char)", refresh)
        self.assertLess(refresh.index("PickaxeSwing.attach(tool, char)"), refresh.index("PickaxeCarry.attach(tool, char)"))

        c = code(CARRY)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertNotIn("Handle.CFrame =", c)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", c)
        # Master's shoulder rest order: Right Shoulder.C0 only, never Right Shoulder.Transform.
        self.assertIn("Right Shoulder", c)
        self.assertIn("st.shoulder.C0 =", c)
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn(".Transform", code(CLIENT))
        self.assertNotIn("PickaxeCarry", code(SWING))

        self.assertEqual(CARRY.read_bytes(), (MAP / "Client" / "PickaxeCarry.luau").read_bytes())
        self.assertEqual(CLIENT.read_bytes(), (MAP / "Client" / "PickaxeClient.luau").read_bytes())

        clip = code(CLIP)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", clip)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)
        swing = code(SWING)
        self.assertIn("function PickaxeSwing.playR6", swing)
        self.assertIn("PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", swing)
        self.assertIn('if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then', swing)


if __name__ == "__main__":
    unittest.main()
