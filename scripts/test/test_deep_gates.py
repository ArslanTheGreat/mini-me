import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
MAP = ROOT / "projects" / "hidden-gems" / "Server"


class DeepGatesTest(unittest.TestCase):
    def test_beta_and_map_copies_are_byte_identical(self) -> None:
        beta = (BETA / "DeepGates.luau").read_bytes()
        copy = (MAP / "DeepGates.luau").read_bytes()
        self.assertEqual(beta, copy, "DeepGates.luau must match its map copy")

    def test_wires_both_ring_gate_prompts(self) -> None:
        src = (BETA / "DeepGates.luau").read_text(encoding="utf-8")
        self.assertIn('"DescendPrompt"', src)
        self.assertIn('"AscendPrompt"', src)
        self.assertIn('FindFirstChild(promptName, true)', src)
        self.assertIn("prompt.Triggered:Connect", src)
        self.assertIn("HG_Town_G0", src)
        self.assertIn('WaitForChild("Save"', src)
        self.assertIn("Save.toast(player", src)

    def test_sets_deep_gate_attribute_before_moving(self) -> None:
        src = (BETA / "DeepGates.luau").read_text(encoding="utf-8")
        self.assertIn('GATE_ATTR = "HG_DeepGateAt"', src)
        set_pos = src.index("player:SetAttribute(GATE_ATTR, stamp)")
        move_pos = src.index("root.CFrame = route.to")
        self.assertLess(set_pos, move_pos, "set HG_DeepGateAt before the CFrame move")
        self.assertIn("AssemblyLinearVelocity = Vector3.zero", src)
        # The marker is cleared after FallSave sees it once (no per-frame deep-gate forget).
        self.assertIn("task.delay(0.25, function()", src)
        self.assertIn("player:SetAttribute(GATE_ATTR, nil)", src)
        self.assertEqual(src.count("player:SetAttribute(GATE_ATTR, os.clock())"), 0)

    def test_arrival_points_are_on_the_deep_pad_and_surface_street(self) -> None:
        src = (BETA / "DeepGates.luau").read_text(encoding="utf-8")
        descend = re.search(r"DescendPrompt = \{(.*?)\},", src, re.S)
        ascend = re.search(r"AscendPrompt = \{(.*?)\},", src, re.S)
        self.assertIsNotNone(descend)
        self.assertIsNotNone(ascend)
        deep = descend.group(1)
        top = ascend.group(1)
        self.assertIn("Vector3.new(3995, -987.0, -16)", deep)
        self.assertIn("Vector3.new(3995, -987.0, -6)", deep)
        # ArrivalPad top is -990.2, so the root starts 3.2 studs above it and stays on the pad.
        self.assertIn("Vector3.new(4130, 3.4, 760)", top)
        self.assertIn("Vector3.new(4140, 3.4, 760)", top)

    def test_village_cavern_starts_deep_gates_both_copies(self) -> None:
        for path in (BETA / "VillageCavern.luau", MAP / "VillageCavern.luau"):
            src = path.read_text(encoding="utf-8")
            self.assertIn('WaitForChild("DeepGates")', src, f"{path} does not load DeepGates")
            self.assertIn("DeepGates.start()", src, f"{path} does not start DeepGates")

    def test_map_copy_skips_without_beta_town(self) -> None:
        src = (BETA / "DeepGates.luau").read_text(encoding="utf-8")
        self.assertIn("if not town then", src)
        self.assertIn("ring gates skipped", src)

    def test_keeps_deep_parts_above_destroy_line_and_streams_before_move(self) -> None:
        src = (BETA / "DeepGates.luau").read_text(encoding="utf-8")
        # Gloaming Reach is at y -990; the place default -500 destroyed the body parts on arrival.
        self.assertIn("local FALL_FLOOR = -2000", src)
        self.assertIn("workspace.FallenPartsDestroyHeight = FALL_FLOOR", src)
        self.assertLess(src.index("RequestStreamAroundAsync"), src.index("root.CFrame = route.to"))
        self.assertLess(src.index("workspace.FallenPartsDestroyHeight = FALL_FLOOR"), src.index("promptNames"))


if __name__ == "__main__":
    unittest.main()
