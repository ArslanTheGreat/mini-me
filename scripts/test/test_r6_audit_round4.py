"""R6 rebuild audit round 4: stock R6 StarterCharacter joint frames and rest offsets.

Source/XML checks only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
MODEL = ROOT / "projects" / "hidden-gems-beta" / "src" / "world" / "StarterCharacter.rbxmx"

# Stock Roblox R6 Motor6D rotation matrices (Angles(x, y, z) in XYZ order).
ROOT_NECK = ("-1", "0", "0", "0", "0", "1", "0", "1", "0")   # Angles(-pi/2, 0, pi)
LEFT = ("0", "0", "-1", "0", "1", "0", "1", "0", "0")       # Angles(0, -pi/2, 0)
RIGHT = ("0", "0", "1", "0", "1", "0", "-1", "0", "0")      # Angles(0, pi/2, 0)


def props(item: ET.Element) -> dict[str, ET.Element]:
    return {child.get("name", ""): child for child in item.findall("Properties/*")}


def name_of(item: ET.Element) -> str:
    value = props(item).get("Name")
    return value.text if value is not None and value.text else ""


def xyz(cf: ET.Element) -> tuple[str, str, str]:
    def num(tag: str) -> str:
        value = cf.find(tag)
        assert value is not None and value.text is not None, tag
        return value.text
    return num("X"), num("Y"), num("Z")


def matrix(cf: ET.Element) -> tuple[str, ...]:
    keys = ("R00", "R01", "R02", "R10", "R11", "R12", "R20", "R21", "R22")
    out = []
    for key in keys:
        value = cf.find(key)
        assert value is not None and value.text is not None, key
        out.append(value.text)
    return tuple(out)


class R6Round4Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.root = ET.parse(MODEL).getroot()
        self.model = self.root.find("Item[@class='Model']")
        assert self.model is not None
        self.parts = {name_of(item): item for item in self.model.findall("Item")
                      if item.get("class") == "Part"}
        self.joints = {name_of(item): item for item in self.model.findall(".//Item")
                       if item.get("class") == "Motor6D"}

    def test_all_six_stock_r6_joints_have_the_stock_rotation_frames(self) -> None:
        expected = {
            "RootJoint": (ROOT_NECK, ROOT_NECK),
            "Neck": (ROOT_NECK, ROOT_NECK),
            "Left Shoulder": (LEFT, LEFT),
            "Right Shoulder": (RIGHT, RIGHT),
            "Left Hip": (LEFT, LEFT),
            "Right Hip": (RIGHT, RIGHT),
        }
        self.assertEqual(set(expected), set(self.joints))
        for name, (want_c0, want_c1) in expected.items():
            jp = props(self.joints[name])
            self.assertEqual(want_c0, matrix(jp["C0"]), name + " C0 stock rotation")
            self.assertEqual(want_c1, matrix(jp["C1"]), name + " C1 stock rotation")

    def test_joint_translations_are_stock_r6_offsets(self) -> None:
        expected = {
            "RootJoint": (("0", "0", "0"), ("0", "0", "0")),
            "Neck": (("0", "1", "0"), ("0", "-0.5", "0")),
            "Left Shoulder": (("-1", "0.5", "0"), ("0.5", "0.5", "0")),
            "Right Shoulder": (("1", "0.5", "0"), ("-0.5", "0.5", "0")),
            "Left Hip": (("-1", "-1", "0"), ("-0.5", "1", "0")),
            "Right Hip": (("1", "-1", "0"), ("0.5", "1", "0")),
        }
        for name, (want_c0, want_c1) in expected.items():
            jp = props(self.joints[name])
            self.assertEqual(want_c0, xyz(jp["C0"]), name + " C0 stock translation")
            self.assertEqual(want_c1, xyz(jp["C1"]), name + " C1 stock translation")

    def test_part0_c0_and_part1_c1_meet_at_rest_on_the_stock_rig(self) -> None:
        refs = {item.get("referent"): name_of(item) for item in self.model.findall("Item")
                if item.get("class") == "Part"}
        for name, joint in self.joints.items():
            jp = props(joint)
            part0 = self.parts[refs[jp["Part0"].text]]
            part1 = self.parts[refs[jp["Part1"].text]]
            p0 = [float(v) for v in xyz(props(part0)["CFrame"])]
            p1 = [float(v) for v in xyz(props(part1)["CFrame"])]
            c0 = [float(v) for v in xyz(jp["C0"])]
            c1 = [float(v) for v in xyz(jp["C1"])]
            a = [round(p0[i] + c0[i], 6) for i in range(3)]
            b = [round(p1[i] + c1[i], 6) for i in range(3)]
            self.assertEqual(a, b, name + " rest joint does not meet")
            self.assertEqual(matrix(jp["C0"]), matrix(jp["C1"]),
                             name + " C0 and C1 must share the stock rotation so rest stays identity")


if __name__ == "__main__":
    unittest.main()
