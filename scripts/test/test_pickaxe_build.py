"""The pickaxe build page's swing numbers against the code.

There is no `plans/PICKAXE-BUILD.md` yet. The closest page that carries the locked swing numbers is
`docs/PLAN-CLIP-REPLICATION.md` (P3): **20 frames at 30 fps = 0.667 s**, contact at **frame 7 =
0.2333 s**. Those five numbers are compared to `Shared/PickaxeClip`, and a disagreement names the number,
both values and where the page says it.

What this cannot check, and says so: the plan has no per-joint key table, so the four joint keys are not
compared here. `scripts/test/test_clip_spec.py` already compares the key table in
`plans/CLIP-SPEC-v2.md` section 4 to the same code. No Studio is needed for either.
"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
PLAN = ROOT / "docs" / "PLAN-CLIP-REPLICATION.md"
CLIP = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau"


def code_numbers(text: str) -> dict[str, float]:
    def number(name: str) -> float:
        found = re.search(rf"PickaxeClip\.{name} = ([^;\n]+)", text)
        if not found:
            raise AssertionError("PickaxeClip.%s is not in the module" % name)
        expression = found.group(1).split("--")[0].strip()  # a Lua comment is not part of the number
        return eval(expression, {"__builtins__": {}})  # 20 / 30 and 7 / 30

    return {"frames": number("LENGTH_FRAMES"), "fps": number("FPS"),
            "seconds": number("LENGTH"), "contact_frame": number("CONTACT_FRAME"),
            "contact_seconds": number("CONTACT_TIME")}


def plan_numbers(text: str) -> dict[str, float]:
    """The five numbers on the P3 row of the plan page."""
    row = next((line for line in text.splitlines() if "**P3**" in line), None)
    if row is None:
        raise AssertionError("the plan has no P3 (pickaxe swing) row")
    wanted = {"frames": r"(\d+) frames", "fps": r"(\d+) fps",
              "seconds": r"\d+ fps = ([\d.]+) s",
              "contact_frame": r"frame (\d+) =", "contact_seconds": r"frame \d+ = ([\d.]+) s"}
    found = {}
    for key, pattern in wanted.items():
        match = re.search(pattern, row)
        if not match:
            raise AssertionError("the P3 row has no %s number" % key)
        found[key] = float(match.group(1))
    return found


def faults(text: str, code: dict[str, float]) -> list[str]:
    found: list[str] = []
    for key, value in plan_numbers(text).items():
        got = code[key]
        if abs(value - got) > 0.001:
            found.append("PickaxeClip.%s is %g, the P3 row says %g" % (key, got, value))
    return found


class PickaxeBuild(unittest.TestCase):
    def setUp(self) -> None:
        self.plan = PLAN.read_text(encoding="utf-8")
        self.clip = CLIP.read_text(encoding="utf-8")

    def test_the_plan_swing_numbers_match_the_code(self) -> None:
        found = faults(self.plan, code_numbers(self.clip))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_a_wrong_contact_frame_is_named_with_both_values(self) -> None:
        code = code_numbers(self.clip)
        code["contact_frame"] = 9
        found = faults(self.plan, code)
        self.assertEqual(1, len(found), found)
        self.assertIn("contact_frame", found[0])
        self.assertIn("9", found[0])
        self.assertIn("7", found[0])
        self.assertIn("P3", found[0])

    def test_the_clip_writer_reads_pickaxe_keys_and_cannot_drift(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import pickaxe_swing_clip as writer

        source = CLIP.read_text(encoding="utf-8")
        block = re.search(r"PickaxeClip\.KEYS = \{(.*?)\n\}", source, re.S).group(1)
        expected = []
        for match in re.finditer(r"\{\s*frame = (\d+),([^}]*)\}", block):
            angles = {name: float(value) for name, value in re.findall(r"(\w+) = (-?[\d.]+)", match.group(2))}
            expected.append((int(match.group(1)), angles))
        self.assertEqual(expected, writer.read_keys())
        self.assertEqual([0, 4, 7, 12, 20], [frame for frame, _ in expected])

        writer_src = (ROOT / "scripts" / "pickaxe_swing_clip.py").read_text(encoding="utf-8")
        self.assertIn("PickaxeClip.KEYS", writer_src)
        self.assertNotIn("74", writer_src)
        self.assertNotIn("-84", writer_src)
        self.assertNotIn("-92", writer_src)

        root = ET.fromstring(writer.build())
        keyframes = root.findall("./Item[@class='KeyframeSequence']/Item[@class='Keyframe']")
        times = [round(float(k.findtext("./Properties/float[@name='Time']")) * writer.FPS) for k in keyframes]
        self.assertEqual([0, 4, 7, 12, 20], times)

        def poses_of(keyframe: ET.Element) -> dict[str, list[list[float]]]:
            found: dict[str, list[list[float]]] = {}

            def walk(node: ET.Element) -> None:
                for item in node.findall("./Item[@class='Pose']"):
                    name = item.findtext("./Properties/string[@name='Name']", "")
                    cf = item.find("./Properties/CoordinateFrame[@name='CFrame']")
                    if cf is not None:
                        found[name] = [[float(cf.findtext(f"R{r}{c}", "0")) for c in range(3)] for r in range(3)]
                    walk(item)

            walk(keyframe)
            return found

        def rx(deg: float) -> list[list[float]]:
            a = math.radians(deg)
            return [[1.0, 0.0, 0.0], [0.0, math.cos(a), -math.sin(a)], [0.0, math.sin(a), math.cos(a)]]

        def ry(deg: float) -> list[list[float]]:
            a = math.radians(deg)
            return [[math.cos(a), 0.0, math.sin(a)], [0.0, 1.0, 0.0], [-math.sin(a), 0.0, math.cos(a)]]

        def rz(deg: float) -> list[list[float]]:
            a = math.radians(deg)
            return [[math.cos(a), -math.sin(a), 0.0], [math.sin(a), math.cos(a), 0.0], [0.0, 0.0, 1.0]]

        def mul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
            return [[sum(a[r][k] * b[k][c] for k in range(3)) for c in range(3)] for r in range(3)]

        contact = poses_of(keyframes[2])
        _, angles = expected[2]
        wanted_arm = mul(rx(angles["RightShoulder"]), rz(angles["RightShoulderRoll"]))
        for r in range(3):
            for c in range(3):
                self.assertAlmostEqual(wanted_arm[r][c], contact["RightUpperArm"][r][c], places=5)
        self.assertAlmostEqual(rx(angles["RightElbow"])[1][1], contact["RightLowerArm"][1][1], places=5)
        self.assertAlmostEqual(ry(angles["Waist"])[0][0], contact["UpperTorso"][0][0], places=5)

        with tempfile.TemporaryDirectory() as tmp:
            drifted = pathlib.Path(tmp) / "PickaxeClip.luau"
            drifted.write_text(source.replace("RightShoulder = -30", "RightShoulder = -31", 1), encoding="utf-8")
            self.assertNotEqual(expected, writer.read_keys(drifted))

if __name__ == "__main__":
    unittest.main()
