"""The pose table to `.rbxmx` exporter and its offline checker: a two-key toy, then our swing.

These tests read the writer's own module and parse its output back as XML, so a file that looks right
but does not read back the same angles fails here. No Blender, no Roblox, no network.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import check_rbxmx  # noqa: E402
import pose_to_rbxmx as tables  # noqa: E402

TOY = {
    0: {"HumanoidRootPart": (0, 0, 0), "UpperTorso": (0, 0, 0), "RightUpperArm": (10, 0, 5)},
    6: {"HumanoidRootPart": (0, 0, 0), "UpperTorso": (4, 0, 0), "RightUpperArm": (-30, 20, 0)},
}
TOY_CLIP = (6, TOY, 30)


def written(clip: dict, name: str = "toy", priority: str = "Action", loop: bool = False) -> Path:
    folder = Path(tempfile.mkdtemp())
    path = folder / f"{name}.rbxmx"
    path.write_text(tables.build_rbxmx(name, clip[0], clip[1], clip[2], priority, loop), encoding="utf-8")
    return path


class ToyClipTest(unittest.TestCase):
    def test_two_keys_land_on_their_times(self) -> None:
        path = written(TOY_CLIP)
        text = path.read_text(encoding="utf-8")
        self.assertIn('<bool name="Loop">false</bool>', text)
        self.assertIn('<token name="Priority">2</token>', text)
        self.assertIn('<float name="Time">0.000000000</float>', text)
        self.assertIn('<float name="Time">0.200000000</float>', text)
        self.assertEqual([], check_rbxmx.check(path, TOY_CLIP, "Action", False))

    def test_the_chain_is_nested_the_way_roblox_nests_it(self) -> None:
        import xml.etree.ElementTree as ET

        root = ET.parse(written(TOY_CLIP)).getroot()
        key = root.find("./Item[@class='KeyframeSequence']/Item[@class='Keyframe']")
        root_pose = key.find("./Item[@class='Pose']")
        self.assertEqual("HumanoidRootPart", root_pose.findtext("./Properties/string[@name='Name']"))
        child = root_pose.find("./Item[@class='Pose']")
        self.assertEqual("LowerTorso", child.findtext("./Properties/string[@name='Name']"))
        torso = child.find("./Item[@class='Pose']")
        self.assertEqual("UpperTorso", torso.findtext("./Properties/string[@name='Name']"))
        head = torso.find("./Item[@class='Pose']")
        self.assertEqual("Head", head.findtext("./Properties/string[@name='Name']"))
        arm_names = []
        stack = [key.find("./Item[@class='Pose']")]
        while stack:
            node = stack.pop()
            for child in node.findall("./Item[@class='Pose']"):
                arm_names.append(child.findtext("./Properties/string[@name='Name']"))
                stack.append(child)
        self.assertIn("RightUpperArm", arm_names)
        self.assertIn("RightFoot", arm_names)
        self.assertEqual(15, len(arm_names), "fifteen parts under the root make sixteen with it")

    def test_a_pose_with_no_angles_is_the_identity(self) -> None:
        path = written(TOY_CLIP)
        import xml.etree.ElementTree as ET

        root = ET.parse(path).getroot()
        first = root.find("./Item[@class='KeyframeSequence']/Item[@class='Keyframe']")
        angles = check_rbxmx.poses_of(first)
        self.assertEqual({0.0, 0.0}, {round(v, 6) for v in angles["HumanoidRootPart"]})
        self.assertAlmostEqual(10.0, angles["RightUpperArm"][0], places=6)

    def test_priority_and_loop_are_written_when_asked(self) -> None:
        path = written(TOY_CLIP, priority="Action2", loop=True)
        text = path.read_text(encoding="utf-8")
        self.assertIn('<token name="Priority">3</token>', text)
        self.assertIn('<bool name="Loop">true</bool>', text)
        self.assertEqual([], check_rbxmx.check(path, TOY_CLIP, "Action2", True))


class SwingClipTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.clips = tables.load_clips(ROOT / "blender" / "poses.py")
        cls.clip = cls.clips["hg-swing"]
        cls.path = ROOT / "blender" / "out" / "hg-swing.rbxmx"
        if not cls.path.exists():
            cls.path.parent.mkdir(parents=True, exist_ok=True)
            cls.path.write_text(
                tables.build_rbxmx("hg-swing", cls.clip[0], cls.clip[1], cls.clip[2]), encoding="utf-8"
            )

    def test_the_table_is_what_we_think_it_is(self) -> None:
        frames, keys, fps = self.clip
        self.assertEqual((20, 30), (frames, fps))
        self.assertEqual([0, 4, 7, 12, 20], sorted(keys))
        for frame, pose in keys.items():
            self.assertTrue(set(pose) <= set(tables.R15), f"frame {frame} names a part that is not R15")

    def test_the_swing_file_passes_every_check(self) -> None:
        faults = check_rbxmx.check(self.path, self.clip, "Action", False, contact=7)
        self.assertEqual([], faults, "\n".join(faults))

    def test_the_contact_key_is_frame_seven_at_that_time(self) -> None:
        import xml.etree.ElementTree as ET

        root = ET.parse(self.path).getroot()
        times = [float(k.findtext("./Properties/float[@name='Time']"))
                 for k in root.findall("./Item[@class='KeyframeSequence']/Item[@class='Keyframe']")]
        self.assertIn(round(7 / 30, 6), [round(t, 6) for t in times])
        self.assertAlmostEqual(0.233333, 7 / 30, places=5)

    def test_every_angle_comes_back(self) -> None:
        import xml.etree.ElementTree as ET

        root = ET.parse(self.path).getroot()
        wanted = self.clip[1]
        for keyframe in root.findall("./Item[@class='KeyframeSequence']/Item[@class='Keyframe']"):
            time = float(keyframe.findtext("./Properties/float[@name='Time']"))
            frame = round(time * 30)
            got = check_rbxmx.poses_of(keyframe)
            self.assertTrue(set(wanted[frame]) <= set(got), f"frame {frame} bone set")
            self.assertEqual(sorted(tables.R15), sorted(got), f"frame {frame} is not the full R15 set")
            for bone, angles in wanted[frame].items():
                self.assertTrue(
                    check_rbxmx.angles_close(got[bone], angles),
                    f"frame {frame} {bone}: {got[bone]} != {angles}",
                )

    def test_the_written_file_is_on_disk_and_not_empty(self) -> None:
        self.assertTrue(self.path.exists())
        self.assertGreater(self.path.stat().st_size, 40000)
        self.assertLess(self.path.stat().st_size, 120000)


class RefusalTest(unittest.TestCase):
    """What the checker refuses, so a broken file cannot go to Roblox quietly."""

    def test_a_bone_that_is_not_r15_is_refused(self) -> None:
        bad = dict(TOY)
        bad[0] = dict(bad[0], Tail=(0, 0, 0))
        with self.assertRaises(ValueError):
            tables.build_rbxmx("bad", 6, bad, 30)

    def test_a_key_past_the_last_frame_is_refused(self) -> None:
        bad = dict(TOY)
        bad[9] = TOY[0]
        with self.assertRaises(ValueError):
            tables.build_rbxmx("late", 6, bad, 30)

    def test_a_missing_contact_key_is_refused(self) -> None:
        path = written(TOY_CLIP)
        faults = check_rbxmx.check(path, TOY_CLIP, "Action", False, contact=7)
        self.assertEqual(1, len(faults))
        self.assertIn("contact key at frame 7", faults[0])

    def test_an_angle_that_drifts_is_refused(self) -> None:
        # the file carries the arm 0.02 deg further round than the table does, and nothing else
        drifted = {frame: dict(pose) for frame, pose in TOY.items()}
        bone = drifted[6]["RightUpperArm"]
        drifted[6]["RightUpperArm"] = (bone[0] + 0.02, bone[1], bone[2])
        path = written((6, drifted, 30))
        faults = check_rbxmx.check(path, TOY_CLIP)
        self.assertTrue(faults, "an angle 0.02 deg off must not pass")
        self.assertTrue(any("RightUpperArm" in line for line in faults), faults)

    def test_a_wrong_name_in_the_file_is_refused(self) -> None:
        path = written(TOY_CLIP)
        text = path.read_text(encoding="utf-8").replace(
            '<string name="Name">RightUpperArm</string>', '<string name="Name">RightArm</string>'
        )
        path.write_text(text, encoding="utf-8")
        faults = check_rbxmx.check(path, TOY_CLIP)
        self.assertTrue(any("not an R15 part" in line for line in faults), faults)

    def test_a_wrong_priority_is_refused(self) -> None:
        path = written(TOY_CLIP)
        faults = check_rbxmx.check(path, TOY_CLIP, "Action2")
        self.assertTrue(any("Priority is 2" in line for line in faults), faults)

    def test_the_checker_runs_with_nothing_installed(self) -> None:
        text = (ROOT / "tools" / "check_rbxmx.py").read_text(encoding="utf-8")
        for banned in ("import numpy", "from numpy", "import PIL", "import bpy"):
            self.assertNotIn(banned, text, "the checker must run on a plain Python 3")


if __name__ == "__main__":
    unittest.main()
